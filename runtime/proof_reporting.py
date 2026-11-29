"""Read-only view over existing claim/evidence ledger, NOT a second registry."""
from __future__ import annotations

from typing import Any

from .state import evidence_index
from .claims import status_supported, LiveProofVerifier


def change_proof_summary(state: dict[str, Any], claim_id: str, *,
                         affected_files: list[str], command: str,
                         live_proof_verifier: LiveProofVerifier | None = None) -> dict[str, Any]:
    claims = [c for c in state.get('claims', []) if c.get('id') == claim_id]
    if len(claims) != 1:
        raise KeyError(f'unknown/duplicate claim id: {claim_id}')
    claim = claims[0]
    index = evidence_index(state)
    bound = []
    for item in index.values():
        metadata = item.get('metadata') or {}
        if isinstance(metadata, dict) and claim_id in metadata.get('supports_claim_ids', []):
            bound.append(item)
    live, _ = status_supported('live_verified', bound, claim=claim, live_proof_verifier=live_proof_verifier)
    locally_tested, _ = status_supported('tested', bound, claim=claim)
    level = 'HOST_VERIFIED' if live else ('LOCALLY_TESTED' if locally_tested else 'IMPLEMENTED_UNVERIFIED')
    return {
        'claim_id': claim_id, 'affected_files': list(affected_files), 'test_command': command,
        'level': level, 'evidence_ids': [item['id'] for item in bound],
        'host_verified': live, 'proof_limit': 'MODEL_EDITABLE_STATE_NEEDS_INDEPENDENT_RAW_EXECUTION_VALIDATION',
        'security_review': 'NOT_RUN',
    }
