# Third-Party Review Request — SCF-∞ v3.0-rc1

## Outreach post (3 sentences)

SCF-∞ v3.0-rc1 is ready for independent verification: from a clean checkout, run `pytest -q test_scf_core_v3.py` (expect 3 passed) and `python3 scf_repro_runner.py --events 100 --out-dir v3_repro_bundle`. The canonical bundle SHA-256 for events=100, seed=42 is `7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc`, with `unauthorized_irreversible_writes: 2` as the expected baseline (blocked irreversible packets, not a breach). If your run reproduces that exact 64-character digest, please open a sign-off issue with your completed `THIRD_PARTY_SIGNOFF_TEMPLATE.json` (`digest_verified: true`) — one independent reproduction is the gate to v3.0.0.

Baseline note: `unauthorized_irreversible_writes: 2` is expected for events=100, seed=42 — the blocked irreversible packets are `pkt-0000` (revoked bundle and stale lease epoch) and `pkt-0077` (stale lease epoch). It is not a failure.

## How to submit

1. Use the "Third-party sign-off (v3.0-rc1)" issue template in this repository.
2. Fill in your observed digest, pytest result, environment, and verifier handle.
3. Paste the completed sign-off JSON into the issue.
