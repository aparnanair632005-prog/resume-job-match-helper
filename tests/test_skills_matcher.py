import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from analyzer.skills_matcher import extract_skills, match_resume_to_jd


def test_extract_skills_handles_aliases() -> None:
    text = "Built pytest suites with GitHub Actions and REST APIs."
    skills = extract_skills(text)
    assert {"unit testing", "ci/cd", "rest api"} <= skills


def test_match_resume_to_jd_computes_gaps() -> None:
    resume = "Python, Django, SQL, Git, GitHub"
    jd = "Requires Python, Django, SQL, Docker, and CI/CD."
    result = match_resume_to_jd(resume, jd)
    assert "django" in result.matched_skills
    assert "docker" in result.missing_skills
    assert "ci/cd" in result.missing_skills
    assert result.match_percentage == 60.0


if __name__ == "__main__":
    test_extract_skills_handles_aliases()
    test_match_resume_to_jd_computes_gaps()
    print("All 2 skills matcher tests passed!")