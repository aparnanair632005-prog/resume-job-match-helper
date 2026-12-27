from dataclasses import dataclass
import re

KNOWN_SKILLS: dict[str, tuple[str, ...]] = {
    "python": (r"\bpython\b",),
    "django": (r"\bdjango\b",),
    "flask": (r"\bflask\b",),
    "sql": (r"\bsql\b", r"\bpostgresql\b", r"\bmysql\b", r"\bsqlite\b"),
    "rest api": (r"\brest\s*api(?:s)?\b", r"\bapi\s*design\b"),
    "html": (r"\bhtml5?\b",),
    "css": (r"\bcss3?\b",),
    "git": (r"\bgit\b",),
    "github": (r"\bgithub\b",),
    "unit testing": (r"\bunit\s*test(?:ing|s)?\b", r"\bpytest\b", r"\bunittest\b"),
    "ci/cd": (r"\bci/?cd\b", r"\bgithub\s*actions\b"),
    "docker": (r"\bdocker\b", r"\bcontainer(?:s|ization)?\b"),
    "documentation": (r"\bdocumentation\b", r"\breadme\b", r"\btechnical\s+writing\b"),
}


@dataclass(frozen=True)
class MatchResult:
    matched_skills: tuple[str, ...]
    missing_skills: tuple[str, ...]
    extra_resume_skills: tuple[str, ...]
    jd_skill_count: int
    match_percentage: float


def extract_skills(text: str) -> set[str]:
    """Extract normalized skill labels found in free text."""
    lowered = text.lower()
    found: set[str] = set()
    for skill, patterns in KNOWN_SKILLS.items():
        if any(re.search(pat, lowered) for pat in patterns):
            found.add(skill)
    return found


def match_resume_to_jd(resume_text: str, jd_text: str) -> MatchResult:
    """Compare resume skills against job description requirements."""
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = tuple(sorted(resume_skills & jd_skills))
    missing = tuple(sorted(jd_skills - resume_skills))
    extra = tuple(sorted(resume_skills - jd_skills))

    jd_count = len(jd_skills)
    score = round((len(matched) / jd_count) * 100, 1) if jd_count else 100.0

    return MatchResult(
        matched_skills=matched,
        missing_skills=missing,
        extra_resume_skills=extra,
        jd_skill_count=jd_count,
        match_percentage=score,
    )


if __name__ == "__main__":
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    resume = (root / "examples" / "sample_resume.txt").read_text(encoding="utf-8")
    jd = (root / "examples" / "sample_jd.txt").read_text(encoding="utf-8")
    result = match_resume_to_jd(resume, jd)
    print(f"Match: {result.match_percentage}% ({len(result.matched_skills)}/{result.jd_skill_count})")
    print("Matched:", ", ".join(result.matched_skills))
    print("Missing:", ", ".join(result.missing_skills))