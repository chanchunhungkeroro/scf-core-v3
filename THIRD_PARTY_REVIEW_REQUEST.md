# Third-Party Review Request — SCF-∞ v3.0-rc1

## Outreach post (3 sentences)

SCF-∞ v3.0-rc1 is ready for independent verification: from a clean checkout, run `pytest -q test_scf_core_v3.py` (expect 3 passed) and `python3 scf_repro_runner.py --events 100 --out-dir v3_repro_bundle`. The canonical bundle SHA-256 for events=100, seed=42 is `7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc`, with `unauthorized_irreversible_writes: 2` as the expected baseline (blocked irreversible packets, not a breach). If your run reproduces that exact 64-character digest, please open a sign-off issue with your completed `THIRD_PARTY_SIGNOFF_TEMPLATE.json` (`digest_verified: true`) — one independent reproduction is the gate to v3.0.0.

Baseline note: `unauthorized_irreversible_writes: 2` is expected for events=100, seed=42 — the blocked irreversible packets are `pkt-0000` (revoked bundle and stale lease epoch) and `pkt-0077` (stale lease epoch). It is not a failure.

## How to submit

1. Use the "Third-party sign-off (v3.0-rc1)" issue template in this repository.
2. Fill in your observed digest, pytest result, environment, and verifier handle.
3. Paste the completed sign-off JSON into the issue.

## Distribution plan (GitHub first)

1. Open and pin the sign-off issue on GitHub, with the live release URL
   filled in. This is the single audit trail for sign-off submissions.
2. Send 2–3 direct requests to people most likely to actually run the
   commands (see DM template below).
3. Mirror the one-line status to X/Discord/Slack, linking to the release
   and the pinned sign-off issue.

Do not post any of the copies below until the release URL is live:
https://github.com/chanchunhungkeroro/scf-core-v3/releases/tag/v3.0-rc1

Pre-send guardrail: before sending any DM or thread post, open the filled
<ISSUE_URL> and confirm the issue itself displays the full baseline digest
`7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc` and the
`pkt-0000` / `pkt-0077` counter note, so first-time verifiers don't have to
hunt through the repo.

## X thread opener

Post 1:
SCF-∞ v3.0-rc1 is live and self-verified — now it needs one independent
reproduction to unlock v3.0.0. Release: <RELEASE_URL>

Post 2:
From a clean checkout: `pytest -q test_scf_core_v3.py` (expect 3 passed),
then `python3 scf_repro_runner.py --events 100 --out-dir v3_repro_bundle`.
Canonical SHA-256 (events=100, seed=42):
7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc

Post 3:
Baseline note: `unauthorized_irreversible_writes: 2` is expected
(pkt-0000 + pkt-0077, blocked irreversible packets — not a breach).
Reproduced the digest? Submit your sign-off here: <ISSUE_URL>

## Direct-message template (first external verifier)

Hi <NAME> — I just published SCF-∞ v3.0-rc1 (<RELEASE_URL>) and I'm
looking for one independent reproduction before v3.0.0. It takes a few
minutes from a clean checkout: `pytest -q test_scf_core_v3.py` (expect
3 passed), then `python3 scf_repro_runner.py --events 100 --out-dir
v3_repro_bundle`. The canonical digest (events=100, seed=42) is
7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc, and
`unauthorized_irreversible_writes: 2` is the expected baseline
(pkt-0000 and pkt-0077), not a failure. If your run matches, would you
paste the completed sign-off JSON into the pinned issue (<ISSUE_URL>)?
Happy to return the favour on one of your releases.
