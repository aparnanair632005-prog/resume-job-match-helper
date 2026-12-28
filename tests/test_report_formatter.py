import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from formatter.report_formatter import build_match_report


def test_build_match_report_includes_scores_and_ats() -> None:
    resume = "Skills: Python, SQL\nProjects:\n- Built an app."
    jd = "Requires Python, SQL, and Docker."
    report = build_match_report(resume, jd, title="Backend Role Check")

    assert "# Backend Role Check" in report
    assert "66.7%" in report
    assert "docker" in report
    assert "MISSING_EMAIL" in report


if __name__ == "__main__":
    test_build_match_report_includes_scores_and_ats()
    print("All 1 report formatter tests passed!")