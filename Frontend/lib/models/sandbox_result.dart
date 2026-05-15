/// Sandbox dynamic analysis result
class SandboxResult {
  final bool installed;
  final bool launched;
  final bool crashed;
  final int sandboxScore;
  final List<String> observedBehaviors;
  final List<String> logs;

  SandboxResult({
    required this.installed,
    required this.launched,
    required this.crashed,
    required this.sandboxScore,
    required this.observedBehaviors,
    required this.logs,
  });

  factory SandboxResult.fromJson(Map<String, dynamic> json) {
    return SandboxResult(
      installed: json['installed'] ?? false,
      launched: json['launched'] ?? false,
      crashed: json['crashed'] ?? false,
      sandboxScore: json['sandbox_score'] ?? 0,
      observedBehaviors:
      List<String>.from(json['observed_behaviors'] ?? []),
      logs: List<String>.from(json['logs'] ?? []),
    );
  }
}