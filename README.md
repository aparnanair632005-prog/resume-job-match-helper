# Resume & Job Match Helper

A modular, zero-dependency Python CLI tool that analyzes resumes against job descriptions, calculates skill match scores, runs lightweight ATS formatting checks, and generates clean Markdown gap reports with reusable bullet-point templates.

## Features
- **Skills Matcher (`analyzer/skills_matcher.py`)**: Extracts normalized technical and soft skills from resumes and job descriptions, calculates match percentage, and highlights missing requirements.
- **ATS Checks (`analyzer/ats_checks.py`)**: Flags missing contact details, standard section headers (`Skills`, `Projects`, `Experience`, `Education`), weak bullet action verbs, and bullets without quantified metrics.
- **Bullet & Summary Templates (`templates/bullet_templates.py`)**: Reusable ATS-friendly snippets (`backend_api`, `unit_testing`, `ci_cd`, `documentation`, `summary_python`).
- **Markdown Report Formatter (`formatter/report_formatter.py`)**: Combines skill match scores and ATS findings into a structured Markdown review summary.
- **Service & CLI (`app/service.py`)**: JSON-ready entry point supporting custom resume/JD files, optional template attachment, and `--json` output.
- **CI Ready**: Automated unit tests via GitHub Actions (`.github/workflows/ci.yml`).

## Project Structure
```text
resume-job-match-helper/
├── .github/workflows/ci.yml
├── analyzer/
│   ├── ats_checks.py
│   └── skills_matcher.py
├── app/
│   └── service.py
├── examples/
│   ├── sample_jd.txt
│   └── sample_resume.txt
├── formatter/
│   └── report_formatter.py
├── templates/
│   └── bullet_templates.py
├── tests/
│   ├── test_ats_checks.py
│   ├── test_bullet_templates.py
│   ├── test_report_formatter.py
│   ├── test_service.py
│   └── test_skills_matcher.py
├── .gitignore
└── README.md