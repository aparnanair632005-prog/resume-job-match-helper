from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.ats_checks import run_ats_checks
from analyzer.skills_matcher import match_resume_to_jd


def build_match_report(
    resume_text: str,
    jd_text: str,
    title: str = "Resume & Job Match Report",
) -> str:
    """Build a Markdown summary combining skill match scores and ATS checks."""
    match = match_resume_to_jd(resume_text, jd_text)
    findings = run_ats_checks(resume_text)

    matched_display = ", ".join(match.matched_skills) if match.matched_skills else "None"
    missing_display = ", ".join(match.missing_skills) if match.missing_skills else "None"
    extra_display = ", ".join(match.extra_resume_skills) if match.extra_resume_skills else "None"

    lines = [
        f"# {title}",
        "",
        "## Skill Match Summary",
        f"- **Match score:** {match.match_percentage}% ({len(match.matched_skills)}/{match.jd_skill_count} JD skills)",
        f"- **Matched skills:** {matched_display}",
        f"- **Missing skills:** {missing_display}",
        f"- **Additional resume skills:** {extra_display}",
        "",
        "## ATS Checks & Recommendations",
    ]

    if not findings:
        lines.append("- No ATS issues detected.")
    else:
        for item in findings:
            lines.append(f"- **[{item.severity.upper()}]** `{item.rule}`: {item.message}")

    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    resume = (ROOT_DIR / "examples" / "sample_resume.txt").read_text(encoding="utf-8")
    jd = (ROOT_DIR / "examples" / "sample_jd.txt").read_text(encoding="utf-8")
    print(build_match_report(resume, jd, title="Sample Resume vs Junior Python JD"))