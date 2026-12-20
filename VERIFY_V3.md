# SCF-∞ v3.0-rc1 Verification Guide

1. Run unit and determinism tests:
   `pytest -q test_scf_core_v3.py`
2. Generate the reproducibility bundle:
   `python scf_repro_runner.py --events 100 --out-dir v3_repro_bundle`
3. Inspect the digest:
   `cat v3_repro_bundle/BUNDLE_SHA256.txt`
4. Confirm `unauthorized_irreversible_writes` matches expectations in `v3_repro_bundle/repro_report.json` and attach the signed `THIRD_PARTY_SIGNOFF_TEMPLATE.json` for `v3.0.0` promotion.

## Expected v3.0-rc1 baseline (events=100, seed=42)

- Tests: 3 passed (`pytest -q test_scf_core_v3.py`)
- Canonical bundle SHA-256: `7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc`
- `unauthorized_irreversible_writes`: **2** (expected baseline, not 0)

The counter increments when an irreversible packet is blocked under the
revoked-bundle (`RC_REVOKED_BUNDLE`) or stale-lease-epoch
(`RC_STALE_LEASE_EPOCH`) rules, even when `human_signature_valid` is true.
With events=100 and seed=42, the two blocked irreversible packets are
`pkt-0000` (revoked bundle and stale lease epoch) and `pkt-0077`
(stale lease epoch). In other words, the counter currently reflects
blocked irreversible writes under the reference semantics; do not report
it as 0 in release notes or sign-off documents.
