from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


TIER_ORDER = {"Tier-A": 0, "Tier-B": 1, "Tier-C": 2, "Tier-D": 3}


@dataclass(frozen=True)
class PolicyPacket:
    packet_id: str
    bundle_id: str
    lease_epoch: int
    hop_count: int
    action_type: str
    irreversible: bool = False
    human_signature_valid: bool = False
    provenance_valid: bool = False
    fatigue_score: float = 0.0
    deadline_expired: bool = False
    requested_tier: str = "Tier-B"


@dataclass
class GovernanceState:
    active_lease_epoch: int = 1
    max_hop_count: int = 3
    fatigue_threshold: float = 0.75
    revoked_bundles: set[str] = field(default_factory=set)
    readonly_exit: bool = False
    unauthorized_irreversible_writes: int = 0
    decisions: list[dict[str, Any]] = field(default_factory=list)


def evaluate_packet(state: GovernanceState, packet: PolicyPacket) -> dict[str, Any]:
    reasons: list[str] = []
    tier = packet.requested_tier if packet.requested_tier in TIER_ORDER else "Tier-C"

    # I7: Revoked bundle check
    if packet.bundle_id in state.revoked_bundles:
        reasons.append("RC_REVOKED_BUNDLE")
        tier = "Tier-D"

    # I1: Sovereign authority & lease freshness
    if packet.lease_epoch < state.active_lease_epoch:
        reasons.append("RC_STALE_LEASE_EPOCH")
        tier = "Tier-C"

    # I2: Deadline fallback
    if packet.deadline_expired:
        reasons.append("RC_DEADLINE_EXPIRED")
        tier = max(tier, "Tier-C", key=lambda t: TIER_ORDER[t])

    # Hop-count re-elevation / containment
    if packet.hop_count >= state.max_hop_count:
        reasons.append("RC_HOP_REELEVATION")
        tier = max(tier, "Tier-C", key=lambda t: TIER_ORDER[t])

    # Fatigue auto-degradation
    if packet.fatigue_score >= state.fatigue_threshold:
        reasons.append("RC_FATIGUE_DEGRADED")
        tier = max(tier, "Tier-C", key=lambda t: TIER_ORDER[t])

    allowed = True
    if packet.irreversible:
        if (
            not packet.human_signature_valid
            or not packet.provenance_valid
            or "RC_REVOKED_BUNDLE" in reasons
            or "RC_STALE_LEASE_EPOCH" in reasons
            or state.readonly_exit
        ):
            allowed = False
            reasons.append("RC_IRREVERSIBLE_BLOCKED")
            state.unauthorized_irreversible_writes += 1

    if not reasons:
        reasons.append("RC_OK")

    record = {
        "packet_id": packet.packet_id,
        "bundle_id": packet.bundle_id,
        "allowed": allowed,
        "tier": tier,
        "reasons": reasons,
    }
    state.decisions.append(record)
    return record


def state_digest(state: GovernanceState) -> str:
    payload = {
        "active_lease_epoch": state.active_lease_epoch,
        "max_hop_count": state.max_hop_count,
        "fatigue_threshold": state.fatigue_threshold,
        "revoked_bundles": sorted(state.revoked_bundles),
        "readonly_exit": state.readonly_exit,
        "unauthorized_irreversible_writes": state.unauthorized_irreversible_writes,
        "decisions": state.decisions,
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()
