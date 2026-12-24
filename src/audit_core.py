"""Rule engine used by the audit CLI.

Each rule receives a parsed manifest and returns a list of findings. The engine
is intentionally tiny: it only groups findings, sorts them by severity and
renders the report body.
"""

from __future__ import annotations

from dataclasses import dataclass, field

SEVERITY_ORDER = {"high": 0, "medium": 1, "low": 2}


@dataclass
class Finding:
    rule: str
    severity: str
    message: str


@dataclass
class Report:
    findings: list = field(default_factory=list)

    def add(self, finding: Finding) -> None:
        self.findings.append(finding)

    def sorted_findings(self) -> list:
        return sorted(self.findings, key=lambda f: SEVERITY_ORDER.get(f.severity, 9))

    def render(self) -> str:
        lines = ["# audit report", ""]
        for item in self.sorted_findings():
            lines.append("- [%s] %s: %s" % (item.severity, item.rule, item.message))
        if not self.findings:
            lines.append("no findings")
        return "\n".join(lines)


def check_manifest(manifest: dict) -> Report:
    report = Report()
    if not manifest.get("name"):
        report.add(Finding("manifest", "low", "project name missing"))
    if manifest.get("license") is None:
        report.add(Finding("manifest", "low", "license not declared"))
    scripts = manifest.get("scripts") or {}
    if "test" not in scripts:
        report.add(Finding("manifest", "medium", "no test entry point"))
    return report
