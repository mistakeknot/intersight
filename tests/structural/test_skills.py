"""Validate intersight skill structure."""
from helpers import parse_frontmatter


def test_skill_count(skills_dir):
    """Expected number of skills."""
    skill_dirs = [d for d in skills_dir.iterdir() if d.is_dir()]
    assert len(skill_dirs) == 2, (
        f"Expected 2 skills (aleph-design-audit + analyze shim), found {len(skill_dirs)}: {[d.name for d in skill_dirs]}"
    )


def test_skill_frontmatter(skills_dir):
    """Every SKILL.md has valid frontmatter with description."""
    for skill_dir in skills_dir.iterdir():
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        assert skill_md.exists(), f"Missing SKILL.md in {skill_dir.name}"
        fm, _ = parse_frontmatter(skill_md)
        assert fm is not None, f"No YAML frontmatter in {skill_dir.name}/SKILL.md"
        assert "description" in fm, f"Missing 'description' in {skill_dir.name}/SKILL.md frontmatter"


def test_aleph_design_audit_and_shim_contract(skills_dir):
    """aleph-design-audit stays under budget, resolves extraction protocol, and scrubs intercache."""
    import re

    ad = skills_dir / "aleph-design-audit"
    full = ad / "SKILL.md"
    compact = ad / "SKILL-compact.md"
    proto = ad / "references" / "extraction-protocol.md"
    assert full.is_file() and compact.is_file() and proto.is_file()
    assert len(full.read_bytes()) <= 5120
    assert len(compact.read_bytes()) <= 2048
    for p in (full, compact, proto):
        txt = p.read_text(encoding="utf-8")
        assert "intercache" not in txt.lower(), f"Deprecated intercache ref in {p.name}"
        assert not re.search(r"/(?:home|Users|root)/[A-Za-z0-9._-]+/", txt)
    proto_txt = proto.read_text(encoding="utf-8")
    assert "Add `preflight` to `phases_completed`." in proto_txt
    assert "Add `synthesis` to `phases_completed`." in proto_txt
    shim = (skills_dir / "analyze" / "SKILL.md").read_text(encoding="utf-8")
    assert len(shim.encode("utf-8")) <= 2048
    assert "intersight:aleph-design-audit" in shim
    assert "deprecated" in shim.lower()
