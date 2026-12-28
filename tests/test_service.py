import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.service import evaluate_resume_files, evaluate_resume_payload


def test_evaluate_payload_is_json_serializable() -> None:
    resume = "Python, Django, Git, GitHub"
    jd = "Requires Python, Django, and Docker."
    payload = evaluate_resume_payload(resume, jd, title="Test", template_name="unit_testing")

    encoded = json.dumps(payload)
    decoded = json.loads(encoded)
    assert decoded["match"]["match_percentage"] == 66.7
    assert decoded["template"]["name"] == "unit_testing"


def test_evaluate_sample_files() -> None:
    resume = ROOT_DIR / "examples" / "sample_resume.txt"
    jd = ROOT_DIR / "examples" / "sample_jd.txt"
    payload = evaluate_resume_files(resume, jd)
    assert payload["match"]["jd_skill_count"] >= 4


if __name__ == "__main__":
    test_evaluate_payload_is_json_serializable()
    test_evaluate_sample_files()
    print("All 2 service tests passed!")