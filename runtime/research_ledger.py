from __future__ import annotations

from enum import Enum
from typing import Any
from uuid import uuid4

from .state import evidence_index, utc_now


class FindingKind(str, Enum):
    FACT = "fact"
    INFERENCE = "inference"
    HYPOTHESIS = "hypothesis"
    OPINION = "opinion"
    UNKNOWN = "unknown"


class VerificationGate(str, Enum):
    RUNTIME_VERIFIED = "runtime_verified"
    SOURCE_VERIFIED = "source_verified"
    DOCUMENTATION_VERIFIED = "doc_verified"
    UNVERIFIED = "unverified"
    DISPROVED = "disproved"


CONFIDENCE_LEVELS = {"high", "medium", "low", "unresolved"}
COVERAGE_STATES = {"unexplored", "partial", "covered", "blocked"}


class ResearchLedgerError(ValueError):
    pass


def add_research_finding(
    state: dict[str, Any],
    question: str,
    claim: str,
    *,
    kind: str | FindingKind,
    evidence_ids: list[str] | None = None,
    source_class: str | None = None,
    freshness: str | None = None,
    confidence: str | None = None,
    contradictions: list[str] | None = None,
    verification_gate: str | VerificationGate | None = None,
) -> str:
    if not question.strip() or not claim.strip():
        raise ResearchLedgerError("question and claim must be non-empty")
    try:
        finding_kind = kind if isinstance(kind, FindingKind) else FindingKind(kind)
    except ValueError as exc:
        raise ResearchLedgerError(f"unsupported finding kind: {kind}") from exc
    ids = list(evidence_ids or [])
    index = evidence_index(state)
    missing = [item for item in ids if item not in index]
    if missing:
        raise ResearchLedgerError(f"unknown evidence ids: {', '.join(missing)}")
    if finding_kind is FindingKind.FACT:
        if not ids:
            raise ResearchLedgerError("FACT requires supporting evidence")
        if all(index[item].get("type") == "inference" for item in ids):
            raise ResearchLedgerError("FACT cannot be supported only by inference evidence")
    if confidence is None:
        confidence = "unresolved" if finding_kind in {FindingKind.HYPOTHESIS, FindingKind.UNKNOWN} else "medium"
    if confidence not in CONFIDENCE_LEVELS:
        raise ResearchLedgerError(f"unsupported confidence: {confidence}")
    contradiction_list = list(contradictions or [])
    if finding_kind is FindingKind.FACT and confidence == "high" and contradiction_list:
        raise ResearchLedgerError("high-confidence FACT cannot retain unresolved contradictions")
    gate_val = None
    if verification_gate is not None:
        try:
            gate_val = verification_gate.value if isinstance(verification_gate, VerificationGate) else VerificationGate(verification_gate).value
        except ValueError as exc:
            raise ResearchLedgerError(f"unsupported verification gate: {verification_gate}") from exc
    else:
        if finding_kind is FindingKind.FACT:
            if any(index[item].get("type") in {"runtime_observation", "live_platform_test"} for item in ids):
                gate_val = VerificationGate.RUNTIME_VERIFIED.value
            elif any(index[item].get("type") in {"source_code", "source_file"} for item in ids):
                gate_val = VerificationGate.SOURCE_VERIFIED.value
            else:
                gate_val = VerificationGate.DOCUMENTATION_VERIFIED.value
        else:
            gate_val = VerificationGate.UNVERIFIED.value

    finding_id = f"rf-{uuid4().hex[:12]}"
    state.setdefault("research_findings", []).append({
        "id": finding_id,
        "question": question,
        "claim": claim,
        "kind": finding_kind.value,
        "evidence_ids": ids,
        "source_class": source_class,
        "freshness": freshness,
        "confidence": confidence,
        "contradictions": contradiction_list,
        "verification_gate": gate_val,
        "recorded_at": utc_now(),
    })
    state["updated_at"] = utc_now()
    return finding_id


def evidence_independence_groups(state: dict[str, Any], evidence_ids: list[str]) -> dict[str, list[str]]:
    index = evidence_index(state)
    groups: dict[str, list[str]] = {}
    for evidence_id in evidence_ids:
        if evidence_id not in index:
            raise ResearchLedgerError(f"unknown evidence id: {evidence_id}")
        record = index[evidence_id]
        metadata = record.get("metadata") if isinstance(record.get("metadata"), dict) else {}
        lineage = metadata.get("lineage_root") or record.get("source") or evidence_id
        key = str(lineage)
        groups.setdefault(key, []).append(evidence_id)
    return groups


def summarize_research_evidence(state: dict[str, Any], evidence_ids: list[str]) -> dict[str, Any]:
    """Summarize source independence and triangulation without inflating copied sources."""
    index = evidence_index(state)
    if not evidence_ids:
        return {
            "classification": "NO_EVIDENCE",
            "independent_path_count": 0,
            "lineage_group_sizes": [],
        }
    groups = evidence_independence_groups(state, evidence_ids)
    records = []
    for evidence_id in evidence_ids:
        if evidence_id not in index:
            raise ResearchLedgerError(f"unknown evidence id: {evidence_id}")
        records.append(index[evidence_id])
    has_primary = any(
        record.get("type") == "first_party_documentation"
        or (isinstance(record.get("metadata"), dict) and record["metadata"].get("authority") == "primary")
        for record in records
    )
    has_implementation = any(record.get("type") in {"source_code", "source_file", "runtime_observation", "live_platform_test"} for record in records)
    has_independent = any(
        isinstance(record.get("metadata"), dict) and record["metadata"].get("authority") == "independent"
        for record in records
    )
    community_only = all(
        isinstance(record.get("metadata"), dict) and record["metadata"].get("authority") == "community"
        for record in records
    )
    independent_paths = len(groups)
    if has_primary and has_implementation and independent_paths >= 2:
        classification = "PRIMARY_PLUS_IMPLEMENTATION"
    elif community_only:
        classification = "COMMUNITY_ONLY"
    elif has_primary and has_independent and independent_paths >= 2:
        classification = "PRIMARY_PLUS_INDEPENDENT_CONFIRMATION"
    elif has_primary and independent_paths >= 2:
        classification = "MULTIPLE_PRIMARY_PATHS"
    elif has_primary:
        classification = "SINGLE_PRIMARY_SOURCE"
    else:
        classification = "MIXED_OR_OTHER"
    return {
        "classification": classification,
        "independent_path_count": independent_paths,
        "lineage_group_sizes": [len(items) for items in groups.values()],
    }


def update_research_frontier(
    state: dict[str, Any],
    *,
    resolved: list[str] | None = None,
    unresolved: list[str] | None = None,
) -> None:
    frontier = state.setdefault("research_frontier", {"resolved": [], "unresolved": []})
    if resolved is not None:
        frontier["resolved"] = list(dict.fromkeys(str(item) for item in resolved if str(item).strip()))
    if unresolved is not None:
        frontier["unresolved"] = list(dict.fromkeys(str(item) for item in unresolved if str(item).strip()))
    state["updated_at"] = utc_now()


def set_research_coverage(state: dict[str, Any], dimension: str, status: str) -> None:
    if status not in COVERAGE_STATES:
        raise ResearchLedgerError(f"unsupported coverage status: {status}")
    if not dimension.strip():
        raise ResearchLedgerError("coverage dimension must be non-empty")
    state.setdefault("research_coverage", {})[dimension] = status
    state["updated_at"] = utc_now()


SOURCE_INSPECTION_STATUSES = {"discovered", "opened", "read_relevant_unit", "blocked", "skipped"}
SOURCE_INSPECTION_DIRECTIONS = {"direct", "lateral"}


def record_source_inspection(
    state: dict[str, Any], *, channel: str, source: str, direction: str,
    status: str, evidence_id: str | None = None, inspected_units: list[str] | None = None,
    reason: str | None = None,
) -> dict[str, Any]:
    """Record an inspectable *self-reported* retrieval step, never host attestation.

    A relevant-unit read must reference an existing evidence record for the
    same locator and identify specific units inspected. This is a consistency
    check; an independently verified tool trace is still required for proof.
    """
    if not channel or not channel.replace("_", "").isalnum() or not channel[0].isalpha():
        raise ResearchLedgerError("source channel identifier is invalid")
    if not isinstance(source, str) or not source.strip():
        raise ResearchLedgerError("source locator must be non-empty")
    if direction not in SOURCE_INSPECTION_DIRECTIONS:
        raise ResearchLedgerError(f"unsupported discovery direction: {direction}")
    if status not in SOURCE_INSPECTION_STATUSES:
        raise ResearchLedgerError(f"unsupported source inspection status: {status}")
    if status in {"blocked", "skipped"} and not (reason and reason.strip()):
        raise ResearchLedgerError("blocked/skipped source requires a reason")
    units = [item.strip() for item in (inspected_units or []) if isinstance(item, str) and item.strip()]
    if status == "read_relevant_unit":
        if not units:
            raise ResearchLedgerError("read_relevant_unit requires specific inspected units")
        if not evidence_id:
            raise ResearchLedgerError("read_relevant_unit requires source-linked evidence")
        evidence = evidence_index(state).get(evidence_id)
        if not evidence:
            raise ResearchLedgerError("unknown evidence id for source inspection")
        if evidence.get("source") != source:
            raise ResearchLedgerError("source locator does not match referenced evidence")
        if evidence.get("status") not in {"observed", "verified", "passed"}:
            raise ResearchLedgerError("source evidence has not been observed")
    elif evidence_id is not None and evidence_id not in evidence_index(state):
        raise ResearchLedgerError("unknown evidence id for source inspection")
    record: dict[str, Any] = {
        "channel": channel,
        "source": source,
        "direction": direction,
        "status": status,
        "evidence_id": evidence_id,
        "inspected_units": units,
        "reason": reason,
        "verification": "SELF_RECORDED_NOT_HOST_ATTESTED",
        "recorded_at": utc_now(),
    }
    state.setdefault("research_source_trail", []).append(record)
    state["updated_at"] = utc_now()
    return record


def summarize_source_inspections(state: dict[str, Any], planned_channels: list[str]) -> dict[str, Any]:
    """Report declared inspection breadth; never infer global recall or accuracy."""
    records = state.get("research_source_trail", [])
    visited = {str(item["channel"]) for item in records if item.get("status") not in {"skipped"}}
    return {
        "planned_channel_count": len(set(planned_channels)),
        "recorded_channel_count": len(visited),
        "read_relevant_unit": sum(item.get("status") == "read_relevant_unit" for item in records),
        "blocked": sum(item.get("status") == "blocked" for item in records),
        "never_examined": sorted(set(planned_channels) - visited),
        "proof_level": "SELF_REPORTED_TRACE_ONLY_NOT_HOST_ATTESTED",
        "global_completeness": "NOT_MEASURED",
    }


def summarize_candidate_novelty(state: dict[str, Any], candidates: list[dict[str, Any]]) -> dict[str, Any]:
    """Observed-set novelty; do not equate self-labeled usability with proof.

    Canonicalize exact repository URLs; different URLs are not presumed to be
    duplicates, and direct candidates precede lateral matches in attribution.
    """
    from urllib.parse import urlsplit, urlunsplit
    records: dict[str, dict[str, Any]] = {}
    seen_directions: dict[str, set[str]] = {}
    duplicate_count = 0
    index = evidence_index(state)
    for candidate in candidates:
        if not isinstance(candidate, dict) or candidate.get('direction') not in SOURCE_INSPECTION_DIRECTIONS:
            raise ResearchLedgerError('candidate must have a direct/lateral direction')
        url = candidate.get('url')
        if not isinstance(url, str) or not url.startswith(('https://', 'http://')):
            raise ResearchLedgerError('candidate must include an HTTP(S) locator')
        p = urlsplit(url)
        identity = urlunsplit((p.scheme.lower(), (p.hostname or '').lower(), p.path.rstrip('/').lower(), '', ''))
        ids = candidate.get('evidence_ids', [])
        if not isinstance(ids, list) or any(i not in index for i in ids):
            raise ResearchLedgerError('candidate references unknown evidence ids')
        seen_directions.setdefault(identity, set()).add(candidate['direction'])
        if identity in records:
            duplicate_count += 1
            # Keep the source with stronger evidence, not simply the first hit.
            if len(ids) > len(records[identity].get('evidence_ids', [])):
                records[identity] = dict(candidate)
            continue
        records[identity] = dict(candidate)
    linked_usable = 0
    for candidate in records.values():
        candidate_url = str(candidate.get('url', '')).rstrip('/').casefold()
        if candidate.get('usable') is True and any(
            index[i]['status'] in {'observed', 'passed', 'verified'}
            and isinstance(index[i].get('source'), str)
            and (index[i]['source'].rstrip('/').casefold() == candidate_url
                 or index[i]['source'].casefold().startswith(candidate_url + '/'))
            for i in candidate.get('evidence_ids', [])
        ):
            linked_usable += 1
    return {
        'total_discoveries': len(candidates),
        'unique_candidates': len(records),
        'duplicates': duplicate_count,
        'incremental_lateral_candidates': sum(dirs == {'lateral'} for dirs in seen_directions.values()),
        'evidence_linked_usable': linked_usable,
        'global_recall': 'NOT_MEASURED',
        'proof_level': 'SELF_REPORTED_NOT_HOST_ATTESTED',
    }


def record_hypothesis_assessment(state: dict[str, Any], *, hypothesis: str,
                                 alternative: str, test: str, outcome: str,
                                 evidence_ids: list[str] | None = None) -> dict[str, Any]:
    """Link counterhypothesis outcome to the existing evidence ledger."""
    if not all(isinstance(x, str) and x.strip() for x in (hypothesis, alternative, test)):
        raise ResearchLedgerError('hypothesis, alternative and discriminating test must be nonempty')
    if outcome not in {'supported', 'refuted', 'inconclusive', 'not_run'}:
        raise ResearchLedgerError('unsupported assessment outcome')
    ids = list(evidence_ids or [])
    if outcome in {'supported', 'refuted', 'inconclusive'} and not ids:
        raise ResearchLedgerError('tested hypothesis outcome needs linked evidence')
    if any(x not in evidence_index(state) for x in ids):
        raise ResearchLedgerError('hypothesis references unknown evidence ids')
    assessment = {
        'hypothesis': hypothesis, 'alternative': alternative,
        'discriminating_test': test, 'outcome': outcome, 'evidence_ids': ids,
        'proof_level': 'SELF_REPORTED_NOT_HOST_ATTESTED',
        'recorded_at': utc_now(),
    }
    state.setdefault('research_hypotheses', []).append(assessment)
    state['updated_at'] = utc_now()
    return assessment
