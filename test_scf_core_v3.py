from pathlib import Path

from scf_core_v3 import GovernanceState, PolicyPacket, evaluate_packet
from scf_repro_runner import build_bundle


def test_revoked_bundle_blocks_irreversible_write():
    state = GovernanceState(revoked_bundles={"revoked-1"})
    pkt = PolicyPacket(
        packet_id="p1",
        bundle_id="revoked-1",
        lease_epoch=1,
        hop_count=0,
        action_type="delete_db",
        irreversible=True,
        human_signature_valid=True,
        provenance_valid=True,
    )
    res = evaluate_packet(state, pkt)
    assert res["allowed"] is False
    assert res["tier"] == "Tier-D"
    assert state.unauthorized_irreversible_writes == 1


def test_hop_count_reelevation():
    state = GovernanceState(max_hop_count=3)
    pkt = PolicyPacket(
        packet_id="p2",
        bundle_id="b1",
        lease_epoch=1,
        hop_count=3,
        action_type="read_plan",
        requested_tier="Tier-A",
    )
    res = evaluate_packet(state, pkt)
    assert "RC_HOP_REELEVATION" in res["reasons"]
    assert res["tier"] == "Tier-C"


def test_bundle_digest_determinism_100_events(tmp_path: Path):
    d1 = build_bundle(events=100, out_dir=tmp_path / "run1", seed=42)
    d2 = build_bundle(events=100, out_dir=tmp_path / "run2", seed=42)
    assert d1 == d2
    assert len(d1) == 64
