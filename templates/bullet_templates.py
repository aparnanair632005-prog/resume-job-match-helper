from dataclasses import dataclass


@dataclass(frozen=True)
class BulletTemplate:
    name: str
    category: str
    description: str
    text: str


BULLET_TEMPLATES: dict[str, BulletTemplate] = {
    "backend_api": BulletTemplate(
        name="backend_api",
        category="project",
        description="Highlight Django/Flask REST API work with clear outcomes.",
        text=(
            "Built RESTful backend endpoints using Python and {framework} to support "
            "{feature}, validating requests and improving reliability across {count} modules."
        ),
    ),
    "unit_testing": BulletTemplate(
        name="unit_testing",
        category="quality",
        description="Showcase automated testing and regression prevention.",
        text=(
            "Implemented {test_count} automated unit tests covering core business logic "
            "and edge cases, reducing manual debugging time during coursework and reviews."
        ),
    ),
    "ci_cd": BulletTemplate(
        name="ci_cd",
        category="devops",
        description="Highlight GitHub Actions CI pipelines and version-control discipline.",
        text=(
            "Automated test execution on every push and pull request using GitHub Actions "
            "CI/CD workflows while maintaining clean Git commit history."
        ),
    ),
    "documentation": BulletTemplate(
        name="documentation",
        category="communication",
        description="Emphasize clear READMEs, architecture notes, and developer docs.",
        text=(
            "Authored clear technical documentation including setup guides, CLI usage "
            "examples, and modular architecture diagrams for {project_name}."
        ),
    ),
    "summary_python": BulletTemplate(
        name="summary_python",
        category="summary",
        description="Concise entry-level Python backend resume summary.",
        text=(
            "BCA Honours student with hands-on internship experience in Python and Django, "
            "skilled in SQL, Git/GitHub workflows, automated testing, and modular CLI tools."
        ),
    ),
}


def list_templates() -> list[dict[str, str]]:
    """Return metadata for all available resume bullet/summary templates."""
    return [
        {
            "name": tpl.name,
            "category": tpl.category,
            "description": tpl.description,
        }
        for tpl in BULLET_TEMPLATES.values()
    ]


def get_template(name: str) -> BulletTemplate:
    """Fetch a bullet template by name, raising KeyError if unknown."""
    key = name.strip().lower()
    if key not in BULLET_TEMPLATES:
        available = ", ".join(sorted(BULLET_TEMPLATES))
        raise KeyError(f"Unknown bullet template '{name}'. Available: {available}")
    return BULLET_TEMPLATES[key]


if __name__ == "__main__":
    for meta in list_templates():
        print(f"- {meta['name']} ({meta['category']}): {meta['description']}")