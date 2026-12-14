#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import re
from typing import Iterable

CERT_NAME = "BIRTH-CERT.md"
PROJECT_NAME = "PROJECT.md"
ATTRIBUTION_NAME = ".agents/ATTRIBUTION.md"
START_MARKER = "<!-- foundation:birth-bootstrap:start -->"
END_MARKER = "<!-- foundation:birth-bootstrap:end -->"
TEMPLATE_ORIGIN = "daws-4/head-quarters"

REQUIRED_PROJECT_HEADINGS = (
    "## Purpose",
    "## People and actors",
    "## Problem or opportunity",
    "## Direction",
    "## Boundaries and non-goals",
    "## Constraints and principles",
    "## Evidence and assumptions",
    "## First iteration",
    "### Outcome",
    "### Governing uncertainty",
    "### Hypothesis",
    "### Smallest test",
    "### Scope",
    "### Proof",
    "### Stop / revisit",
    "### Owner / authority",
    "### Tracker / return",
    "## Open questions",
    "## Authority",
)

REQUIRED_README_HEADINGS = (
    "## Start here",
    "## Navigate",
)

REQUIRED_ATTRIBUTION_HEADINGS = (
    "## Subject signature",
    "## Identity semantics",
    "## Machine-readable trailers",
    "## Registry",
    "## Capability gaps",
)

AGENT_FACING_PATHS = (
    "AGENTS.md",
    "README.md",
    "CLAUDE.md",
    ".github/copilot-instructions.md",
    ".cursor/rules/foundation.mdc",
    ATTRIBUTION_NAME,
)

def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""

def _section(text: str, heading: str) -> str:
    marker = re.search(rf"(?m)^{re.escape(heading)}\s*$", text)
    if marker is None:
        return ""
    start = marker.end()
    next_heading = re.search(r"(?m)^##\s+", text[start:])
    end = start + next_heading.start() if next_heading else len(text)
    return text[start:end].strip()

def runtime_birth_mode(root: Path, repository_identity: str | None) -> str:
    cert = (root / CERT_NAME).exists()
    project = (root / PROJECT_NAME).exists()

    if cert and repository_identity == TEMPLATE_ORIGIN:
        return "factory"
    if cert and project:
        return "conflict"
    if cert and not project:
        return "unborn"
    if not cert and project:
        return "born"
    return "incoherent"

def classify_birth_state(root: Path) -> str:
    cert = (root / CERT_NAME).exists()
    project = (root / PROJECT_NAME).exists()
    agents = _read(root / "AGENTS.md")
    marked = START_MARKER in agents or END_MARKER in agents

    if cert and not project and marked:
        return "ready"
    if not cert and project and not marked:
        return "born"
    return "incoherent"

def agent_facing_references(root: Path) -> list[str]:
    refs: list[str] = []
    for rel in AGENT_FACING_PATHS:
        path = root / rel
        if path.exists() and CERT_NAME in _read(path):
            refs.append(rel)
    return refs

def validate_birth_state(root: Path) -> tuple[str, list[str]]:
    errors: list[str] = []
    cert_path = root / CERT_NAME
    project_path = root / PROJECT_NAME
    agents = _read(root / "AGENTS.md")
    cert_exists = cert_path.exists()
    project_exists = project_path.exists()
    start = START_MARKER in agents
    end = END_MARKER in agents

    if start != end:
        errors.append("birth activation markers in AGENTS.md must appear as a complete pair")

    if cert_exists:
        if project_exists:
            errors.append("birth certificate and PROJECT.md coexist; this is a conflict/reintroduction state, not a safe automatic birth")
        if not (start and end):
            errors.append("birth certificate exists but AGENTS.md does not contain the complete activation block")
        cert = _read(cert_path)
        if f"template_origin: {TEMPLATE_ORIGIN}" not in cert:
            errors.append("birth certificate template_origin does not match the canonical template")
        for required in (
            "explicitly accept",
            "delete this file",
            "PROJECT.md",
            ".agents/ATTRIBUTION.md",
            "signature",
            "## Start here",
            "## Navigate",
            START_MARKER,
            END_MARKER,
        ):
            if required not in cert:
                errors.append(f"birth certificate is missing required lifecycle instruction: {required!r}")
    else:
        if start or end:
            errors.append("birth certificate is absent but AGENTS.md still contains the activation block")
        if not project_exists:
            errors.append("born state requires PROJECT.md after the birth certificate is retired")
        else:
            project = _read(project_path)
            for heading in REQUIRED_PROJECT_HEADINGS:
                if heading not in project:
                    errors.append(f"PROJECT.md missing required durable heading: {heading}")

        readme = _read(root / "README.md")
        if not readme:
            errors.append("born state requires README.md as the project landing/index")
        else:
            first_line = readme.splitlines()[0].strip() if readme.splitlines() else ""
            if not first_line.startswith("# ") or first_line == "# AI Exchange Foundation":
                errors.append("born state README must open with the project's own H1 identity")
            if readme.startswith("# AI Exchange Foundation"):
                errors.append("born state still uses the generic template README instead of project identity")
            for heading in REQUIRED_README_HEADINGS:
                if heading not in readme:
                    errors.append(f"born project README missing required landing heading: {heading}")
                elif not _section(readme, heading):
                    errors.append(f"born project README has empty landing section: {heading}")
            navigate = _section(readme, "## Navigate")
            if navigate and PROJECT_NAME not in navigate:
                errors.append("README Navigate section must route to PROJECT.md as the durable project definition")
            if navigate and re.search(r"\[[^\]]+\]\([^)]+\)", navigate) is None:
                errors.append("README Navigate section must contain at least one clickable content route")

        attribution = _read(root / ATTRIBUTION_NAME)
        if not attribution:
            errors.append("born state requires .agents/ATTRIBUTION.md as the durable agent/Git provenance policy")
        else:
            if re.search(r"(?m)^policy_state:\s*[\"']?factory[\"']?\s*$", attribution):
                errors.append("born state still carries the inherited factory attribution policy; birth must replace it with policy_state: project")
            if re.search(r"(?m)^policy_state:\s*[\"']?project[\"']?\s*$", attribution) is None:
                errors.append("born agent attribution policy must declare policy_state: project")
            for heading in REQUIRED_ATTRIBUTION_HEADINGS:
                if heading not in attribution:
                    errors.append(f"agent attribution policy missing required heading: {heading}")
                elif not _section(attribution, heading):
                    errors.append(f"agent attribution policy has empty section: {heading}")
            for required in ("Agent-ID", "Agent-Model", "Agent-Signature", "forge actor", "Git author", "Git committer"):
                if required.lower() not in attribution.lower():
                    errors.append(f"agent attribution policy missing required identity dimension: {required}")
            if re.search(r"(?i)<(?:signature|agent[- ]?id|model|author|committer)>|\bTBD\b|\bTODO\b", attribution):
                errors.append("agent attribution policy still contains unresolved identity/signature placeholders")
            registry = _section(attribution, "## Registry")
            registry_rows = [
                line for line in registry.splitlines()
                if line.strip().startswith("|")
                and "---" not in line
                and "Signature" not in line
            ]
            if not registry_rows:
                errors.append("agent attribution registry must contain at least one accepted signature/agent mapping")

        refs = agent_facing_references(root)
        if refs:
            errors.append("retired birth certificate is still referenced by agent-facing surfaces: " + ", ".join(refs))

    state = classify_birth_state(root)
    if errors:
        state = "incoherent"
    return state, errors

def is_birth_retirement(changed_files: Iterable[str], state: str) -> bool:
    changed = set(changed_files)
    required = {CERT_NAME, "AGENTS.md", PROJECT_NAME, "README.md", ATTRIBUTION_NAME}
    if state != "born" or not required.issubset(changed):
        return False

    # These foundation-owned paths are the only ones whose lifecycle mutation
    # is permitted without a foundation version bump during birth retirement.
    allowed_foundation = {CERT_NAME, "AGENTS.md"}
    foundationish = {
        path for path in changed
        if path in {"AGENTS.md", CERT_NAME, "FOUNDATION.md", "FOUNDATION_VERSION"}
        or path.startswith(("foundation/", ".agents/skills/", "governance/", "scripts/", "bootstrap/", ".github/workflows/"))
    }
    return foundationish <= allowed_foundation
