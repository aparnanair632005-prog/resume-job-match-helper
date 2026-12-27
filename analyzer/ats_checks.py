from dataclasses import dataclass
import re

_EMAIL_RE = re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b")
_PHONE_RE = re.compile(r"(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{3,5}\)?[\s-]?)?\d{3,5}[\s-]?\d{4}\b")

_STANDARD_SECTIONS = {
    "skills": (r"\bskills\b",),
    "projects": (r"\bprojects?\b",),
    "experience": (r"\bexperience\b", r"\binternships?\b"),
    "education": (r"\beducation\b", r"\bbca\b", r"\bb\.?tech\b", r"\bb\.?sc\b"),
}

_ACTION_VERBS = (
    "built",
    "developed",
    "implemented",
    "designed",
    "automated",
    "tested",
    "deployed",
    "created",
    "optimized",
    "managed",
    "led",
    "reduced",
    "improved",
)

_METRIC_RE = re.compile(r"\b\d+(?:\.\d+)?%?\b")


@dataclass(frozen=True)
class AtsFinding:
    rule: str
    severity: str  # "info" | "warning" | "high"
    message: str


def run_ats_checks(resume_text: str) -> list[AtsFinding]:
    """Run lightweight ATS structure and bullet-quality checks on resume text."""
    findings: list[AtsFinding] = []
    lowered = resume_text.lower()

    if not _EMAIL_RE.search(resume_text):
        findings.append(
            AtsFinding(
                rule="MISSING_EMAIL",
                severity="high",
                message="No email address detected. Add a professional email in the header.",
            )
        )

    if not _PHONE_RE.search(resume_text):
        findings.append(
            AtsFinding(
                rule="MISSING_PHONE",
                severity="warning",
                message="No phone number detected in the resume header.",
            )
        )

    for section, patterns in _STANDARD_SECTIONS.items():
        if not any(re.search(pat, lowered) for pat in patterns):
            findings.append(
                AtsFinding(
                    rule=f"MISSING_SECTION_{section.upper()}",
                    severity="warning",
                    message=f"Standard '{section.title()}' section keyword not found.",
                )
            )

    bullets = [
        line.strip()[1:].strip()
        for line in resume_text.splitlines()
        if line.strip().startswith(("-", "*"))
    ]

    if bullets:
        action_count = sum(
            1 for b in bullets if any(re.search(rf"\b{verb}\b", b.lower()) for verb in _ACTION_VERBS)
        )
        if action_count < len(bullets):
            findings.append(
                AtsFinding(
                    rule="WEAK_BULLET_VERBS",
                    severity="info",
                    message=(
                        f"{action_count}/{len(bullets)} bullets use strong action verbs. "
                        "Start bullets with verbs like Built, Implemented, Automated, or Tested."
                    ),
                )
            )

        metric_count = sum(1 for b in bullets if _METRIC_RE.search(b))
        if metric_count == 0:
            findings.append(
                AtsFinding(
                    rule="NO_QUANTIFIED_METRICS",
                    severity="info",
                    message=(
                        "No numbers/metrics found in bullet points. "
                        "Add counts, test totals, or impact figures where accurate."
                    ),
                )
            )

    return findings


if __name__ == "__main__":
    from pathlib import Path

    sample_path = Path(__file__).resolve().parents[1] / "examples" / "sample_resume.txt"
    for item in run_ats_checks(sample_path.read_text(encoding="utf-8")):
        print(f"[{item.severity.upper()}] {item.rule}: {item.message}")