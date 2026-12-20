---
name: Third-party sign-off (v3.0-rc1)
about: Submit an independent reproduction of the SCF-∞ v3.0-rc1 canonical digest
title: "[sign-off] v3.0-rc1 independent reproduction"
labels: ["third-party-signoff"]
---

## Independent reproduction report

Please run, from a clean checkout of the `v3.0-rc1` tag (or `main` at the release commit):

```bash
pytest -q test_scf_core_v3.py
python3 scf_repro_runner.py --events 100 --out-dir v3_repro_bundle
cat v3_repro_bundle/BUNDLE_SHA256.txt
cat v3_repro_bundle/repro_report.json
```

Expected baseline (events=100, seed=42):

- Tests: 3 passed
- Bundle SHA-256: `7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc`
- `unauthorized_irreversible_writes`: 2 — this is the expected events=100, seed=42 baseline, not a failure and not 0. The two blocked irreversible packets are `pkt-0000` (revoked bundle and stale lease epoch) and `pkt-0077` (stale lease epoch); please do not file this counter value as a bug.

## Your result

- Verifier handle:
- Environment (OS / Python version):
- Pytest result:
- Observed bundle SHA-256:
- `unauthorized_irreversible_writes` observed:
- Digest verified (true/false):

## Completed sign-off JSON

Paste your completed `THIRD_PARTY_SIGNOFF_TEMPLATE.json` here, with
`observed_bundle_sha256` filled in, `digest_verified: true` if it matches,
and your `verifier_handle`:

```json
{
  "standard": "SCF-Infinity",
  "version": "3.0-rc1",
  "target_release": "3.0.0",
  "validation_scope": "self_only",
  "events": 100,
  "seed": 42,
  "pytest_result": "3 passed",
  "expected_bundle_sha256": "7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc",
  "observed_bundle_sha256": "",
  "unauthorized_irreversible_writes_counter": 2,
  "digest_verified": false,
  "verifier_handle": "",
  "notes": "Counter reflects blocked irreversible packets under revoked-bundle / stale-lease rules in scf_core_v3.py."
}
```

## Notes

Anything that differed from the expected baseline:
