import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.ats_checks import run_ats_checks
from analyzer.skills_matcher import match_resume_to_jd
from formatter.report_formatter import build_match_report
from templates.bullet_templates import get_template, list_templates


def evaluate_resume_payload(
    resume_text: str,
    jd_text: str,
    title: str = "Resume & Job Match Report",
    template_name: str | None = None,
) -> dict:
    """Return a JSON-serializable evaluation payload for a resume and JD."""
    match = match_resume_to_jd(resume_text, jd_text)
    findings = run_ats_checks(resume_text)
    report = build_match_report(resume_text, jd_text, title=title)

    template_payload = None
    if template_name:
        tpl = get_template(template_name)
        template_payload = asdict(tpl)

    return {
        "title": title,
        "match": asdict(match),
        "ats_findings": [asdict(item) for item in findings],
        "markdown_report": report,
        "template": template_payload,
        "available_templates": list_templates(),
    }


def evaluate_resume_files(
    resume_path: str | Path,
    jd_path: str | Path,
    template_name: str | None = None,
) -> dict:
    """Load resume and job description files from disk and run evaluation."""
    r_path = Path(resume_path)
    j_path = Path(jd_path)
    resume_text = r_path.read_text(encoding="utf-8")
    jd_text = j_path.read_text(encoding="utf-8")
    return evaluate_resume_payload(
        resume_text=resume_text,
        jd_text=jd_text,
        title=f"Match: {r_path.name} vs {j_path.name}",
        template_name=template_name,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Resume & Job Match Helper")
    parser.add_argument(
        "--resume",
        default=str(ROOT_DIR / "examples" / "sample_resume.txt"),
        help="Path to resume text file",
    )
    parser.add_argument(
        "--jd",
        default=str(ROOT_DIR / "examples" / "sample_jd.txt"),
        help="Path to job description text file",
    )
    parser.add_argument("--template", help="Optional bullet template name to attach")
    parser.add_argument("--json", action="store_true", help="Print full JSON output")
    args = parser.parse_args()

    payload = evaluate_resume_files(args.resume, args.jd, template_name=args.template)
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(payload["markdown_report"])
        if payload["template"]:
            print(f"--- Bullet Template: {payload['template']['name']} ---")
            print(payload["template"]["text"])


if __name__ == "__main__":
    main()