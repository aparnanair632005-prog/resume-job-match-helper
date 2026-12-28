import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from templates.bullet_templates import get_template, list_templates


def test_list_templates_contains_expected() -> None:
    names = {item["name"] for item in list_templates()}
    assert {"backend_api", "unit_testing", "ci_cd", "documentation", "summary_python"} <= names


def test_get_template_and_missing_key() -> None:
    tpl = get_template("ci_cd")
    assert "GitHub Actions" in tpl.text

    try:
        get_template("missing_template")
        assert False, "Expected KeyError for unknown template"
    except KeyError:
        pass


if __name__ == "__main__":
    test_list_templates_contains_expected()
    test_get_template_and_missing_key()
    print("All 2 bullet template tests passed!")