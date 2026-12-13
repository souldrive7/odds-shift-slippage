# OpenTimestamps proofs of the PREREG_v2 stage

The four proofs in this folder date four files of the repository before PREREG_v2's draw results were read (its
first results: supplement Table S-P, row P39): the analysis plan PREREG_v2 (Table S-P, row P29), the two draw-diagnostic scripts fixed before the analysis
freeze (deviation C42 (j) and (k)) and the hand wording of the analysis day (C42 (e) and (g)). Each `.ots` file is a
detached OpenTimestamps proof of the file named beside it below: it commits to that file's SHA-256 digest and, through
the OpenTimestamps calendars, to Bitcoin block headers. The first registered draw results of PREREG_v2 were committed
on 2026-09-24 at 05:23 UTC (Table S-P, row P39); every block below was mined on 2026-09-21.

No other plan has a proof here: PREREG_v1, PREREG_v3 and PREREG_v4 to PREREG_v15 have no third-party time anchor
(`prereg/README.md` says what their order rests on).

| proof | file (path in this repository) | SHA-256 of the file | earliest Bitcoin block: height, time (UTC) | further Bitcoin attestations | stamped / upgraded (UTC) |
|---|---|---|---|---|---|
| `PREREG_v2_capsel.md.ots` | `prereg/PREREG_v2_capsel.md` | `75c75c5076e389183c7c01b36d4209de26578b091495fb93933168330e3774e5` | 967971, 2026-09-21 09:33:30 | 967975, 967999 | 2026-09-21 08:49 / 2026-09-22 04:07 |
| `ecir_capsel_hand_wording.md.ots` | `docs/ecir_capsel_hand_wording.md` | `ec78c0e8b8cefe5127994f6cbf368854e179ba28414b031cb7873d23dc592c7e` | 967981, 2026-09-21 11:48:42 | 967984, 967999 | 2026-09-21 10:44 / 2026-09-22 04:07 |
| `capsel_draw_slippage.py.ots` | `code/capsel_draw_slippage.py` | `ebe8d6384681cbdd82abf520d638b6742d41588158ccb2eea5ad7a196e8c3f71` | 967988, 2026-09-21 12:31:33 | 967991, 967999 | 2026-09-21 12:21 / 2026-09-22 04:08 |
| `capsel_secondary_metrics.py.ots` | `code/capsel_secondary_metrics.py` | `ae24fae6e0bb7b88ded125e7b17669f509279bca198d41569d0631593e9e1fdd` | 968006, 2026-09-21 15:10:54 | 968007, 968040 | 2026-09-21 14:26 / 2026-09-22 04:08 |

A block's time is an upper bound: the file existed before that block was mined. "Stamped" is when the proof was taken
(it was then pending on the calendars); "upgraded" is when the calendars' path into the Bitcoin block headers was
merged into it, which makes the proof self-contained. The proofs are shipped byte for byte as upgraded.

## How to verify

Verify with `ots verify` (the OpenTimestamps client) beside the file named: copy the proof next to that file, for
example `cp prereg/timestamps/PREREG_v2_capsel.md.ots prereg/` and then `ots verify prereg/PREREG_v2_capsel.md.ots`
(the client reads the Bitcoin block headers from a node), or drop the proof and the file into the opentimestamps.org
verifier. Without either: compute the SHA-256 of the file and compare it with the proof's leaf digest (the 32 bytes
after the proof's header and its SHA-256 tag), then follow the proof's operations to each Bitcoin attestation and
compare the result with the merkle root of the block it names.

Checked on 2026-10-02 for this repository: each proof's leaf digest equals the SHA-256 of the file in the table, and
the commitment of each of its Bitcoin attestations equals the merkle root of the block it names (block headers fetched
by height from a public block explorer; nothing else was sent).

Salted digests only: when a proof was taken, the calendars received the file's digest combined with a random nonce,
never the file or its plain digest. Further proofs, taken from 2026-09-21 to 2026-09-23, are released with the
development repository: of the deviations log and of the release manifests as they then stood (versions that the log
has since extended), of the analysis runbook (three versions), of a manifest prepared for the analysis day (seven
versions), the first proof of the hand wording (it dates an earlier version of that file) and a second proof, of
2026-09-22, of the hand wording as shipped here.
