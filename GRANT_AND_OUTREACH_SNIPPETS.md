# Grant and Outreach Snippets — SCF-∞ v3.0-rc1

Status framing: self-verified (`validation_scope: self_only`) until an
independent sign-off issue returns `digest_verified: true`. Do not claim
`third_party_verified` status yet.

## Grant paragraph

SCF-∞ v3.0-rc1, a phase-separated human–AI coordination architecture with a
reference implementation and reproducibility kit, is available at
https://github.com/chanchunhungkeroro/scf-core-v3 (release:
<RELEASE_URL — insert once the v3.0-rc1 tag is published>). The current
baseline is self-verified: the test suite passes (3 passed,
`pytest -q test_scf_core_v3.py`) and the deterministic reproducibility run
(events=100, seed=42) produces the canonical bundle SHA-256
`7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc`, with
`unauthorized_irreversible_writes: 2` as the expected baseline (blocked
irreversible packets `pkt-0000` and `pkt-0077` under revoked-bundle /
stale-lease rules). Independent third-party reproduction of that exact
digest is the stated gate to v3.0.0, and a sign-off template and issue form
are provided in the repository for external verifiers.

## One-line status update

SCF-∞ v3.0-rc1 is self-verified (3 tests passed; canonical digest
`7b6800b5e96a31704ed49e59b985bdebb742a76ca1234095b1515daf69f6e3cc`, events=100, seed=42) and awaiting one independent
reproduction to unlock v3.0.0 — repo:
https://github.com/chanchunhungkeroro/scf-core-v3
