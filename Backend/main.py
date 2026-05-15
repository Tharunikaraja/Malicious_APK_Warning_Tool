from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from androguard.core.apk import APK
import os
from app_classifier import detect_app_category
from permission_analyser import ANALYSER

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------------- SAFE TEXT ----------------
def safe_text(text):
    if not text:
        return ""
    return "".join(c if 32 <= ord(c) <= 126 else "?" for c in str(text))

def safe_list(items):
    return [safe_text(i) for i in items if i]

def get_verdict(risk_score: float) -> str:
    if risk_score <= 10:
        return "SAFE"
    elif risk_score <= 30:
        return "SOMEWHAT_SAFE"
    elif risk_score <= 55:
        return "SUSPICIOUS"
    elif risk_score <= 75:
        return "HIGH_RISK"
    else:
        return "MALICIOUS"

# ---------------- PDF GENERATION ----------------
def generate_pdf(report_path, apk, category, analysis, signature):
    try:
        from fpdf import FPDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_auto_page_break(True, 15)
        pdf.set_font("Arial", size=12)

        pdf.cell(0, 10, "APK SECURITY ANALYSIS REPORT", ln=True)
        pdf.ln(5)
        pdf.cell(0, 8, f"App Name: {safe_text(apk['app_name'])}", ln=True)
        pdf.cell(0, 8, f"Package: {safe_text(apk['package_name'])}", ln=True)
        pdf.cell(0, 8, f"Version: {safe_text(apk['version_name'])}", ln=True)
        pdf.cell(0, 8, f"Category: {safe_text(category)}", ln=True)
        pdf.cell(0, 8, f"Signature: {safe_text(signature)}", ln=True)
        pdf.cell(0, 8, f"Risk Score: {analysis['risk_score']}%", ln=True)

        pdf.ln(5)
        pdf.cell(0, 8, "Expected Permissions:", ln=True)
        pdf.multi_cell(0, 8, ", ".join(safe_list(analysis["expected"])))

        pdf.ln(3)
        pdf.cell(0, 8, "Acceptable Permissions:", ln=True)
        pdf.multi_cell(0, 8, ", ".join(safe_list(analysis["acceptable"])))

        pdf.ln(3)
        pdf.cell(0, 8, "Dangerous Permissions:", ln=True)
        pdf.multi_cell(0, 8, ", ".join(safe_list(analysis["dangerous"])))

        pdf.output(report_path)
        return True
    except Exception as e:
        print("PDF generation failed:", e)
        return False

# ---------------- ROOT ----------------
@app.get("/")
def root():
    return {"status": "APK Analyzer backend running 🚀"}

# ---------------- UPLOAD & ANALYZE APK ----------------
@app.post("/upload-apk")
async def upload_apk(file: UploadFile = File(...)):
    if not file.filename.endswith(".apk"):
        raise HTTPException(status_code=400, detail="Only APK files allowed")

    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        f.write(await file.read())

    try:
        apk_obj = APK(file_path)

        apk_details = {
            "app_name": apk_obj.get_app_name(),
            "package_name": apk_obj.get_package(),
            "version_name": apk_obj.get_androidversion_name(),
            "version_code": apk_obj.get_androidversion_code(),
            "permissions": apk_obj.get_permissions(),
            "file_size_mb": round(os.path.getsize(file_path) / (1024 * 1024), 2),
            "file": file.filename  # for frontend install reference
        }

        category = detect_app_category(apk_details["app_name"], apk_details["package_name"])
        analysis = ANALYSER(category, set(apk_details["permissions"]))
        risk_score = analysis["risk_score"]

        if apk_obj.is_signed():
            signature = "Valid Signature"
            # reduce risk for trusted signature
            analysis["risk_score"] = max(0, round(analysis["risk_score"] * 0.65, 2))
        else:
            signature = "Invalid / Unknown Signature"

        verdict = get_verdict(analysis["risk_score"])

        report_name = f"{apk_details['package_name']}_report.pdf"
        report_path = os.path.join(UPLOAD_DIR, report_name)
        pdf_created = generate_pdf(report_path, apk_details, category, analysis, signature)

        return {
            "message": "APK uploaded and analyzed ✅",
            "apk_details": apk_details,
            "app_category": category,
            "permission_analysis": analysis,
            "signature": signature,
            "verdict": verdict,
            "report_path": f"http://{os.environ.get('HOST_IP', '10.86.226.144')}:8000/reports/{report_name}" if pdf_created else None
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"APK processing failed: {str(e)}")

# ---------------- SERVE PDF REPORTS ----------------
@app.get("/reports/{filename}")
def get_report(filename: str):
    path = os.path.join(UPLOAD_DIR, filename)
    if os.path.exists(path):
        return FileResponse(path, media_type='application/pdf', filename=filename)
    raise HTTPException(status_code=404, detail="Report not found")