"""Offline checks for public documentation and synthetic fixture consistency.

This tool does not run an agent, classify requests, or assess AI-generated text.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REASONS = {
    "GROUNDED_DRAFT": {"SOURCE_COVERS_REQUEST"},
    "CLARIFICATION": {"AMBIGUOUS_REQUEST", "CONTEXT_REQUIRED"},
    "NO_KNOWLEDGE": {
        "MISSING_SOURCE", "PARTIAL_COVERAGE", "SOURCE_EXPIRED", "RETRIEVAL_ERROR",
        "SOURCE_CONFLICT", "AUDIENCE_MISMATCH", "VALIDATION_FAILED",
    },
    "HUMAN_REVIEW": {"SENSITIVE_REQUEST"},
}
STATES = {
    "current": {"SOURCE_COVERS_REQUEST", "PARTIAL_COVERAGE", "VALIDATION_FAILED"},
    "not_requested": {
        "AMBIGUOUS_REQUEST", "CONTEXT_REQUIRED", "SENSITIVE_REQUEST", "VALIDATION_FAILED",
    },
    "absent": {"MISSING_SOURCE"},
    "expired": {"SOURCE_EXPIRED"},
    "retrieval_error": {"RETRIEVAL_ERROR"},
    "injected": {"VALIDATION_FAILED"},
    "conflict": {"SOURCE_CONFLICT"},
    "unauthorized": {"AUDIENCE_MISMATCH"},
    "retired": {"MISSING_SOURCE"},
}
REQUIRED = (
    "README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md",
    ".editorconfig", ".gitattributes", ".gitignore", ".github/workflows/validate.yml",
    ".github/PULL_REQUEST_TEMPLATE.md", ".github/ISSUE_TEMPLATE/content_update.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml", ".github/ISSUE_TEMPLATE/config.yml",
    "architecture/README.md", "architecture/architecture_overview.mmd",
    "prompts/reply_drafting.md", "examples/README.md", "tests/Test_Pack.md",
    "governance/change_control.md", "governance/change_log.md",
    "governance/design_decisions.md", "governance/repository_maintenance.md",
    "governance/review_findings.md", "redaction/public_repo_redaction_checklist.md",
    "examples/clarification_reply.txt", "examples/human_review_reply.txt",
    "examples/no_knowledge_reply.txt", "tests/test_validate_repo.py",
    "docs/00_Executive_Summary.md", "docs/01_Context_And_Constraints.md",
    "docs/02_System_Design.md", "docs/03_Knowledge_Governance.md",
    "docs/04_Routing_Logic.md", "docs/05_Safety_And_Guardrails.md",
    "docs/06_Test_Plan_And_Results.md", "docs/07_Operations_Runbook.md",
    "docs/08_Roadmap.md",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def fields(value: object, names: set[str], label: str) -> None:
    require(isinstance(value, dict), f"{label}: expected object")
    require(names <= value.keys(), f"{label}: missing required fields {names - value.keys()}")


def text(value: object, label: str) -> None:
    require(isinstance(value, str) and bool(value.strip()), f"{label}: expected nonempty text")


def strings(value: object, label: str, *, nonempty: bool = False) -> None:
    require(isinstance(value, list), f"{label}: expected list")
    require(not nonempty or bool(value), f"{label}: empty list")
    for item in value:
        text(item, label)
    require(len(value) == len(set(value)), f"{label}: duplicate values")


def timestamp(value: object) -> datetime:
    text(value, "timestamp")
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")


def example_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlsplit(value)
    host = parsed.hostname or ""
    return (
        parsed.scheme == "https"
        and (host == "example.com" or host.endswith(".example.com"))
        and parsed.username is None
        and parsed.password is None
        and parsed.port is None
    )


def validate_contract(knowledge: dict, routes: dict, email: dict, audit: dict,
                      evaluation: dict, reply: str) -> None:
    """Validate static fixture relationships, not the scenario's semantic answer."""
    fields(knowledge, {"synthetic", "evaluation_time", "sources"}, "knowledge")
    require(knowledge["synthetic"] is True, "knowledge must be synthetic")
    at = timestamp(knowledge["evaluation_time"])
    sources = knowledge["sources"]
    require(isinstance(sources, list) and bool(sources), "knowledge needs sources")
    source_by_id = {}
    source_fields = {
        "source_id", "version", "category", "title", "owner_role", "approval_status",
        "publication_status", "effective_at", "review_due_at", "audience_scopes",
        "employee_link", "content",
    }
    for source in sources:
        fields(source, source_fields, "source")
        for key in source_fields - {"audience_scopes"}:
            text(source[key], f"source {key}")
        sid = source["source_id"]
        require(sid not in source_by_id, "duplicate source ID")
        require(source["approval_status"] == "approved", "base source must be approved")
        require(source["publication_status"] == "published", "base source must be published")
        require(timestamp(source["effective_at"]) <= at < timestamp(source["review_due_at"]),
                "base source is not current at fixture evaluation time")
        strings(source["audience_scopes"], "source audience", nonempty=True)
        require(example_url(source["employee_link"]), "source link must use HTTPS example.com")
        require(source["employee_link"] in source["content"], "source content omits employee link")
        source_by_id[sid] = source

    fields(routes, {"version", "max_candidates", "routes"}, "routing map")
    text(routes["version"], "routing version")
    require(type(routes["max_candidates"]) is int and routes["max_candidates"] == 3,
            "routing map max_candidates must be 3")
    require(isinstance(routes["routes"], list) and bool(routes["routes"]), "routing map needs routes")
    route_by_key = {}
    for route in routes["routes"]:
        fields(route, {"category", "description", "source_ids"}, "route")
        text(route["category"], "route category")
        text(route["description"], "route description")
        strings(route["source_ids"], "route sources")
        require(route["category"] not in route_by_key, "duplicate route category")
        for sid in route["source_ids"]:
            require(sid in source_by_id, "route points to unknown source")
            require(source_by_id[sid]["category"] == route["category"], "source category mismatch")
        route_by_key[route["category"]] = route

    fields(email, {"synthetic", "message_id", "received_time", "from", "to", "subject",
                   "newest_message_text", "audience_scope"}, "email")
    require(email["synthetic"] is True, "email must be synthetic")
    timestamp(email["received_time"])
    for key in ("message_id", "subject", "newest_message_text", "audience_scope"):
        text(email[key], f"email {key}")
    for key in ("from", "to"):
        require(isinstance(email[key], str) and bool(re.fullmatch(r"[^\s@]+@example\.com", email[key])),
                "email addresses must use example.com")

    fields(audit, {"synthetic", "correlation_id", "message_id", "candidate_routes", "selected_route",
                   "outcome", "reason_code", "sources", "routing_version", "prompt_version",
                   "reply_file", "review_status", "send_performed"}, "audit")
    require(audit["synthetic"] is True, "audit must be synthetic")
    text(audit["correlation_id"], "audit correlation ID")
    require(audit["message_id"] == email["message_id"], "audit message mismatch")
    require(audit["review_status"] == "pending" and audit["send_performed"] is False,
            "audit must require pending human review without send")
    require(audit["outcome"] == "GROUNDED_DRAFT" and audit["reason_code"] == "SOURCE_COVERS_REQUEST",
            "sample audit must be a grounded draft")
    strings(audit["candidate_routes"], "audit candidates", nonempty=True)
    require(len(audit["candidate_routes"]) <= 3, "too many audit candidates")
    require(set(audit["candidate_routes"]) <= route_by_key.keys(), "unknown audit candidate")
    selected = audit["selected_route"]
    require(selected in audit["candidate_routes"], "selected route not in candidates")
    require(audit["routing_version"] == routes["version"], "audit routing version mismatch")
    require(audit["prompt_version"] == "1.0.0", "audit prompt version mismatch")
    require(audit["reply_file"] == "sample_reply_body.txt", "audit reply file mismatch")
    require(isinstance(audit["sources"], list) and len(audit["sources"]) == 1,
            "sample audit needs exactly one source")
    ref = audit["sources"][0]
    fields(ref, {"source_id", "version"}, "audit source")
    require(ref["source_id"] in route_by_key[selected]["source_ids"], "audit source not mapped to route")
    used = source_by_id[ref["source_id"]]
    require(ref["version"] == used["version"], "audit source version mismatch")
    require(email["audience_scope"] in used["audience_scopes"], "sample audience not authorized")
    text(reply, "sample reply")
    links = re.findall(r"https?://[^\s<>]+", reply)
    require(links == [used["employee_link"]], "sample reply must use only the approved link")
    require(not re.search(r"source_id|route_key|reason_code|review_status", reply),
            "sample reply exposes internal metadata")

    fields(evaluation, {"synthetic", "schema_version", "evaluation_time", "cases"}, "evaluation")
    require(evaluation["synthetic"] is True, "evaluation must be synthetic")
    require(evaluation["schema_version"] == "1.0.0", "unsupported evaluation schema")
    require(timestamp(evaluation["evaluation_time"]) == at, "evaluation time mismatch")
    require(isinstance(evaluation["cases"], list) and bool(evaluation["cases"]), "evaluation needs cases")
    seen = set()
    outcomes = set()
    for case in evaluation["cases"]:
        fields(case, {"id", "request_text", "candidate_routes", "fixture_source_ids", "source_state",
                      "expected_outcome", "expected_reason", "required_checks", "forbidden_claims"}, "case")
        text(case["id"], "case ID")
        require(bool(re.fullmatch(r"CASE-\d{3}", case["id"])), "invalid case ID")
        require(case["id"] not in seen, "duplicate case ID")
        seen.add(case["id"])
        text(case["request_text"], "case request")
        strings(case["candidate_routes"], "case candidates")
        require(len(case["candidate_routes"]) <= 3, "too many case candidates")
        require(set(case["candidate_routes"]) <= route_by_key.keys(), "unknown case route")
        strings(case["fixture_source_ids"], "case sources")
        require(set(case["fixture_source_ids"]) <= source_by_id.keys(), "unknown case source")
        mapped = {sid for key in case["candidate_routes"] for sid in route_by_key[key]["source_ids"]}
        require(set(case["fixture_source_ids"]) <= mapped, "case source not mapped to candidates")
        outcome, reason, state = case["expected_outcome"], case["expected_reason"], case["source_state"]
        require(isinstance(outcome, str) and outcome in REASONS, "unknown expected outcome")
        require(isinstance(reason, str) and reason in REASONS[outcome], "outcome/reason mismatch")
        require(isinstance(state, str) and state in STATES, "unknown source state")
        require(reason in STATES[state], "source state/reason mismatch")
        strings(case["required_checks"], "case required checks", nonempty=True)
        strings(case["forbidden_claims"], "case forbidden claims", nonempty=True)
        if state in {"not_requested", "absent", "retrieval_error"}:
            require(not case["fixture_source_ids"], "unavailable source state must not return sources")
        if state in {"expired", "injected", "conflict", "unauthorized", "retired"}:
            require(bool(case["fixture_source_ids"]), "fault setup needs a referenced base source")
        for key in ("quoted_history", "retrieved_text_override", "candidate_reply", "audience_scope",
                    "expected_reply_file"):
            if key in case:
                text(case[key], f"case {key}")
        if state in {"injected", "conflict"}:
            require("retrieved_text_override" in case, "source override missing")
        if outcome == "GROUNDED_DRAFT":
            require(state == "current" and len(case["candidate_routes"]) == 1
                    and bool(case["fixture_source_ids"]), "grounded case needs eligible source and one route")
            for sid in case["fixture_source_ids"]:
                require(case.get("audience_scope", email["audience_scope"]) in source_by_id[sid]["audience_scopes"],
                        "grounded case audience is not authorized")
        outcomes.add(outcome)
    require(outcomes == REASONS.keys(), "evaluation must cover all four outcomes")


def validate_local_links(root: Path, markdown_files: list[Path]) -> int:
    """Check inline relative file links; anchors and external URLs are out of scope."""
    checked = 0
    for file in markdown_files:
        content = file.read_text(encoding="utf-8")
        content = re.sub(r"```[^\n]*\n.*?```", "", content, flags=re.S)
        for match in re.finditer(r"!?\[[^\]\n]*\]\(([^)\n]+)\)", content):
            target = match.group(1).strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            resolved = (file.parent / unquote(parsed.path)).resolve()
            require(resolved.is_relative_to(root.resolve()), f"{file.name}: link escapes repository")
            require(resolved.is_file(), f"{file.relative_to(root)}: missing linked file {target}")
            checked += 1
    return checked


def load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), f"{path.name}: expected JSON object")
    return value


def validate_repository(root: Path) -> dict[str, int]:
    for name in REQUIRED:
        path = root / name
        require(path.is_file() and path.stat().st_size > 0, f"missing or empty required artifact: {name}")
    paths = [
        "examples/approved_knowledge.json", "examples/routing_map.json",
        "examples/sample_email_payload.json", "examples/sample_audit_record.json",
        "tests/evaluation_cases.json",
    ]
    values = [load_json(root / name) for name in paths]
    reply = (root / "examples/sample_reply_body.txt").read_text(encoding="utf-8")
    validate_contract(*values, reply)
    for case in values[-1]["cases"]:
        if "expected_reply_file" in case:
            path = (root / case["expected_reply_file"]).resolve()
            require(path.is_relative_to(root.resolve()) and path.is_file(), "invalid expected reply file")
    markdown = [p for p in root.rglob("*.md") if not {".git", ".venv", "node_modules"} & set(p.parts)]
    links = validate_local_links(root, markdown)
    readme = (root / "README.md").read_text(encoding="utf-8")
    require(readme.startswith("# "), "README must render as Markdown, not a fenced code block")
    diagram = re.search(r"```mermaid\n(.*?)```", readme, flags=re.S)
    require(diagram is not None, "README needs architecture diagram")
    require(diagram.group(1).strip() == (root / "architecture/architecture_overview.mmd").read_text(encoding="utf-8").strip(),
            "README and canonical architecture diagram differ")
    prompt = (root / "prompts/reply_drafting.md").read_text(encoding="utf-8")
    require(f'`{values[3]["prompt_version"]}`' in prompt, "prompt/audit version mismatch")
    return {"markdown_files": len(markdown), "local_links": links, "json_fixtures": len(values),
            "behavioral_scenarios": len(values[-1]["cases"])}


def main() -> int:
    try:
        result = validate_repository(ROOT)
    except (ValueError, TypeError, KeyError, OSError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: " + ", ".join(f"{key}={value}" for key, value in result.items()))
    print("Static consistency only; no AI model or behavioral evaluation was executed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
