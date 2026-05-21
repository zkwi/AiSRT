from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_portable_build_generates_one_click_launcher_and_keeps_package_lightweight():
    build_script = (PROJECT_ROOT / "scripts" / "build_portable.ps1").read_text(encoding="utf-8")
    release_notes = (PROJECT_ROOT / "packaging" / "release-notes-template.md").read_text(encoding="utf-8")
    checklist = (PROJECT_ROOT / "docs" / "release-checklist.md").read_text(encoding="utf-8")

    assert "AISRT.bat" in build_script
    assert "README.en.md" in build_script
    assert "Python, PyTorch" in build_script
    assert "model weights" in build_script
    assert "pip install failed" in build_script
    assert "Environment check found issues" in build_script
    assert "--no-pause" in build_script
    assert 'if /I "%~1"=="--no-pause"' in build_script
    assert "AISRT.bat" in release_notes
    assert "AISRT.bat" in checklist
