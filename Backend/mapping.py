# mapping.py

APP_PERMISSION_PROFILES = {
    "TORCH": {
        "keywords": ["torch", "flash", "light", "flashlight"],
        "expected": {"android.permission.CAMERA"},
        "acceptable": {"android.permission.WAKE_LOCK"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.RECORD_AUDIO",
            "android.permission.READ_SMS",
            "android.permission.CALL_PHONE"
        }
    },

    "CONTACTS": {
        "keywords": ["contact", "dialer", "phone", "address book"],
        "expected": {"android.permission.READ_CONTACTS", "android.permission.WRITE_CONTACTS"},
        "acceptable": {"android.permission.INTERNET"},
        "dangerous": {
            "android.permission.READ_SMS",
            "android.permission.SEND_SMS",
            "android.permission.RECORD_AUDIO",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.CAMERA"
        }
    },

    "CHAT": {
        "keywords": ["chat", "message", "messenger"],
        "expected": {
            "android.permission.INTERNET",
            "android.permission.CAMERA",
            "android.permission.RECORD_AUDIO",
            "android.permission.READ_CONTACTS"
        },
        "acceptable": {"android.permission.ACCESS_NETWORK_STATE"},
        "dangerous": {
            "android.permission.READ_SMS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION"
        }
    },

    "GAME": {
        "keywords": ["game", "puzzle", "arcade", "fun", "gaming"],
        "expected": {"android.permission.INTERNET"},
        "acceptable": {"android.permission.VIBRATE", "android.permission.WAKE_LOCK", "android.permission.BLUETOOTH"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.READ_SMS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.RECORD_AUDIO",
            "android.permission.SEND_SMS"
        }
    },

    "FINANCE": {
        "keywords": ["bank", "wallet", "pay", "finance", "crypto"],
        "expected": {"android.permission.INTERNET", "android.permission.READ_SMS"},
        "acceptable": {"android.permission.USE_BIOMETRIC"},
        "dangerous": {
            "android.permission.RECORD_AUDIO",
            "android.permission.READ_CONTACTS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.SEND_SMS",
            "android.permission.WRITE_EXTERNAL_STORAGE"
        }
    },

   "UTILITY": {
    "keywords": ["utility", "tools", "manager", "app store", "fdroid"],
    "expected": {
        "android.permission.INTERNET",
        "android.permission.READ_EXTERNAL_STORAGE",
        "android.permission.WRITE_EXTERNAL_STORAGE",
        "android.permission.REQUEST_INSTALL_PACKAGES",
        "android.permission.ACCESS_NETWORK_STATE"
    },
    "acceptable": {"android.permission.WAKE_LOCK"},
    "dangerous": {
        "android.permission.READ_CONTACTS",
        "android.permission.RECORD_AUDIO",
        "android.permission.CAMERA",
        "android.permission.SEND_SMS",
        "android.permission.ACCESS_FINE_LOCATION"
    }
    },

    "MEDIA": {
        "keywords": ["music", "video", "camera", "gallery", "photo", "media", "recorder"],
        "expected": {
            "android.permission.CAMERA",
            "android.permission.RECORD_AUDIO",
            "android.permission.READ_EXTERNAL_STORAGE",
            "android.permission.WRITE_EXTERNAL_STORAGE"
        },
        "acceptable": {"android.permission.INTERNET"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION"
        }
    },

    "SOCIAL": {
        "keywords": ["social", "network", "friends", "share", "community"],
        "expected": {"android.permission.INTERNET", "android.permission.READ_CONTACTS"},
        "acceptable": {"android.permission.CAMERA", "android.permission.RECORD_AUDIO"},
        "dangerous": {
            "android.permission.READ_SMS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.WRITE_EXTERNAL_STORAGE"
        }
    },

    "HEALTH": {
        "keywords": ["health", "fitness", "tracker", "step", "heart", "wellness"],
        "expected": {"android.permission.BODY_SENSORS"},
        "acceptable": {"android.permission.INTERNET", "android.permission.ACCESS_FINE_LOCATION"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.READ_SMS",
            "android.permission.RECORD_AUDIO",
            "android.permission.SEND_SMS"
        }
    },

    "EDUCATION": {
        "keywords": ["education", "learn", "study", "school", "quiz", "tutorial"],
        "expected": {"android.permission.INTERNET"},
        "acceptable": {"android.permission.READ_EXTERNAL_STORAGE"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.CAMERA"
        }
    },

    "TRAVEL": {
        "keywords": ["maps", "travel", "navigation", "taxi", "ride"],
        "expected": {"android.permission.ACCESS_FINE_LOCATION", "android.permission.INTERNET"},
        "acceptable": {"android.permission.ACCESS_NETWORK_STATE"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.RECORD_AUDIO"
        }
    },

    "SHOPPING": {
        "keywords": ["shop", "ecommerce", "buy", "sell", "cart"],
        "expected": {"android.permission.INTERNET"},
        "acceptable": {"android.permission.ACCESS_NETWORK_STATE"},
        "dangerous": {
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION",
            "android.permission.CAMERA"
        }
    },

    "TRADING": {
        "keywords": ["stock", "crypto", "trade", "finance"],
        "expected": {"android.permission.INTERNET", "android.permission.READ_SMS"},
        "acceptable": {"android.permission.USE_BIOMETRIC"},
        "dangerous": {
            "android.permission.RECORD_AUDIO",
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION"
        }
    },

    "TOOLS": {
        "keywords": ["calculator", "converter", "tools", "utility"],
        "expected": set(),
        "acceptable": {"android.permission.INTERNET"},
        "dangerous": {
            "android.permission.CAMERA",
            "android.permission.READ_CONTACTS",
            "android.permission.SEND_SMS",
            "android.permission.ACCESS_FINE_LOCATION"
        }
    }
}