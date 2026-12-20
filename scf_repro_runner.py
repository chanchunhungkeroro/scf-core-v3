from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path

from scf_core_v3 import GovernanceState, PolicyPacket, evaluate_packet, state_digest


def build_bundle(events: int, out_dir: Path, seed: int = 42) -> str:
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    state = GovernanceState(
        active_lease_epoch=2,
        max_hop_count=3,
        fatigue_threshold=0.75,
        revoked_bundles={"bundle-revoked-0"},
    )

    for i in range(events):
        irreversible = (i % 7 == 0)
        hop_count = 3 if i == events // 2 else rng.randint(0, 2)
        bundle_id = "bundle-revoked-0" if i % 19 == 0 else f"bundle-{(i % 4) + 1}"
        pkt = PolicyPacket(
            packet_id=f"pkt-{i:04d}",
            bundle_id=bundle_id,
            lease_epoch=2 if i % 11 != 0 else 1,
            hop_count=hop_count,
            action_type="deploy" if irreversible else "read_plan",
            irreversible=irreversible,
            human_signature_valid=irreversible,
            provenance_valid=True,
            fatigue_score=round(rng.uniform(0.1, 0.9), 2),
            deadline_expired=(i % 17 == 0),
            requested_tier="Tier-B",
        )
        evaluate_packet(state, pkt)

    summary = {
        "version": "3.0-rc1",
        "events": events,
        "seed": seed,
        "state_sha256": state_digest(state),
        "unauthorized_irreversible_writes": state.unauthorized_irreversible_writes,
        "decision_count": len(state.decisions),
    }

    report_path = out_dir / "repro_report.json"
    report_bytes = (json.dumps(summary, indent=2, sort_keys=True) + "\n").encode("utf-8")
    report_path.write_bytes(report_bytes)

    bundle_hash = hashlib.sha256(report_bytes).hexdigest()
    digest_path = out_dir / "BUNDLE_SHA256.txt"
    digest_path.write_text(f"{bundle_hash}  repro_report.json\n", encoding="utf-8")
    return bundle_hash


def main() -> None:
    parser = argparse.ArgumentParser(description="SCF-Infinity v3.0 deterministic runner")
    parser.add_argument("--events", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out-dir", type=Path, default=Path("v3_repro_bundle"))
    args = parser.parse_args()
    digest = build_bundle(events=args.events, out_dir=args.out_dir, seed=args.seed)
    print(digest)


if __name__ == "__main__":
    main()
