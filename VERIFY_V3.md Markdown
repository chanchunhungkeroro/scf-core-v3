# SCF-∞ v3.0-rc1 Verification Guide

1. Run unit and determinism tests:
   `pytest -q test_scf_core_v3.py`
2. Generate the reproducibility bundle:
   `python scf_repro_runner.py --events 100 --out-dir v3_repro_bundle`
3. Inspect the digest:
   `cat v3_repro_bundle/BUNDLE_SHA256.txt`
4. Confirm `unauthorized_irreversible_writes` matches expectations in `v3_repro_bundle/repro_report.json` and attach the signed `THIRD_PARTY_SIGNOFF_TEMPLATE.json` for `v3.0.0` promotion.
