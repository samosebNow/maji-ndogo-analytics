from pathlib import Path
import re

MODULE = Path(__file__).resolve().parents[1]
README = MODULE / "README.md"


def test_no_forbidden_files_published():
    """The public module must not contain raw data, notebooks, or model binaries."""
    forbidden = ("*.db", "*.csv", "*.ipynb", "*.pkl", "*.joblib")
    offenders = [
        path.relative_to(MODULE)
        for pattern in forbidden
        for path in MODULE.rglob(pattern)
        if path.is_file()
    ]
    assert not offenders, f"Forbidden files in module: {offenders}"


def test_all_readme_figures_exist():
    """Every local image referenced by README.md must exist in figures/."""
    content = README.read_text(encoding="utf-8")
    references = re.findall(r"!\[[^\]]*\]\((figures/[^)]+)\)", content)
    missing = [name for name in references if not (MODULE / name).is_file()]
    assert references, "README.md does not reference any evidence figures."
    assert not missing, f"README references missing figures: {missing}"


def test_every_figure_is_cited():
    """Every image in figures/ must be used by README.md."""
    content = README.read_text(encoding="utf-8")
    figure_files = [
        path for path in (MODULE / "figures").iterdir()
        if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
    ]
    uncited = [
        str(path.relative_to(MODULE))
        for path in figure_files
        if f"({path.relative_to(MODULE).as_posix()})" not in content
    ]
    assert not uncited, f"Uncited figures: {uncited}"


def test_required_sections_present():
    """The operations manual must retain its six required sections."""
    content = README.read_text(encoding="utf-8")
    required = [
        "## 1. Purpose and scope",
        "## 2. How the system decides",
        "## 3. Crop trust tiers",
        "## 4. Pollution audit protocol",
        "## 5. Known failure modes and override rules",
        "## 6. Verification",
    ]
    missing = [heading for heading in required if heading not in content]
    assert not missing, f"Missing required README sections: {missing}"

    ]
    missing = [heading for heading in required if heading not in content]
    assert not missing, f"Missing required README sections: {missing}"

