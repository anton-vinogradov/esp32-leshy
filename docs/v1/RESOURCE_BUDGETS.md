# ESP32-Leshy 1.x — resource budget ledger

*Read in: **English** · [Русский](RESOURCE_BUDGETS.ru.md)*

## Screenshot privacy — RB-M270 (26 December 2026)

The ordinary dev.392 build uses **238,848 B** of static RAM (+8 B) and
**3,633,792 B** of linked flash. The **3,634,288 B** app (+176 B) leaves
**560,016 B** in the OTA slot, **35,728 B** above the 512 KiB reserve.
Both capture paths reuse the existing 480 B row buffer. Heap use on hardware remains unverified.

App SHA-256 `80128a7dee46a81755cd67a6f27010d6023732e6cf9b2779425ee69c71624713`.
Embedded ELF SHA-256 `f3818d004d45fd7fd84fb1832360da48688124b64a913acefc41d4b28c7ab8af`.

## Previous build, hardware blocked — RB-M269 (14 September 2026)

Ordinary dev.391, source `18b4798`: static RAM **238840 B** (+104 vs dev.390),
linked flash **3633604 B**, app **3634112 B**, OTA free **560192 B**
(35904 B above the floor). First client evidence adds fixed tracker state; the
temporary password reuses the metadata sprite/cache without caching the secret.
Full tracked host suite, focused regressions and ASan/UBSan passed.
[Deployment blocker](../../tests/hil/evidence/wifi-product-network-dev391-console-blocker.json):
one original-DIV app write verified, runtime/heap unknown after USB silence,
including one reset. Second DIV untouched; no new HIL or heap acceptance.

## Previous product delta — RB-M268 (14 September 2026)

Ordinary dev.390, firmware `80b653c`: static RAM **238736 B** (+872 vs dev.388),
linked flash **3632704 B**, app **3633200 B**, OTA free **561104 B**
(36816 B above the 512 KiB floor). No PSRAM or full-screen buffer dependency.
[Checked name-listener delta](../../tests/hil/evidence/wifi-name-listen-1.0.0-dev.390.json):
13 TFT frames; countdown 26 dynamic / zero static pixels; passive no-name window
20.001 s, touch Stop at 1.056 s, same-network scan restoration. Final source heap
total/free/min **139556/63704/20756 B**, receiver **139556/58064/14940 B**.
Both Home/none/lease 0; no SD operations or scan-queue drops. Before cleanup the
separate bounded history retained **64/747** observations, dropping **683** for
capacity; the live catalog is separate. Final zero counters are not a lossless
recording claim. No heap-invariance, client-association or broad-matrix credit.
[Earlier failures](../../tests/hil/evidence/wifi-name-listen-dev389-390-failures.json)
retain the runner identity error, unresolved query timeout and incomplete USB
capture followed by a misleading cross-deadline retry. Automatic capture retries
are disabled in this timed runner; a later pass does not establish the USB root cause.

## Previous product delta — RB-M267 (14 September 2026)

Ordinary dev.388 on both DIVs: static RAM **237864 B**, linked flash **3624264 B**,
app **3624768 B**, OTA free **569536 B** (45248 B above the 512 KiB floor).
No PSRAM dependency or full-screen framebuffer added. Firmware/runner `a42deb5`.
[Checked two-board record](../../tests/hil/evidence/wifi-product-network-1.0.0-dev.388.json):
8 TFT frames; countdown 29 changed dynamic / 0 static pixels; deadline Stop
observed by the host at 60.395 s, including polling latency. Final source heap
total/free/min **140428/64576/21632 B**, receiver **140428/58944/16344 B**.
Both Home/none/lease 0, zero drops/SD operations. These are endpoint measurements,
not heap invariance, endurance, optical flicker or a broad-matrix acceptance.
The configured 2 dBm limit applies after Wi-Fi starts; startup uses PHY default.

## Previous blocked deployment — RB-M266 (14 September 2026)

Ordinary Wi-Fi test-network role: dev.386 static RAM **237864 B** (+512),
app **3624096 B**, OTA free **570208 B**. Full host checks passed; source-board
startup failed before AP testing. Dev.387 startup logging/retry-budget follow-up:
static RAM **237864 B**, linked flash **3624272 B**, app **3624768 B**,
OTA free **569536 B** (45248 B above floor). Clean-target delta and build passed.
At that checkpoint the follow-up could not connect to the original's bootloader
and was not written. After physical reconnection, dev.387 and dev.388 booted;
RB-M267 records the subsequent narrow acceptance, not proof of the root cause.
[Blocked deployment digest](../../tests/hil/evidence/wifi-product-network-dev386-boot-blocker.json).
Safe-Mode heap is not comparable with a working AP; no runtime heap-invariance,
two-DIV acceptance, feature credit or cadence reset is claimed.

## Previous menu delta — RB-M265 (14 September 2026)

Dev.385 menu grouping: static RAM **237352 B** (unchanged), linked flash **3618768 B**,
app **3619264 B** (+208 B), OTA free **575040 B** (50752 B above the floor).
[Exact-image menu delta](../../tests/hil/evidence/wifi-menu-1.0.0-dev.385.json):
10 route states / 5 TFT captures; final heap total/free/min 140940/66948/66840 B,
Home/none/lease 0, zero drops/SD operations. This did not start a radio, so its
heap is not a comparison with a live scan or an endurance claim.

## Previous card/graph baseline — RB-M264

Dev.384: static RAM **237352 B** (+1344 vs dev.381), linked flash **3618560 B**,
app **3619056 B**, OTA free **575248 B** (50960 B above the 512 KiB floor).
Firmware tree: `fea94d0114bb6bff348e1ab383f25d6ec937e417`.
No PSRAM dependency or full-screen framebuffer was added. Fixed retained text
and shared row sprites serve the card; channel bars write final-colour deltas.
[Exact-image UI evidence](../../tests/hil/evidence/wifi-ui-1.0.0-dev.384.json):
final heap total/free/min-free 140940/59452/17740 B, zero SD operations/drops and
lease 0. One endpoint is **not** heap-invariance/endurance acceptance.
Dev.382 stale-scene failure and dev.383 RU width failure led to focused repairs.
The existing broad HIL matrix is still due; Wi-Fi UX deltas do not reset it.

Document status: **accepted S1 baseline, active S5 — product build/heap/storage,
cross-radio release endurance and controlled power-cut are measured; externally
instrumented shared-bus/power measurements remain open**.

This ledger prevents measurements, planning limits, and legacy numbers from being
treated as the same thing. It is the budget source of truth until an accepted ADR
defines the 1.x partition and memory policy.

## Evidence classes

- `measured` — reproduced from a named build or physical HIL record;
- `reference` — useful comparison that is not a 1.x budget;
- `guardrail` — a provisional limit that new work must respect or explicitly review;
- `unknown` — no defensible measurement exists yet.

## Current measurements

| ID | Class | Quantity | Result | Scope and evidence |
|---|---|---|---|---|
| RB-M01 | measured | physical flash / PSRAM | 16,777,216 B Quad flash; PSRAM absent | board-01 probe 0.1.1, `E-HIL-001` |
| RB-M02 | measured | current app/storage slots | app0/app1 3,342,336 B each; filesystem 1,572,864 B | board-01 partition inventory; current probe layout, not accepted 1.x layout |
| RB-M03 | measured | HIL probe build | 354,548 B linked flash, 23,872 B static RAM; app image 354,960 B; factory image 420,496 B | probe 0.1.1, `E-BUILD-002`; evidence tool only |
| RB-M04 | measured | HIL probe runtime heap | total 387,360 B; free 347,224 B; minimum observed 342,040 B | board-01 native-USB inventory after boot |
| RB-R01 | reference | 0.x + feasibility prototype build | 1,995,896 B linked flash; 98,748 B static RAM | `E-BUILD-001`; neither a clean target nor an upper product budget |
| RB-M05 | measured | physical flash path | 80 MHz; full 16 MiB backup/restore hash-verified; native upload 460800, CP2102 reliable at 230400 | `E-HIL-004` |
| RB-M06 | measured | independent clean target build | 320,952 B linked flash; 22,576 B static RAM; app image 321,360 B; factory image 386,896 B | pinned toolchain, no dependencies/legacy sources, `E-BUILD-003` |
| RB-M07 | measured | clean target runtime | heap total 389,680 B; free 349,660 B; minimum observed 344,512 B; runtime-ready milestone 7,224 µs | board-01 native USB, `E-HIL-006`; no display/input/source/storage |
| RB-M08 | measured | first interactive target | 391,719 B linked flash; 24,460 B static RAM; app/factory images 392,128/457,664 B; interactive-ready 362,960 µs; heap total/free/min 386,256/343,420/338,272 B | board-01 `0.2.0-interactive-measure`, `E-BUILD-004`/`E-HIL-007`; display + read-only input, no storage/source |
| RB-M09 | measured | automated UI target | 394,843 B linked flash; 26,388 B static RAM; app/factory images 395,248/460,784 B; interactive-ready 368,941 µs; heap total/free/min 384,328/341,492/336,344 B | board-01 `0.3.0-ui-automation-measure`, `E-BUILD-005`/`E-HIL-008`; actual TFT capture + probe Navigator, no storage/source |
| RB-M10 | measured | storage-contract target | 395,115 B linked flash; 26,388 B static RAM; app/factory images 395,520/461,056 B; interactive-ready 368,949 µs; heap total/free/min 384,328/341,492/336,344 B | board-01 `0.4.0-storage-contract-measure`, `E-BUILD-006`/`E-HIL-009`; host atomicity + read-only contract report, filesystem not mounted |
| RB-M11 | measured | storage-guard target | 395,627 B linked flash; 26,388 B static RAM; app/factory images 396,032/461,568 B; interactive-ready 368,955 µs; heap total/free/min 384,328/341,492/336,344 B | board-01 `0.5.0-storage-guard-measure`, `E-BUILD-007`/`E-HIL-010`; fail-closed write permit + read-only guard report, filesystem not mounted |
| RB-M12 | measured | capability-home target | 396,243 B linked flash; 26,436 B static RAM; app/factory images 396,640/462,176 B; interactive-ready 373,119 µs; heap total/free/min 384,280/341,444/336,296 B | board-01 `0.6.0-capability-home-measure`, `E-BUILD-008`/`E-HIL-011`; capability projection + disabled reasons + Diagnostics launch/Back |
| RB-M13 | measured | runtime-lease target | 396,887 B linked flash; 26,468 B static RAM; app/factory images 397,296/462,832 B; interactive-ready 373,130 µs; heap total/free/min 384,248/341,412/336,264 B | board-01 `0.7.0-runtime-leases-measure`, `E-BUILD-009`/`E-HIL-012`; 1,000 Diagnostics open/Back cycles, zero leaked leases or heap change; Back/release p99/max 98.801/99.345 ms |
| RB-M14 | measured | Survey-contract target | 397,571 B linked flash; 26,468 B static RAM; app/factory images 397,968/463,504 B; interactive-ready 373,112 µs; heap total/free/min 384,248/341,412/336,264 B | board-01 `0.8.0-survey-contract-measure`, `E-BUILD-010`/`E-HIL-013`; bounded model/passive ingress/golden controller, radio untouched |
| RB-M15 | measured | golden Survey UI target | 405,223 B linked flash; 31,156 B static RAM; app/factory images 405,632/471,168 B; interactive-ready 372,519 µs; heap total/free/min 379,560/336,724/331,576 B | board-01 `0.9.0-survey-golden-ui-measure`, `E-BUILD-011`/`E-HIL-014`; 64-slot in-memory Session + rendered three-record workflow, RF off |
| RB-M16 | measured | Session-codec target | 416,175 B linked flash; 48,628 B static RAM; app/factory images 416,576/482,112 B; interactive-ready 372,497 µs; heap total/free/min 362,088/319,252/314,104 B | board-01 `0.10.0-session-codec-measure`, `E-BUILD-012`/`E-HIL-015`; bounded 12,288 B segment + manifest/reopen workspace, three-record round-trip, no storage/RF |
| RB-M17 | measured | bounded SessionStore target | 458,847 B linked flash; 74,148 B static RAM; app/factory images 459,248/524,784 B; interactive-ready 372,545 µs; heap total/free/min 336,568/293,732/288,584 B | board-01 `0.11.0-session-store-measure`, `E-BUILD-013`/`E-HIL-016`; two maximum-size RAM generations, auto-publish/reopen/corrupt-new fallback, no persistent storage/RF |
| RB-M18 | measured | offline Library target | 465,563 B linked flash; 79,132 B static RAM; app/factory images 465,968/531,504 B; interactive-ready 393,829 µs; heap total/free/min 331,584/288,748/283,600 B | board-01 `0.12.0-library-offline-measure`, `E-BUILD-014`/`E-HIL-017`; bounded List/Detail over one reopened RAM Session, UI lease only, volatile/RF-off provenance |
| RB-M19 | measured | bounded Library-export target | 467,247 B linked flash; 79,772 B static RAM; app/factory images 467,648/533,184 B; interactive-ready 393,850 µs; heap total/free/min 330,944/288,108/282,960 B | board-01 `0.13.0-library-export-measure`, `E-BUILD-015`/`E-HIL-018`; explicit Export Ready + deterministic serial NDJSON, no file/media write |
| RB-M20 | measured | read-only storage-discovery target | 469,199 B linked flash; 80,588 B static RAM; app/factory images 469,600/535,136 B; interactive-ready 393,904 µs; heap total/free/min 330,128/287,292/282,144 B | board-01 `0.14.0-storage-discovery-measure`, `E-BUILD-016`/`E-HIL-019`; GPIO38 sampled non-authoritatively, no mount/write |
| RB-M21 | measured | mount-policy target | 470,215 B linked flash; 80,588 B static RAM; app/factory images 470,624/536,160 B; interactive-ready 393,889 µs; heap total/free/min 330,128/287,292/282,144 B | board-01 `0.15.0-mount-policy-measure`, `E-BUILD-017`/`E-HIL-020`; SDFS refused for no RO guarantee; no SD/SPI execution |
| RB-M22 | measured | SD RO protocol-plan target | 471,099 B linked flash; 81,100 B static RAM; app/factory images 471,504/537,040 B; interactive-ready 393,887 µs; heap total/free/min 329,616/286,780/281,632 B | board-01 `0.16.0-sd-ro-protocol-measure`, `E-BUILD-018`/`E-HIL-021`; fixed identification-only commands, execution disabled |
| RB-M23 | measured | SD transcript-parser target | 472,987 B linked flash; 81,804 B static RAM; app/factory images 473,392/538,928 B; interactive-ready 393,906 µs; heap total/free/min 328,912/286,076/280,928 B | board-01 `0.17.0-sd-parser-measure`, `E-BUILD-019`/`E-HIL-022`; synthetic transcript, physical SPI disabled |
| RB-M24 | measured | fake SD transport target | 474,959 B linked flash; 82,316 B static RAM; app/factory images 475,360/540,896 B; interactive-ready 393,888 µs; heap total/free/min 328,400/285,564/280,416 B | board-01 `0.18.0-sd-transport-measure`, `E-BUILD-020`/`E-HIL-023`; 11 fake exchanges, physical transports rejected |
| RB-M25 | measured | SD SPI wire-codec target | 476,051 B linked flash; 82,828 B static RAM; app/factory images 476,448/541,984 B; interactive-ready 393,870 µs; heap total/free/min 327,888/285,052/279,904 B | board-01 `0.19.0-sd-wire-measure`, `E-BUILD-021`/`E-HIL-024`; bounded byte framing only, execution disabled |
| RB-M26 | measured | physical SD identification target | 479,659 B linked flash; 84,300 B static RAM; app/factory images 480,064/545,600 B; interactive-ready 393,896 µs; heap total/free/min 326,416/283,944/278,668 B | board-01 `0.20.0-sd-physical-id-measure`, `E-BUILD-022`/`E-HIL-025`; three stable guarded 400 kHz identity runs, no mount/write |
| RB-M27 | measured | physical SD LBA0 target | 483,319 B linked flash; 86,764 B static RAM; app/factory images 483,728/549,264 B; interactive-ready 393,909 µs; heap total/free/min 323,952/281,480/276,204 B | board-01 `0.21.0-sd-sector0-measure`, `E-BUILD-023`/`E-HIL-026`; one guarded CMD17, MBR metadata/fingerprint only, no mount/write |
| RB-M28 | measured | physical FAT32 boot-sector target | 487,071 B linked flash; 90,340 B static RAM; app/factory images 487,472/553,008 B; interactive-ready 393,881 µs; heap total/free/min 320,376/277,904/272,628 B | board-01 `0.22.0-sd-boot-inspect-measure`, `E-BUILD-024`/`E-HIL-027`; two guarded metadata blocks confirm FAT32 geometry, no mount/directory/file/write |
| RB-M29 | measured | metadata-only FAT32 root-sector target | 492,119 B linked flash; 95,620 B static RAM; app/factory images 492,528/558,064 B; interactive-ready 393,903 µs; heap total/free/min 315,096/272,516/267,208 B | board-01 `0.23.0-sd-root-metadata-measure`, `E-BUILD-025`/`E-HIL-028`; one derived directory sector, counts/CRC only, names omitted and buffer zeroed |
| RB-M30 | measured | metadata-only FAT32 root-cluster target | 492,743 B linked flash; 95,620 B static RAM; app/factory images 493,152/558,688 B; interactive-ready 393,904 µs; heap total/free/min 315,096/272,516/267,208 B | board-01 `0.24.0-sd-root-cluster-measure`, `E-BUILD-026`/`E-HIL-029`; end marker after two bounded sectors, complete root metadata counts, no names/file data/mount/write |
| RB-M31 | measured | FAT32 FSInfo target + shared SD workspace | 493,799 B linked flash; 90,004 B static RAM; app/factory images 494,208/559,744 B; interactive-ready 393,919 µs; heap total/free/min 320,712/278,132/272,824 B | board-01 `0.25.0-sd-fsinfo-measure`, `E-BUILD-027`/`E-HIL-030`; technical free/next hints only, no FAT/name/file/mount/write; shared workspace recovers 5,616 B static RAM vs 0.24 |
| RB-M32 | measured | FAT32 reserved/root-entry cross-check | 500,007 B linked flash; 90,004 B static RAM; app/factory images 500,416/565,952 B; interactive-ready 393,901 µs; heap total/free/min 320,712/278,240/272,964 B | board-01 `0.27.0-sd-fat-reserved-measure`, `E-BUILD-029`/`E-HIL-032`; +6,208 B linked flash vs 0.25 with no static-RAM growth; exactly FAT[0…2], no chain/name/file/mount/write |
| RB-M33 | measured | guarded physical FAT SessionStore | 572,655 B linked flash; 94,996 B static RAM; app/factory images 573,056/638,592 B; interactive-ready 391,564 µs; heap total/free/min 315,720/272,648/237,716 B | board-01 `0.28.0-sd-session-store-measure`, `E-BUILD-030`/`E-HIL-033`; FAT mount plus two real generations, unmount/remount/read-only reopen; 440 logical B written inside a 64 KiB guard; retry writes 0 B |
| RB-M34 | measured | ESP-IDF SDSPI SessionStore throughput | 615,159 B linked flash; 99,932 B static RAM; app/factory images 615,568/681,104 B; interactive-ready 391,482 µs; heap total/free/min 309,504/266,460/233,464 B | board-01 `0.29.0-sd-session-throughput-measure`, `E-BUILD-031`/`E-HIL-034`; 32 commits at actual 4 MHz, p50/p95/p99 405,729/571,276/591,651 µs, generation 32 survives remount; 7,040 logical B and 2,195,456 B physical delta inside 4 MiB guard; retry writes 0 B |
| RB-M35 | measured | software-reset harness and physical matrix | 626,155 B linked flash; 99,932 B static RAM; app/factory images 626,560/692,096 B; interactive-ready 391,524 µs; heap total/free/min 309,504/266,676/233,656 B | board-01 `0.30.0-sd-session-reset-measure`, `E-BUILD-032`/`E-HIL-035`; +10,996 B linked flash and zero static-RAM delta vs 0.29; six boundaries recover 1/1/1/1/1/2 with unchanged prior hashes and zero recovery writes; boundary 4 required one fail-closed read-only readiness retry |
| RB-M36 | measured | shared SessionStore validation/recovery workspace | 621,479 B linked flash; 95,260 B static RAM; app/factory images 621,888/687,424 B; interactive-ready 391,554 µs; heap total/free/min after boundary-6 HIL 314,176/271,348/238,460 B | board-01 `0.31.0-sd-session-ram-review`, `E-BUILD-033`/`E-HIL-036`; one redundant 4,672 B `SurveySession` removed, restoring 3,044 B headroom below RB-03; guarded boundary 6 recovers generation 2 with unchanged prior hashes and zero recovery writes |
| RB-M37 | measured | passive Wi-Fi source ingress | 1,016,688 B linked flash; 113,600 B static RAM; app/factory images 1,017,088/1,082,624 B; interactive-ready 391,729 µs; heap total/free/min after 32 scans 288,160/244,664/186,376 B | board-01 `0.32.0-wifi-passive-ingress-measure`, `E-BUILD-034`/`E-HIL-037`; 32/32 passive scans accept 414 observations with zero drop/reject; p50/p95/p99 370/504/546 encoded B/s; RB-06 requires 2,184 B/s, while current fsync-per-generation SD workload provides 536 B/s |
| RB-M38 | measured | fixed queue + batched SD service rate | 1,018,192 B linked flash; 114,200 B static RAM; app/factory images 1,018,592/1,084,128 B; interactive-ready 393,709 µs; heap total/free/min after HIL 287,560/244,324/211,328 B | board-01 `0.33.0-sd-session-batch-throughput-measure`, `E-BUILD-035`/`E-HIL-038`; fixed FIFO/policy add 600 B static RAM; 32×64-observation commits deliver 9,068 encoded B/s and pass the 2,184 B/s requirement by 4.15x; real-source integration remains open |
| RB-M39 | measured | real passive Wi-Fi→FIFO→persistent SessionStore | 1,027,804 B linked flash; 119,656 B static RAM; app/factory images 1,028,208/1,093,744 B; interactive-ready 393,741 µs; heap total/free/min after HIL 282,104/238,028/149,308 B | board-01 `0.34.0-wifi-passive-persist-measure`, `E-BUILD-036`/`E-HIL-039`; the 64-entry ring uses 4,672 B; 29 real observations, high-water 9, zero drops, latency batch, remount reopen; 6,921 encoded B/s passes RB-06 by 3.17x |
| RB-M40 | measured | current-boot persistent Library admission/export | 1,029,116 B linked flash; 120,264 B static RAM; app/factory images 1,029,520/1,095,056 B; interactive-ready 393,726 µs; heap total/free/min after HIL 281,496/237,420/147,692 B | board-01 `0.35.0-persistent-library-admission-measure`, `E-BUILD-037`/`E-HIL-040`; 52 real observations, high-water 18/64, zero drops, size batch, remount reopen; 12,957 encoded B/s passes RB-06 by 5.93x; ordinary Library List/Detail/Export uses persistent/real provenance and releases lease 5→0 |
| RB-M41 | measured | pre-release firmware build identity | 1,029,312 B linked flash; 120,328 B static RAM; app/factory images 1,029,712/1,095,248 B; interactive-ready 393,728 µs; heap total/free/min after device-smoke 281,432/238,768/233,372 B | board-01 `0.36.0-prerelease-build-identity-measure`, `E-BUILD-038`/`E-HIL-042`; +196 B linked flash/+64 B static RAM, full ELF SHA-256 agrees across candidate/cold boot/metrics; Home/Diagnostics/Back retain zero visual mismatch |
| RB-M42 | measured | pre-release HIL session envelope | 1,030,684 B linked flash; 120,368 B static RAM; app/factory images 1,031,088/1,096,624 B; interactive-ready 393,722 µs; heap total/free/min after device-smoke 281,392/238,728/233,332 B | board-01 `0.37.0-prerelease-test-session-measure`, `E-BUILD-039`/`E-HIL-043`; +1,372 B linked flash/+40 B static RAM; begin/end state binds the 128-bit run ID and app identity without a hardware lease; all three TFT comparisons retain zero mismatch |
| RB-M43 | measured | product Survey workflow plus extended pre-release HIL | 1,033,560 B linked flash; 120,400 B static RAM; app/factory images 1,033,968/1,099,504 B; interactive-ready 393,720 µs; heap total/free/min after the full workflow 281,360/238,696/233,300 B | board-01 `0.38.0-product-survey-workflow-measure`, `E-BUILD-040`/`E-HIL-046`; +2,876 B linked flash/+32 B static RAM; Setup→Running→Stop & Commit→Library→export with ten zero-mismatch TFT comparisons and simulated/RAM/RF-off provenance |
| RB-M44 | measured | product source→FIFO pipeline plus visible progress | 1,035,232 B linked flash; 120,488 B static RAM; app/factory images 1,035,632/1,101,168 B; interactive-ready 393,815 µs; heap total/free/min after the workflow 281,272/238,608/233,212 B | board-01 `0.39.0-product-survey-pipeline-measure`, `E-BUILD-041`/`E-HIL-047`; +1,672 B linked flash/+88 B static RAM; existing ring 64 is reused, pipeline reports 3 received/3 forwarded/high-water 3/drop 0 and Stop trigger, with ten visual mismatches 0 |
| RB-M45 | measured | fail-closed product source/store admission | 1,037,472 B linked flash; 120,488 B static RAM; app/factory images 1,037,872/1,103,408 B; interactive-ready 393,836 µs; heap total/free/min after the workflow 281,272/238,608/233,212 B | board-01 `0.40.0-product-admission-policy-measure`, `E-BUILD-042`/`E-HIL-048`; +2,240 B linked flash/zero static-RAM delta; exact product root/read-only recovery/explicit bounded write/combined lease policy, revision-4 query, and ten visual mismatches 0 without hardware I/O |
| RB-M46 | measured | background physical-keypad frontend | 1,039,304 B linked flash; 120,576 B static RAM; app/factory images 1,039,712/1,105,248 B; interactive-ready 394,001 µs; heap total/free/min after the workflow 281,184/233,556/228,160 B | board-01 `0.41.0-keypad-frontend-measure`, `E-BUILD-043`/`E-HIL-049`; +1,832 B linked flash/+88 B static RAM, plus 5,052 B measured heap cost for the dedicated task/16-entry queue; maximum physical sample gap remains 5 ms during the full HIL run |
| RB-M47 | measured | press-only/batched keypad attempt | 1,039,480 B linked flash; 120,584 B static RAM; app/factory images 1,039,888/1,105,424 B; interactive-ready 393,977 µs; heap total/free/min after the workflow 281,176/233,548/228,152 B | board-01 `0.42.0-keypad-burst-measure`, `E-BUILD-044`/`E-HIL-051`; +176 B linked flash/+8 B static RAM vs 0.41; automatic HIL passed but the physical burst overflowed the 16-entry press queue |
| RB-M48 | measured | accepted lossless keypad burst buffer | 1,039,504 B linked flash; 120,584 B static RAM; app/factory images 1,039,904/1,105,440 B; interactive-ready 393,998 µs; heap total/free/min after the workflow 281,176/233,140/227,744 B | board-01 `0.43.0-keypad-burst-buffer-measure`, `E-BUILD-045`/`E-HIL-052`; +24 B linked flash/zero static RAM and 408 B measured free/min-heap cost vs 0.42 for queue 64; physical high-water 6/64, 50/50 dispatched, zero drops, sample gap 5 ms |
| RB-M49 | measured | read-only product SD boot recovery | 1,053,188 B linked flash; 120,696 B static RAM; app image 1,053,600 B; generic interactive-ready 394,166 µs and heap total/free/min 281,064/232,984/227,516 B; enrolled cold-boot interactive-ready 564,144 µs and heap total/free/min 281,064/232,628/199,708 B | board-01 `0.44.0-sd-readonly-driver-measure`, `E-BUILD-046`/`E-HIL-053`; +13,684 B linked flash/+112 B static RAM vs 0.43; exact-CID read-only boot admits generation 1/17 observations with lease 12→0, zero write-blocker hits and zero SD write calls; no O(media-size) FAT free-space scan |
| RB-M50 | measured | interactive real passive product Survey + automatic product HIL | 1,059,264 B linked flash; 125,448 B static RAM; app image 1,059,664 B; enrolled cold-boot interactive-ready 592,104/598,613 µs before/after commit; heap total/free/min 276,312/227,876/194,956 B | board-01 `0.45.0-product-survey-measure`, `E-BUILD-047`/`E-HIL-054`; +6,076 B linked flash/+4,752 B static RAM vs 0.44; lease 15 passive scan accepts/forwards 15/15, generation 2→3, read-only reboot/export match and final lease 0; cached FSInfo proves space without full FAT scan |
| RB-M51 | measured | bounded boot retry + endurance-runner smoke | 1,060,116 B linked flash; 125,448 B static RAM; app/factory images 1,060,528/1,126,064 B; six enrolled boot markers 750.446…761.734 ms; heap total/free/min 276,312/227,876/194,956 B with zero drift | board-01 `0.46.0-product-boot-retry-measure`, `E-BUILD-048`/`E-HIL-059`; +852 B linked flash/zero static-RAM delta vs 0.45; three-cycle smoke advances 12→15 with 51/51 forwarded and no drops, but all boots use attempt 1 and the result did not meet the then-current 8 h gate |
| RB-M52 | measured | Product Start raw-identity retry | 1,060,632 B linked flash; 125,448 B static RAM; app/factory images 1,061,040/1,126,576 B | board-01 `0.47.0-product-start-retry-measure`, `E-BUILD-049`/`E-HIL-060/061`; +516 B linked/app and zero static-RAM delta vs 0.46; two normal cycles pass, while the third exposes an unbounded lower boot-recovery call |
| RB-M53 | measured | app-bound boot budget + lock-free recovery watchdog | 1,061,848 B linked flash; 125,456 B static RAM; app/factory images 1,062,256/1,127,792 B; RTC no-init 20 B; heap total/free/min 276,304/227,864/192,432 B; normal ready 812.973…820.884 ms and retry ready 2,660.702 ms | board-01 `0.48.0-product-boot-timeout-measure`, `E-BUILD-050`/`E-HIL-062…064`; +1,216 B linked/app and +8 B static RAM vs 0.47; injected timeout restarts without SD writes, then three cycles advance 27→30 with 45/45 forwarded, zero drops, and zero heap drift; did not meet the then-current 8 h gate |
| RB-M54 | measured | lower-clock Product Start resilience | 1,061,852 B linked flash; 125,456 B static RAM; app/factory images 1,062,256/1,127,792 B; RTC no-init 20 B; heap total/free/min 276,304/227,864/192,432 B; normal ready 855.468…864.535 ms and retry ready 1,658.062 ms | board-01 `0.49.0-product-start-resilience-measure`, `E-BUILD-051`/`E-HIL-065…068`; +4 B linked flash/zero static-RAM or image delta vs 0.48; 100 kHz improves isolated valid raw identities from 13/32 to 24/32 and the three-cycle exact regression advances 35→38 with 46/46 forwarded, zero drops and zero heap drift; did not meet the then-current 8 h gate |
| RB-M55 | measured | aligned Product Start/boot resilience budget | 1,061,852 B linked flash; 125,456 B static RAM; app/factory images 1,062,256/1,127,792 B; RTC no-init 20 B; heap total/free/min 276,304/227,864/192,432 B; normal ready 888.082…897.937 ms and retry ready 1,703.735 ms | board-01 `0.50.0-product-boot-resilience-measure`, `E-BUILD-052`/`E-HIL-069…071`; zero build/resource delta vs 0.49; boot attempts increase 3→8 after a natural three-attempt gate failure and a measured maximum raw failure streak of four; three-cycle regression advances 44→47 with 39/39 forwarded, zero drops and zero heap drift; did not meet the then-current 8 h gate |
| RB-M56 | measured | hardware-backed timeout recovery + shortened endurance | 1,062,900 B linked flash; 125,464 B static RAM; app/factory images 1,063,312/1,128,848 B; RTC no-init 20 B; 4,000 ms software tier plus 5,000 ms panic-enabled Task WDT tier; runtime heap total/free/min 276,040/227,588/192,128 B; injected timeout ready 6,697.964 ms, normal maximum ready 961.019 ms | `0.51.0-hardware-boot-watchdog-measure`, `E-HIL-072…075`/`E-AUTO-019/020`/`E-BUILD-053`; physical Task WDT recovery and 12 consecutive product cycles over 11,330.816 s advance 51→63 with 144/144 forwarded, 24 cold boots, zero drops/retries/heap drift, and final lease 0; shortened checkpoint is not a release gate |
| RB-M57 | measured | semantic visual system + exact product regression | 1,063,092 B linked flash; 125,464 B static RAM; app/factory images 1,063,248/1,128,784 B; RTC no-init 20 B; runtime heap total/free/min 276,040/227,588/192,128 B | board-01 `0.52.0-visual-system-measure`, `E-BUILD-054`/`E-HIL-076`/`E-UX-003`; +192 B linked flash, zero static-RAM growth, and 64 B smaller app/factory images vs 0.51; exact run advances 64→65 with 9/9 forwarded, zero drops, six retained TFT frames, and final lease 0; this accepts UX-03, not the S2 or release gate |
| RB-M58 | measured | on-device Self-Test Quick + shared report workspace | 1,067,800 B linked flash; 128,720 B static RAM; app/factory images 1,068,208/1,133,744 B; RTC no-init 20 B; runtime heap total/free/min 272,784/224,332/188,872 B | board-01 `0.53.0-self-test-quick-measure`, `E-BUILD-055`/`E-HIL-077`/`E-AUTO-021`; +4,708 B linked flash, +3,256 B static RAM, and +4,960 B images vs 0.52. Quick passes 8/8 in 60 µs with zero side effects/final lease; Full remains blocked on incomplete coverage. One shared static 3 KiB JSON workspace replaces the rejected loop-stack buffer |
| RB-M59 | measured | shared UI component geometry + renderer primitives | 1,068,048 B linked flash; 128,720 B static RAM; app/factory images 1,068,192/1,133,728 B; RTC no-init 20 B; runtime heap total/free/min 272,784/224,332/188,872 B | board-01 `0.54.0-ui-components-measure`, `E-BUILD-056`/`E-HIL-078`/`E-UX-004`; +248 B linked flash, zero static-RAM growth, and 16 B smaller images vs 0.53. Four retained TFT frames prove shared Home/Self-Test components; Quick remains 8/8 and final lease 0 |
| RB-M60 | measured | complete EN/RU catalog + generated PT Sans Narrow GFX fonts + persistent Language controller | 1,104,448 B linked flash; 128,744 B static RAM; app/factory images 1,104,592/1,170,128 B; RTC no-init 20 B; runtime heap total/free/min 272,760/224,280/188,792 B | board-01 `0.55.0-ui-language-measure`, `E-BUILD-057`/`E-HIL-079`/`E-UX-005`; +36,400 B linked flash, +24 B static RAM, and +36,400 B images vs 0.54. The 111-ID/222-string catalog and generated 16/12 px Cyrillic faces add no runtime font heap; exact TFT HIL proves persistence, fit, Quick 8/8, zero input drops, and final lease 0 |
| RB-M61 | measured | non-color focus outline/chevron + five-key accessibility contract | 1,105,748 B linked flash; 128,744 B static RAM; app/factory images 1,105,904/1,171,440 B; RTC no-init 20 B; runtime heap total/free/min 272,760/224,280/188,792 B | board-01 `0.56.0-ui-accessibility-measure`, `E-BUILD-058`/`E-HIL-080`/`E-UX-006`; +1,300 B linked flash, zero static-RAM growth, and +1,312 B images vs 0.55. Exact TFT actions prove geometric focus across Home/Library/Self-Test, Quick 8/8, zero current input errors/drops, buzzer LOW, and final lease 0; retained physical evidence proves 50/50/50 key events |
| RB-M62 | measured | Full/Guided common-state renderer + plan-2 evidence | 1,107,448 B linked flash; 128,744 B static RAM; app/factory images 1,107,600/1,173,136 B; RTC no-init 20 B; runtime heap total/free/min 272,760/224,280/188,792 B | board-01 `0.57.0-ui-state-evidence-measure`, `E-BUILD-059`/`E-HIL-081`/`E-UX-007`; +1,700 B linked flash, zero static-RAM growth, and +1,696 B images vs 0.56. Nine exact TFT frames cover modes/preflight/five common states/result/cleanup; plan 2 is 9 pass/0 fail/1 honest blocker, with zero side effects, input drops, or final leases |
| RB-M63 | measured | exact reproducible DEMO-S2 | 1,107,612 B linked flash; 128,744 B static RAM; app/factory images 1,107,760/1,173,296 B; RTC no-init 20 B; runtime heap total/free/min 272,760/224,280/188,792 B | board-01 `0.58.0-stage-demo-s2-measure`, `E-BUILD-060`/`E-HIL-082`/`E-GATE-002`; +164 B linked flash, zero static-RAM growth, and +160 B images vs 0.57. Exact 29-step demo matches nine TFT frames, passes Quick 8/8, and closes S2 with zero final leases; release gate remains false |
| RB-M64 | measured | persistent asynchronous Product Survey worker | 1,111,148 B linked flash; 128,800 B static RAM; app/factory images 1,111,296/1,176,832 B; RTC no-init 20 B; runtime heap total/free/min 272,704/208,928/188,736 B | board-01 `0.59.0-product-survey-worker-measure`, `E-BUILD-061`/`E-AUTO-024`/`E-HIL-084`; +3,536 B linked flash, +56 B static RAM, and +3,536 B images vs 0.58. Core-0 task and fixed queues 8/64 sustain two continuous scan cycles, high-water 10/64, 27/27 forwarded, zero drops/heap drift, 13/10 us Start/Stop callbacks, and final lease 0; S3/release gates remain false |
| RB-M65 | measured | UI-acknowledged Product Survey terminal ownership | 1,111,128 B linked flash; 128,800 B static RAM; app/factory images 1,111,280/1,176,816 B; RTC no-init 20 B; runtime heap total/free/min 272,704/208,928/188,736 B | board-01 `0.60.0-product-survey-terminal-ack-measure`, `E-BUILD-062`/`E-AUTO-025`/`E-HIL-085`; 20 B less linked flash, zero static-RAM delta, and 16 B smaller images vs 0.59. UI alone exposes terminal `Idle` after cleanup/commit; exact regression sustains two scans, high-water 9/64, 25/25 forwarded, zero drops/heap drift, 12/8 us Start/Stop callbacks, and final lease 0; S3/release gates remain false |
| RB-M66 | measured | observable physical active-scan cancel + bounded PCF8574 boot probe | 1,111,564 B linked flash; 128,816 B static RAM; app/factory images 1,111,712/1,177,248 B; RTC no-init 20 B; runtime heap total/free/min 272,688/208,912/188,720 B | board-01 `0.62.0-input-probe-resilience-measure`, `E-BUILD-063`/`E-AUTO-026`/`E-HIL-086`; +132 B linked flash, +16 B static RAM, and +128 B images vs failed 0.61. Exact HIL cancels during an active scan in 86.762 ms with a 9 us callback, unchanged generation 68/25, zero SD writes/heap drift, and final lease 0. The retained 0.61 one-shot input-probe failure led to bounded 1…8-attempt/35 ms-extra boot accounting; both 0.62 boots detect input on attempt 1; deliberate first-read injection remains additional evidence |
| RB-M67 | measured | Roboto Condensed Medium 16/12 typography replacement + 18-state TFT regression | 1,111,932 B linked flash; 128,816 B static RAM; app/factory images 1,112,336/1,177,872 B; RTC no-init 20 B; runtime heap total/free/min 272,688/208,912/188,720 B | board-01 `0.63.0-roboto-condensed-ui-measure`, `E-BUILD-064`/`E-AUTO-027`/`E-HIL-087`/`E-UX-008`; +368 B linked flash, zero static-RAM growth, and +624 B images vs 0.62. Vendored OFL source weight 500 produces 2,153/1,275 B body/meta bitmaps, all 127 IDs/254 variants fit after eight safe shortenings, 18 exact TFT frames cover EN/RU and Full/Guided states, Quick is 8/8, Full is 9/10 with one honest blocker, side effects/input drops/heap drift are zero, and final lease is 0 |
| RB-M68 | measured | 40 px three-cell spatial navigation + exact TFT/action regression | 1,111,100 B linked flash; 128,816 B static RAM; app/factory images 1,111,504/1,177,040 B; RTC no-init 20 B; runtime heap total/free/min 272,688/208,912/188,720 B | board-01 `0.64.0-spatial-navigation-measure`, `E-BUILD-065`/`E-AUTO-028`/`E-HIL-088`/`E-UX-009`; −832 B linked/app/factory and zero static-RAM growth vs 0.63 after replacing 19 prose footers with 15 compact actions. Nine exact TFT frames and 15 transitions prove Left Back, Right/OK Enter, Up/Down Select, nested Library parity, zero input errors/drops, buzzer LOW, invariant heap, and final lease 0 |
| RB-M69 | measured | 26 px compact footer + changed-row-only incremental rendering | 1,112,256 B linked flash; 128,856 B static RAM; app/factory images 1,112,656/1,178,192 B; RTC no-init 20 B; runtime heap total/free/min 272,648/208,872/188,680 B | board-01 `0.65.0-compact-incremental-ui-measure`, `E-BUILD-066`/`E-AUTO-029`/`E-HIL-089`/`E-UX-010`; +1,156 B linked flash, +40 B static RAM and +1,152 B images vs 0.64. Eight exact incremental transitions repaint only old/new rows in 19.901–28.981 ms under a 40 ms ceiling, compared with the observed 63.615 ms whole-page redraw; nine frames/21 transitions retain navigation, zero input errors/drops, invariant heap, buzzer LOW and final lease 0 |
| RB-M70 | measured | 0.x-style ordered input dispatch + footer-free incremental repaint | 1,112,172 B linked flash; 128,856 B static RAM; app/factory images 1,112,576/1,178,112 B; RTC no-init 20 B; runtime heap total/free/min 272,648/208,872/188,680 B | board-01 `0.66.0-ordered-key-repaint-measure`, `E-BUILD-067`/`E-AUTO-030`/`E-HIL-090`/`E-UX-011`; −84 B linked flash, zero static-RAM delta, and −80 B images vs 0.65. One queued physical press is rendered before the next is dequeued, so rapid selections cannot coalesce; selection repaint skips the footer/input strip. Eight exact transitions take 13.927–23.043 ms, with nine frames/21 transitions, zero input errors/drops, invariant heap, buzzer LOW and final lease 0 |
| RB-M71 | measured | non-blocking physical-key hot path + on-demand end-to-end telemetry | 1,112,568 B linked flash; 128,896 B static RAM; app/factory images 1,112,976/1,178,512 B; RTC no-init 20 B; runtime heap total/free/min 272,608/208,320/188,140 B | board-01 `0.67.0-nonblocking-keypath-measure`, `E-BUILD-068`/`E-AUTO-031`/`E-HIL-091`/`E-UX-012`; +396 B linked flash, +40 B static RAM, +400 B images and a 512 B larger 64-slot runtime queue vs 0.66 because each event now carries a microsecond timestamp. Removing post-render USB/UART writes reduces the user-observed 10-press queue high-water 5 to 1 across 75 confirmed presses; max queue latency 1.256 ms, last focus end-to-end 16.703 ms, zero errors/drops/serial writes; eight TFT transitions remain 13.972–23.058 ms |
| RB-M72 | measured | localized missing-source terminal UI + one-shot source-boundary HIL telemetry | 1,114,184 B linked flash; 128,920 B static RAM; app/factory images 1,114,592/1,180,128 B; RTC no-init 20 B; runtime heap total/free/min 272,584/208,168/188,116 B | board-01 `0.68.0-missing-source-tft-measure`, `E-BUILD-069`/`E-AUTO-032`/`E-HIL-092`/`E-SURVEY-007`; +1,616 B linked flash, +24 B static RAM and +1,616 B images vs 0.67. One-shot failure is consumed before source/store start; the RU 240×320 unavailable state is visible after lease 15→0, writes/observations stay 0, hidden retry is blocked, cold reboot preserves generation 68/25, heap is invariant and final lease is 0 |
| RB-M73 | measured | isolated inactive-OTA1 LittleFS normal/remount parity | 1,153,228 B linked flash; 130,216 B static RAM; app/factory images 1,153,632/1,219,168 B; RTC no-init 20 B; parity heap free before/after/min 206,424/206,088/186,820 B | board-01 `0.69.0-littlefs-parity-measure`, `E-BUILD-070`/`E-AUTO-033`/`E-HIL-093`/`E-STORAGE-024`; +39,044 B linked flash, +1,296 B static RAM and +39,040 B images vs 0.68. Common SessionStore completes 32/32 generations with 96+96 barriers and RO-remount recovery 32/64; 18,586 B/s exceeds the 2,184 B/s target by 8.51×. Inactive OTA1 and partition table restore exact hashes, product 68/25 is unchanged, and final lease is 0 |
| RB-M74 | measured | isolated inactive-OTA1 LittleFS six-boundary software-reset matrix | 1,165,916 B linked flash; 134,888 B static RAM; app/factory images 1,166,320/1,231,856 B; RTC no-init 60 B; product heap total/free/min 266,616/202,200/182,148 B | board-01 `0.70.0-littlefs-reset-matrix`, `E-BUILD-071`/`E-AUTO-034`/`E-HIL-094`/`E-STORAGE-025`; +12,688 B linked flash, +4,672 B static RAM, +12,688 B images and +40 B RTC no-init vs 0.69. Six software-reset boundaries recover generations 1/1/1/1/1/2 read-only with zero writes/syncs, exact continuity and cleanup. One OTA1 restore write plus independent read-only verification preserves exact target/table hashes and unchanged product 68/25 |
| RB-M75 | measured | first S4 user slice: selectable Survey source plan | 1,169,012 B linked flash; 134,928 B static RAM; app/factory images 1,169,424/1,234,960 B; RTC no-init 60 B; product heap total/free/min 266,576/202,160/182,108 B | board-01 `0.71.0-survey-source-plan`, `E-BUILD-072`/`E-AUTO-036`/`E-HIL-096`/`E-SURVEY-009`; +3,096 B linked flash, +40 B static RAM and +3,104 B images vs 0.70. Exact physical HIL covers selectable Wi-Fi, visibly unavailable BLE, empty-plan Start rejection and Wi-Fi restoration through 11 transitions/five TFT frames; max incremental render 31,818 us, zero input errors/drops, invariant heap, buzzer inactive and final lease 0 |
| RB-M76 | measured | S4 shared source-timeline runtime and visible Wi-Fi duty | 1,174,456 B linked flash; 136,880 B static RAM; app/factory images 1,174,864/1,240,400 B; RTC no-init 60 B; product heap total/free/min 264,624/199,952/180,156 B | board-01 `0.72.0-source-timeline-runtime`, `E-BUILD-073`/`E-AUTO-037`/`E-HIL-097`/`E-SURVEY-010`; +5,444 B linked flash, +1,952 B static RAM and +5,440 B images vs 0.71. Exact HIL accounts two real scans as 34/34 observations and 4→5 windows with zero drops/overflow, displays 74% Wi-Fi duty, commits generation 71→72, cold-recovers exact CID, keeps heap invariant and ends with lease 0. Timeline persistence/export and durable FIFO drain remain open |
| RB-M77 | measured | S4 durable source-timeline persistence, cold reopen and export | 1,184,052 B linked flash; 145,184 B static RAM; app/factory images 1,184,208/1,249,744 B; RTC no-init 60 B; product heap total/free/min 256,320/191,648/171,852 B | board-01 `0.73.0-source-timeline-persistence`, `E-BUILD-074`/`E-AUTO-038`/`E-HIL-098`/`E-SURVEY-011`; +9,596 B linked flash, +8,304 B static RAM and +9,344 B images vs 0.72 for schema-v2 timeline records, bounded retained windows, summaries and export workspace. Exact HIL drains FIFO to 0/high-water 1, accounts 21/21 observations, commits generation 73→74, cold-reopens and exports five ordered windows with exact duration equality, zero drops/overflow, invariant heap and final lease 0 |
| RB-M78 | measured | S4 bounded passive BLE and durable dual-source Survey | 1,419,892 B linked flash; 147,360 B static RAM; app/factory images 1,420,304/1,485,840 B; RTC no-init 60 B; product heap total/free/min 234,348/169,728/150,208 B | board-01 `0.74.0-passive-ble`, `E-BUILD-075`/`E-AUTO-039`/`E-HIL-099`/`E-SURVEY-012`; +235,840 B linked flash, +2,176 B static RAM and +236,096 B images vs 0.73, primarily for the Arduino BLE stack. Exact HIL streams and immediately erases advertisements, accounts Wi-Fi 6 + BLE 34 = 40 observations, drains FIFO to 0/high-water 2, commits generation 76→77 with six retained/exported windows, zero drops/overflow, invariant cold-boot heap and final lease 0 |
| RB-M79 | measured | S4 compatible runtime source degradation | 1,421,832 B linked flash; 147,360 B static RAM; app/factory images 1,422,240/1,487,776 B; RTC no-init 60 B; product heap total/free/min 234,348/169,728/150,208 B | board-01 `0.75.0-runtime-degradation`, `E-BUILD-076`/`E-AUTO-040`/`E-HIL-100`/`E-SURVEY-013`; +1,940 B linked flash, zero static-RAM growth and +1,936 B images vs 0.74. Exact HIL safely injects BLE unavailability, continues two real Wi-Fi cycles for 28 observations, drains FIFO to 0/high-water 2, commits generation 77→78 with eight retained/exported windows including 3,625,744 us `driver_unavailable`, zero drops/overflow, invariant cold-boot heap and final lease 0 |
| RB-M80 | measured | S4 common Observation browser, bounded RSSI history and RF-off snapshot | 1,426,252 B linked flash; 147,368 B static RAM; app/factory images 1,426,656/1,492,192 B; RTC no-init 60 B; product heap total/free/min 234,340/169,720/150,200 B | board-01 `0.76.0-observation-browser`, `E-BUILD-077`/`E-AUTO-041`/`E-HIL-101`/`E-SURVEY-014`; +4,420 B linked flash, +8 B static RAM and +4,416 B images vs 0.75. Exact HIL completes one Wi-Fi+BLE cycle with 8+37 observations, freezes RF and finalizes six windows before user browsing, proves All/Wi-Fi/BLE counts 45/8/37 plus both RSSI Detail views, commits generation 80→81, cold-reopens the exact snapshot, and ends with zero drops/overflow and lease 0 |
| RB-M81 | measured | S4 immutable Capture metadata, schema v3 and streaming observation CSV | 1,432,812 B linked flash; 147,688 B static RAM; app/factory images 1,433,216/1,498,752 B; RTC no-init 60 B; product heap total/free/min 234,020/169,400/149,880 B | board-01 `0.77.0-capture-export`, `E-BUILD-078`/`E-AUTO-042`/`E-HIL-102`/`E-SURVEY-015`; +6,560 B linked flash, +320 B static RAM and +6,560 B images vs 0.76. Exact HIL persists generation 81→82 with 16 Wi-Fi + 31 BLE observations and immutable build/receive provenance, cold-reopens it, streams 47 canonical CSV rows/3,275 B with no second Session-sized buffer, reports PCAP honestly unavailable without raw payload, retains ten TFT frames, preserves heap and ends with zero drops/overflow and lease 0 |
| RB-M82 | measured | S4 bounded volatile Wi-Fi frame Capture and streaming radiotap PCAP | 1,446,000 B linked flash; 152,376 B static RAM; app/factory images 1,446,400/1,511,936 B; RTC no-init 60 B; product heap total/free/min 229,332/164,712/145,192 B | board-01 `0.78.0-wifi-frame-capture`, `E-BUILD-079`/`E-AUTO-043`/`E-HIL-103`/`E-CAPTURE-001`; +13,188 B linked flash, +4,688 B static RAM and +13,184 B images vs 0.77. Exact HIL bounds payload to 16×256 B/4,096 B, counts 18 capacity drops without overwrite, streams 16 valid radiotap/802.11 records in a 4,616 B PCAP, performs zero application connect/raw-TX/storage calls, retains no raw payload in evidence, scrubs RAM on Back and ends at lease 0 |
| RB-M83 | measured | S4 privacy-confirmed persistent Wi-Fi Capture, schema v4 and cold Library PCAP | 1,454,428 B linked flash; 152,424 B static RAM; app/factory images 1,454,832/1,520,368 B; RTC no-init 60 B; product heap total/free/min 229,284/164,540/145,144 B | board-01 `0.79.0-persistent-frame-capture`, `E-BUILD-080`/`E-AUTO-044`/`E-HIL-104`/`E-CAPTURE-002`; +8,428 B linked flash, +48 B static RAM and +8,432 B images vs 0.78. The 48 B covers persistent-view/workspace metadata, not a duplicate payload store. Exact HIL atomically advances generation 82→83 after explicit privacy confirmation, cold-reopens 16 frames/2,253 B, streams a byte-exact 2,773 B Library PCAP, preserves heap across reboot, scrubs live RAM and ends at lease 0 |
| RB-M84 | measured | plan-v3 Self-Test registration for completed S3/S4 workflows and no-extension dispositions | 1,456,012 B linked flash; 152,520 B static RAM; app/factory images 1,456,416/1,521,952 B; RTC no-init 60 B; product heap total/free/min 229,188/164,444/145,048 B | board-01 `0.80.0-self-test-coverage`, `E-BUILD-081`/`E-AUTO-045`/`E-HIL-105`/`E-SELFTEST-002`; +1,584 B linked flash, +96 B static RAM and +1,584 B images vs 0.79. Exact HIL proves Quick 8/8 and Full 15 pass/0 fail/2 blocked/3 N/A with ten TFT frames, unchanged storage generation, zero side effects/input drops and final lease 0 |
| RB-M85 | measured | plan-v4 guarded read-only identity probe for declared RF-shield receivers | 1,459,232 B linked flash; 152,552 B static RAM; app/factory images 1,459,632/1,525,168 B; RTC no-init 60 B; product heap total/free/min 229,156/164,412/145,016 B | board-01 `0.81.0-shield-receiver-probe`, `E-BUILD-082`/`E-AUTO-046`/`E-HIL-106`/`E-SELFTEST-003`/`E-RADIO-001`; +3,220 B linked flash, +32 B static RAM and +3,216 B images vs 0.80. Exact HIL detects two nRF24 and one CC1101 through 20 SPI bytes with zero CE-high/strobe/TX events, proves Full 16 pass/0 fail/1 blocked/3 N/A, unchanged storage and final lease 0 |
| RB-M86 | measured | volatile user-facing dual-nRF24 spectrum activity map | 1,466,356 B linked flash; 152,752 B static RAM; app/factory images 1,466,768/1,532,304 B; RTC no-init 60 B; product heap total/free/min 228,956/164,212/144,816 B | board-01 `0.82.0-nrf24-spectrum`, `E-BUILD-083`/`E-AUTO-047`/`E-HIL-107`/`E-RADIO-002`; +7,124 B linked flash, +200 B static RAM and +7,136 B images vs 0.81. Exact HIL completes 21×83-channel sweeps through two receivers, verifies pause/resume, 99 activity hits, zero TX/CC/storage side effects, unchanged heap/storage and final lease 0 |
| RB-M87 | measured | volatile user-facing four-band CC1101 RSSI spectrum map | 1,473,780 B linked flash; 152,928 B static RAM; app/factory images 1,474,192/1,539,728 B; RTC no-init 60 B; product heap total/free/min 228,780/164,036/144,640 B | board-01 `0.83.0-cc1101-spectrum`, `E-BUILD-084`/`E-AUTO-048`/`E-HIL-108`/`E-RADIO-003`; +7,424 B linked flash, +176 B static RAM and +7,424 B images vs 0.82. Exact HIL completes all four 64-bin band plans, verifies a stable 400 ms pause and resume, records 354 receive samples with zero TX/PATABLE/FIFO/storage side effects, unchanged heap/storage and final lease 0 |
| RB-M88 | measured | plan-v5 active receive-only RF checks in Full/Guided | 1,478,132 B linked flash; 153,064 B static RAM; app/factory images 1,478,544/1,544,080 B; RTC no-init 60 B; product heap total/free/min 228,644/163,900/144,504 B | board-01 `0.84.0-full-guided-rf`, `E-BUILD-085`/`E-AUTO-049`/`E-HIL-109`/`E-SELFTEST-004`/`E-RADIO-004`; +4,352 B linked flash, +136 B static RAM and +4,352 B images vs 0.83. Exact HIL keeps Quick at read-only 8/8 and Full at 18 pass/0 fail/1 blocker/3 N/A after one complete dual-nRF24 sweep and one 64-bin CC1101 433 MHz sweep, with zero TX/storage side effects, unchanged generation, 11 reviewed TFT states and final lease 0 |
| RB-M89 | measured | plan-v6 read-only persisted Session/Library/export checks in Full/Guided | 1,482,568 B linked flash; 153,712 B static RAM; app/factory images 1,482,976/1,548,512 B; RTC no-init 60 B; product heap total/free/min 227,996/163,252/130,252 B | board-01 `0.85.0-full-guided-artifacts`, `E-BUILD-086`/`E-AUTO-050`/`E-HIL-110`/`E-SELFTEST-005`/`E-STORAGE-026`/`E-CAPTURE-003`; +4,436 B linked flash, +648 B static RAM and +4,432 B images vs 0.84. Exact HIL keeps Quick at 8/8 and advances Full to 21 pass/0 fail/1 blocker/3 N/A, recovers unchanged generation 83 read-only, stages Library JSON/CSV and streams 16 frames/2,773 B of radiotap PCAP, with zero storage writes/TX events, 12 reviewed TFT states and final lease 0. The 13,604 B lower observed heap minimum is retained and must be covered by endurance, not explained away |
| RB-M90 | measured | plan-v7 exact-CID disposable Session commit/remount/export/cleanup in Full/Guided | 1,491,132 B linked flash; 154,472 B static RAM; app/factory images 1,491,536/1,557,072 B; RTC no-init 60 B; product heap total/free/min 227,236/162,492/129,276 B | board-01 `0.86.0-full-guided-disposable`, `E-BUILD-087`/`E-AUTO-051`/`E-HIL-111`/`E-SELFTEST-006`/`E-STORAGE-027`; +8,564 B linked flash, +760 B static RAM and +8,560 B images vs 0.85. Exact HIL keeps Quick 8/8 and advances Full to 25 pass/0 fail/1 blocker/3 N/A, commits only disposable generation 1 through three writes/504 B and six durability barriers, read-only remounts/exports it, removes three files/scratch, preserves product 83/0, zero TX/product writes and final lease 0. The 129,276 B minimum is 1,796 B below the 128 KiB RB-04 floor and is retained as a required endurance/heap-budget issue, not waived by this functional pass |
| RB-M91 | measured | final-facts heap enforcement and shared serial diagnostics/storage workspace | 1,491,172 B linked flash; 149,864 B static RAM; app/factory images 1,491,584/1,557,120 B; RTC no-init 60 B; product heap total/boot-free/final-free/min 231,844/167,100/166,884/133,884 B | board-01 `0.87.0-full-guided-heap-budget`, `E-BUILD-088`/`E-AUTO-052`/`E-HIL-112`/`E-SELFTEST-007`; +40 B linked flash, −4,608 B static RAM and +48 B images vs 0.86. The two serial-only 4,608/5,120 B workspaces now share one 5,120 B buffer; final Full/Guided facts rebuild Quick so a native below-floor regression fails. Exact physical plan v7 remains 25/0/1/3 and now passes the 131,072 B floor with minimum 133,884 B/margin 2,812 B, exact disposable cleanup, product 83/0 and final lease 0. Endurance must still prove no monotonic degradation |
| RB-M92 | measured | calibrated XPT2046 touch input, persistent calibration, shared hit targets and plan-v8 Quick check | 1,497,056 B linked flash; 149,936 B static RAM; app/factory images 1,497,456/1,562,992 B; RTC no-init 60 B; short touch HIL heap total/free/min 231,772/167,028/147,632 B | board-01 `0.88.0-touch-input`, `E-BUILD-089`/`E-AUTO-053`/`E-HIL-113`/`E-UX-013`/`E-SELFTEST-008`; +5,884 B linked flash, +72 B static RAM and +5,872 B images vs 0.87. One real calibrated point opens the intended row; Quick passes 9/9, four TFT states and explicit chrome misses are retained, heap is identical before/after, drops are zero and final lease is 0. This short focused run does not replace endurance |
| RB-M93 | measured | cross-radio product release endurance with non-overlapping SD/radio lifecycles | 1,498,576 B linked flash; 149,936 B static RAM; app/factory images 1,498,832/1,564,512 B; exact release heap total/free/min 231,772/166,812/147,460 B | board-01 `0.89.0-touch-storage-dma`, `E-BUILD-090`/`E-AUTO-054`/`E-HIL-114`/`E-SURVEY-016`/`E-GATE-004`; +1,520 B linked flash and zero static-RAM growth vs 0.88. Eight complete Wi-Fi+BLE cycles over 2,799.845 s advance generation 86→94, forward 111+256=367 observations through 16 cold boots with zero drops/timeouts/heap drift and final lease 0; one bounded boot retry succeeds. This closes RB-04/release endurance, not controlled physical power-cut recovery |
| RB-M94 | measured | product-first Home and nested Device service menu | 1,500,384 B linked flash; 149,936 B static RAM; app/factory images 1,500,784/1,566,320 B; exact menu HIL heap total/free/min 231,772/166,812/147,460 B | board-01 `0.90.0-product-menu`, `E-BUILD-091`/`E-AUTO-055`/`E-HIL-115`/`E-UX-014`; +1,808 B linked flash, zero static-RAM growth and +1,952/+1,808 B app/factory images vs 0.89. Eight TFT states prove the six-domain Home, four-item Device submenu, touch/key navigation and final lease 0; Targets/Lab remain disabled and controlled physical power cut remains open |
| RB-M95 | measured | compact truthful SD/RF header and four-row product viewport | 1,500,508 B linked flash; 149,936 B static RAM; app/factory images 1,500,912/1,566,448 B; exact menu/RF HIL heap total/free/min 231,772/166,812/147,460 B | board-01 `0.91.0-clean-status`, `E-BUILD-092`/`E-AUTO-056`/`E-HIL-116`/`E-UX-015`; +124 B linked flash, zero static-RAM growth and +128/+128 B images vs 0.90. Four 216×46 px rows fit above the y=282 footer divider; exact framebuffer crops prove idle `RF --` versus real receive `RF RX`, while SD remains `SD OK`, generation 95/0 and final lease 0. No battery or instrumented RF-silence claim is added |
| RB-M96 | measured | full-width Spectrum/Waterfall viewport and bounded RF history | 1,504,500 B linked flash; 159,832 B static RAM; app/factory images 1,504,912/1,570,448 B; RTC no-init 60 B; exact dual-radio HIL heap total/free/min 221,876/156,916/137,564 B | board-01 `0.92.0-spectrum-views`, `E-BUILD-093`/`E-AUTO-057`/`E-HIL-117`/`E-UX-016`/`E-RADIO-005`; +3,992 B linked flash, +9,896 B static RAM and +4,000/+4,000 B images vs 0.91. The fixed 112×83-byte history plus small metadata consumes the static delta without runtime allocation; 32 nRF24 and 16 CC1101 rows, four CC bands, 22 TFT states, invariant heap/storage and final lease 0 are retained |
| RB-M97 | measured | implemented-only seven-job Home plus host-side connected-candidate automation | 1,505,972 B linked flash; 159,856 B static RAM; app/factory images 1,506,384/1,571,920 B; RTC no-init 60 B; exact product-home HIL heap total/free/min 221,852/156,892/137,540 B | board-01 `0.93.0-product-menu`, `E-BUILD-094`/`E-AUTO-058`/`E-HIL-118`/`E-UX-017`/`E-RADIO-006`; +1,472 B linked flash, +24 B static RAM and +1,472/+1,472 B images vs 0.92. The firmware delta is the seven-entry catalog, Wi-Fi/BLE source scopes and direct receiver routes; build/flash/HIL/screenshots/verification orchestration stays host-side and consumes no device RAM. One exact run retains 13 TFT states, 16/8 nRF24/CC rows, unchanged heap/storage and final lease 0 |
| RB-M98 | measured | localized root-only Home identity and visible build-derived SemVer | 1,506,228 B linked flash; 159,856 B static RAM; app/factory images 1,506,640/1,572,176 B; RTC no-init 60 B; exact bilingual Home HIL heap total/free/min 221,852/156,892/137,540 B | board-01 `0.94.0-home-identity`, `E-BUILD-095`/`E-AUTO-059`/`E-HIL-119`/`E-UX-018`; +256 B linked flash, zero static-RAM growth and +256/+256 B images vs 0.93. A bounded 24-byte stack buffer derives `v0.94.0` from the full build ID; it creates no retained heap. Exact HIL captures `LESHY` and `Леший`, restores Russian, retains 14 TFT states, unchanged heap/storage and final lease 0 |
| RB-M99 | measured | inline physical-key hint presentation derived from 0.x geometry | 1,506,428 B linked flash; 159,856 B static RAM; app/factory images 1,506,832/1,572,368 B; RTC no-init 60 B; exact physical HIL heap total/free/min 221,852/156,892/137,540 B | board-01 `0.95.0-inline-key-hints`, `E-BUILD-096`/`E-AUTO-060`/`E-HIL-120`/`E-UX-019`; +200 B linked flash, zero static-RAM growth and +192/+192 B images vs 0.94. The footer uses no retained buffer or heap allocation. Exact HIL retains 14 EN/RU Home/menu/RF TFT states, unchanged storage/heap and final lease 0 |
| RB-M100 | measured | compact contextual header/four-row navigation and receiver-independent three-second waterfall cadence | 1,507,264 B linked flash; 159,888 B static RAM; app/factory images 1,507,408/1,572,944 B; RTC no-init 60 B; exact stabilized HIL heap total/free/min 221,820/156,712/137,360 B | board-01 `0.96.0-compact-ui-waterfall`, `E-BUILD-097`/`E-AUTO-061`/`E-HIL-121`/`E-UX-020`/`E-RADIO-007`; +836 B linked flash, +32 B static RAM and +576/+576 B images vs 0.95. The static timing state and allocation-free 26,785 us cadence reuse the existing 112-row ring; no second history is allocated. One exact flash retains 14 EN/RU Home/menu/RF states and measures full-area host fill in 2.905…2.927 s across nRF24 plus CC315/433/868/915, with invariant stabilized heap, unchanged storage, zero TX/storage/input drops and final lease 0 |
| RB-M103 | measured | receiver-paced exact-pixel RF raster, Wi-Fi Signal/Traffic modes, all-available nRF reception and non-blocking idle touch | 1,510,960 B linked flash; 205,296 B static RAM; app/factory images 1,511,360/1,576,896 B; exact stabilized HIL heap total/free/min 176,412/111,372/92,020 B | board-01 `0.99.0-wifi-spectrum-modes`, `E-BUILD-100`/`E-AUTO-064`/`E-HIL-124`/`E-UX-023`/`E-RADIO-010`; +3,696 B linked flash, +45,408 B static RAM and +3,952/+3,952 B images vs 0.96. The fixed history is now the physical 240×224 eight-bit raster (53,760 B); it adds no runtime allocation. One complete sweep emits one row, so full-history time is receiver-limited rather than display-timer-limited: host 2.344/2.373 s for nRF Signal/Traffic and 32.793/22.857/31.438/31.595 s for CC315/433/868/915. All paths skip zero measurements, use zero recovery in the exact run, preserve generation 95/0 and finish with lease 0. The 92,020 B short-run minimum is below the historical 128 KiB RB-04 Survey floor; this focused display/RF checkpoint therefore does not supersede accepted 0.89 endurance and requires a future mixed-workload budget review if the larger raster is present there |
| RB-M104 | measured | source-bin waterfall history with render-time display expansion | 1,510,900 B linked flash; 170,128 B static RAM; app/factory images 1,511,312/1,576,848 B; exact stabilized HIL heap total/free/min 211,580/146,472/127,120 B | board-01 `0.100.0-spectrum-source-history`, `E-BUILD-101`/`E-AUTO-065`/`E-HIL-125`/`E-UX-024`/`E-RADIO-011`; −60 B linked flash, −35,168 B static RAM and −48/−48 B images vs 0.99. The 224-row ring stores at most 83 one-byte receiver bins per row (18,592 B); the renderer maps those source bins to the 240-pixel display scanline without interpolation. Exact HIL preserves one complete sweep per physical row, six zero-skip paths, all three nRF slots and zero CC retry/recovery; host fill is 2.083/2.346 s for nRF Signal/Traffic and 32.977/22.488/31.699/31.874 s for CC315/433/868/915, with a maximum measured 611 us row render. The short focused minimum recovers by 35,100 B to 127,120 B, 3,952 B below the historical 128 KiB Survey floor; accepted 0.89 endurance remains authoritative for the mixed workload and future mixed-workload changes still require budget review |
| RB-M105 | measured | isolated six-boundary physical power-cut protocol and exact-device runner | 1,512,700 B linked flash; 170,128 B static RAM; app/factory images 1,512,848/1,578,384 B; exact product HIL heap total/free/min 211,580/146,472/127,120 B | board-01 `0.101.0-power-cut-harness`, `E-BUILD-102`/`E-AUTO-066`/`E-HIL-126`/`E-STORAGE-028`/`E-GATE-005`; +1,800 B linked flash, zero static-RAM growth and +1,536/+1,536 B images vs 0.100. Six real 5.216…6.589 s cuts recover generations 1/1/1/1/1/2 read-only with zero recovery writes/syncs, unchanged product 95/0 and final lease 0; exact source/candidate/CID/USB identity are bound. This closes RB-06 power-cut evidence for the common SessionStore on one board/card pair, not broad media compatibility |
| RB-M106 | measured | main-loop safety supervisor, retained Safe Mode and destructive exact-device watchdog runner | 1,534,668 B linked flash; 171,496 B static RAM; app/factory images 1,535,072/1,600,608 B; normal HIL heap total/free/min 209,956/144,688/125,496 B; Safe Mode heap 209,956/161,296/160,256 B; RTC no-init 108 B | board-01 `0.103.0-safety-supervisor`, `E-BUILD-104`/`E-AUTO-068`/`E-HIL-128`/`E-SAFETY-001`; +6,832 B linked flash, +96 B static RAM and +6,980/+7,236 B images vs 0.102. The real Task-WDT resets in 5,810.775 ms, retained Safe Mode survives a software restart, exact catalog 95/0 is unchanged and final lease is 0. The dedicated 16,384 B IRAM region is 100% occupied with zero margin; any further IRAM growth must first recover or rebudget space |
| RB-M107 | measured | passive infrared RAW/NEC Capture, SessionStore v6/CSV and declarative HIL scenario engine | 1,549,056 B linked flash; 172,760 B static RAM; app/factory images 1,549,456/1,614,992 B; exact HIL heap total/free/min 208,692/143,256/124,160 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.104.0-infrared-capture`, `E-BUILD-105`/`E-AUTO-069`/`E-HIL-129`/`E-RADIO-013`/`E-STORAGE-030`; +14,388 B linked flash, +1,264 B static RAM and +14,384/+14,384 B images vs 0.103. The exact no-signal path performs 345,272 GPIO21 samples in 10,000,018 us with zero transitions, TX or writes, keeps GPIO14 and all nRF CE lines LOW, preserves catalog 95/0 and heap, captures seven TFT states, and finishes Home with lease 0. Successful physical-signal decode/persistence remains open for the second-board fixture |
| RB-M108 | measured | outcome-first product copy, result presentation and retained multi-flow visual gate | 1,551,752 B linked flash; 172,760 B static RAM; app/factory images 1,552,008/1,617,696 B; exact HIL heap total/free/min 208,692/143,256/124,160 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.106.0-product-content`, `E-BUILD-106`/`E-AUTO-070`/`E-HIL-130`/`E-UX-025`; +2,696 B linked flash, zero static-RAM growth and +2,552/+2,704 B images vs 0.104. One fresh flash plus three exact-hash reuse runs retain 37 TFT states across product routes; the supplementary visual Wi-Fi Capture run exports no PCAP and writes zero SD bytes. Exact CID/catalog/heap and final lease 0 remain unchanged; IRAM has zero growth margin |
| RB-M109 | measured | bounded Nearby Networks catalog plus final Wi-Fi menu/list/detail | 1,558,808 B linked flash; 175,168 B static RAM; app/factory images 1,558,552/1,624,240 B; post-warm exact HIL heap total/free/min 206,284/140,032/76,084 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.107.0-wifi-networks`, `E-BUILD-107`/`E-AUTO-071`/`E-HIL-131`/`E-UX-026`; +7,056 B linked flash, +2,408 B static RAM and +6,544/+6,544 B images vs 0.106. The allocation-free 32-record BSSID catalog has stable insertion order and bounded replacement. A fresh boot exposes a one-time 816 B ESP-IDF Wi-Fi warm allocation; three independent post-warm endpoints and both full lifecycle endpoints are byte-identical. Two physical lifecycles find 13 then 20 unique networks with zero drops/writes and final lease 0; IRAM still has zero growth margin |
| RB-M110 | measured | passive Wi-Fi client decoder, bounded Devices catalog and list/detail | 1,566,368 B linked flash; 178,360 B static RAM; app/factory images 1,566,512/1,632,048 B; post-warm exact HIL heap total/free/min 203,092/137,032/75,112 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.108.0-wifi-devices`, `E-BUILD-108`/`E-AUTO-072`/`E-HIL-132`/`E-UX-027`; +7,560 B linked flash, +3,192 B static RAM and +7,960/+7,808 B images vs 0.107. Fixed storage adds a 64-frame ingress queue and 32-client catalog; runtime monitoring is volatile/NVS-disabled and allocation-free in the app path. Two physical lifecycles have byte-identical post-warm heap, observe real clients over all 13 channels with zero drops/writes, keep static chrome/detail unchanged and finish with lease 0; IRAM still has zero growth margin |
| RB-M111 | measured | passive Wi-Fi airtime aggregation and Channels graph | 1,570,480 B linked flash; 179,680 B static RAM; app/factory images 1,570,880/1,636,416 B; post-warm exact HIL heap total/free 201,772/135,712 B, minimum floor 73,776 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.109.0-wifi-channels`, `E-BUILD-109`/`E-AUTO-073`/`E-HIL-133`/`E-UX-028`; +4,112 B linked flash, +1,320 B static RAM and +4,368/+4,368 B images vs 0.108. The delta includes bounded 13-bin airtime state and 1 KiB extra shared diagnostic capacity. Two physical lifecycles measure all channels with stable post-warm total/free heap, zero writes, inactive buzzer and final lease 0; IRAM remains full |
| RB-M112 | measured | direct Wi-Fi packet recorder route and changed-metric-only live UI | 1,571,740 B linked flash; 179,680 B static RAM; app/factory images 1,572,144/1,637,680 B; post-warm exact HIL heap total/free 201,772/135,712 B, minimum floor 73,824 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.110.0-wifi-capture`, `E-BUILD-110`/`E-AUTO-074`/`E-HIL-134`/`E-UX-029`/`E-CAPTURE-004`; +1,260 B linked flash, zero static RAM and +1,264/+1,264 B images vs 0.109. The product route reuses the existing bounded 16×256 B capture and single-workspace PCAP/persistence path; it adds no payload buffer. Two physical lifecycles have byte-identical post-warm heap, only live metric rows change, privacy cancel performs zero writes and final lease is 0; IRAM remains full |
| RB-M113 | measured | bounded passive BLE Nearby catalog and direct list/detail UI | 1,579,464 B linked flash; 182,080 B static RAM; app/factory images 1,579,872/1,645,408 B; post-warm exact HIL heap total/free/min 199,372/133,652/60,324 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.111.0-ble-nearby`, `E-BUILD-111`/`E-AUTO-075`/`E-HIL-135`/`E-UX-030`; +7,724 B linked flash, +2,400 B static RAM and +7,728/+7,728 B images vs 0.110. The allocation-free catalog holds at most 32 addresses and updates only changed rows. Two physical lifecycles are byte-identical after warm-up, receive 30 then 32 unique devices with zero drops, keep static chrome and open detail untouched, perform zero writes and finish with lease 0; IRAM remains full |
| RB-M114 | measured | allocation-free descending-signal order for every live radio-object list | 1,578,308 B linked flash; 182,080 B static RAM; app/factory images 1,578,720/1,644,256 B; exact HIL heap total/free/min 199,372/133,652/61,208 B for BLE and 199,372/133,088/61,208 B for both Wi-Fi jobs; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.112.0-signal-order`, `E-BUILD-112`/`E-AUTO-076`/`E-HIL-136`/`E-UX-031`; −1,156 B linked flash, zero static RAM and −1,152/−1,152 B images vs 0.111. Stable insertion sort works in the existing fixed 32-entry arrays; no sort buffer or heap allocation is added. One fresh and two same-hash reuse runs prove all three catalogs strongest-first, zero drops, byte-stable post-warm heap, data-only live redraw and final lease 0; IRAM remains full |
| RB-M115 | measured | compact radio-object facts and shared qualitative/numeric signal meter | 1,578,716 B linked flash; 182,080 B static RAM; app/factory images 1,579,120/1,644,656 B; exact HIL heap total/free/min 199,372/133,652/61,292 B for BLE and 199,372/133,088/61,292 B for both Wi-Fi jobs; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.113.0-dense-details`, `E-BUILD-113`/`E-AUTO-077`/`E-HIL-137`/`E-UX-032`; +408 B linked flash, zero static RAM and +400/+400 B images vs 0.112. One shared renderer and nine localized strings replace three technical counters without dynamic allocation. One fresh and two same-hash reuse runs retain 17 TFT states, byte-stable post-warm heap, zero detail/chrome changes, zero radio drops/writes and final lease 0; IRAM remains full |
| RB-M116 | measured | identity-stable Nearby Networks navigation during live RSSI updates | 1,579,500 B linked flash; 182,312 B static RAM; app/factory images 1,579,904/1,645,440 B; exact Wi-Fi HIL heap total/free/min 199,140/132,888/69,084 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.114.0-stable-network-nav`, `E-BUILD-114`/`E-AUTO-078`/`E-HIL-138`/`E-UX-033`; +784 B linked flash, +232 B static RAM and +784/+784 B images vs 0.113. The fixed 32×BSSID navigation snapshot is allocation-free. One fresh run locks 23 rows, survives eight actions, two more scans and 28 catalog revisions with byte-stable post-warm heap, unchanged order/selection identity, zero chrome/detail changes/writes and final lease 0; IRAM remains full |
| RB-M117 | measured | passive Wi-Fi device fingerprint, full IEEE MA-L lookup and selected-channel live radar | 2,874,880 B linked flash; 198,568 B static RAM; app/factory images 2,875,280/2,940,816 B; exact Wi-Fi HIL heap total/free/min 182,884/116,892/55,004 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.115.0-wifi-device-intelligence`, `E-BUILD-115`/`E-AUTO-079`/`E-HIL-139`/`E-UX-034`; +1,295,380 B linked flash, +16,256 B static RAM and +1,295,376/+1,295,376 B images vs 0.114. The 1,279,488 B pinned IEEE MA-L table is flash-resident and binary-searched without heap; the 32-device catalog retains bounded WPS/SSID/rate/generation/range facts. One fresh run finds 2→3 clients, locks identity/channel 4, receives a selected-client update, keeps passport/chrome stable, performs zero writes and ends lease 0. Minimum free heap is 14,080 B below 0.114 and far below the historical 128 KiB Survey floor, so mixed-workload release endurance remains the authority and future identity fields must not add unbounded memory; IRAM remains full |
| RB-M118 | measured | per-channel session mean, gray/current overlay and mean-based free-channel choice | 2,874,896 B linked flash; 198,800 B static RAM; app/factory images 2,875,296/2,940,832 B; exact Wi-Fi HIL heap total/free/min 182,652/116,660/54,724 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.116.0-wifi-channel-average`, `E-BUILD-116`/`E-AUTO-080`/`E-HIL-140`/`E-UX-035`; +16 B linked flash, +232 B static RAM and +16/+16 B images vs 0.115. Thirteen 64-bit sums with bounded dwell counts and thirteen rendered averages are fixed and allocation-free. A fresh run proves 2→3 complete sweeps, visible gray means, mean-based 1/6/11 recommendation, 509 dynamic/zero static changed pixels, byte-identical post-warm total/free heap, zero writes and final lease 0. The focused minimum is 280 B below 0.115, so accepted mixed-workload release endurance remains authoritative; IRAM remains full |
| RB-M119 | measured | integrated Wi-Fi device identity and selected-channel live signal detail | 2,875,204 B linked flash; 198,800 B static RAM; app/factory images 2,875,360/2,940,896 B; exact Wi-Fi HIL heap total/free/min 182,652/116,660/54,724 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.117.0-wifi-device-live-detail`, `E-BUILD-117`/`E-AUTO-081`/`E-HIL-141`/`E-UX-036`; +308 B linked flash, zero static RAM and +64/+64 B images vs 0.116. Removing the extra radar state adds no buffer or heap allocation. Fresh HIL accepts two selected-client updates on locked channel 12, changes 2,120 live and zero identity/chrome pixels, preserves exact post-warm total/free heap, writes zero bytes and ends lease 0. The 54,724 B focused minimum remains far below the historical 128 KiB Survey floor, so mixed-workload release endurance remains authoritative; IRAM remains full |
| RB-M120 | measured | passive Wi-Fi network passport, vendor lookup and monotonic hidden-SSID enrichment | 2,890,164 B linked flash; 209,200 B static RAM; app/factory images 2,890,320/2,955,856 B; exact Wi-Fi HIL heap total/free/min 172,252/104,532/41,148 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.118.0-wifi-network-intelligence`, `E-BUILD-118`/`E-AUTO-082`/`E-HIL-142`/`E-UX-037`; +14,960 B linked flash, +10,400 B static RAM and +14,960/+14,960 B images vs 0.117. Fixed observation/scan/catalog facts carry auth/ciphers/channel width/PHY/WPS/FTM/antenna/country metadata and reuse the flash-resident 39,984-record MA-L table; fail-closed diagnostic capacity grows by 1 KiB after a retained `state_overflow`. Fresh HIL finds 15→19 networks, validates a Hewlett Packard passport, byte-stable post-warm total/free heap, zero writes and final lease 0. Hidden→known SSID by BSSID is native-tested; the ambient run observed zero resolutions. The 41,148 B focused minimum is 13,576 B below 0.117 and does not supersede mixed-workload release endurance; IRAM remains full |
| RB-M121 | measured | integrated BSSID-bound Wi-Fi network live radar | 2,891,428 B linked flash; 209,464 B static RAM; app/factory images 2,891,840/2,957,376 B; exact Wi-Fi HIL heap total/free/min 171,988/104,256/40,540 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.119.0-wifi-network-live-radar`, `E-BUILD-119`/`E-AUTO-083`/`E-HIL-143`/`E-UX-038`; +1,264 B linked flash, +264 B static RAM and +1,520/+1,520 B images vs 0.118. The dominant RAM delta is 32 fixed signal-stat records that move with their BSSID slots; sample count, min/max and latest trend are allocation-free and reset on task entry. Fresh HIL advances a real Keenetic record 4→5 samples and −71→−70 dBm, changes 86 radar/zero outside pixels, preserves byte-identical post-warm total/free heap, writes zero bytes and ends lease 0. The focused minimum is 608 B below 0.118 and does not supersede mixed-workload release endurance; IRAM remains full |
| RB-M122 | measured | all-channel visible-mean Wi-Fi recommendation and selected-axis highlight | 2,891,648 B linked flash; 209,464 B static RAM; app/factory images 2,892,048/2,957,584 B; exact Wi-Fi HIL heap total/free/min 171,988/104,460/40,464 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.120.0-wifi-channel-choice`, `E-BUILD-120`/`E-AUTO-084`/`E-HIL-144`/`E-UX-039`; +220 B linked flash, zero static RAM and +208/+208 B images vs 0.119. Ranking reuses the existing 13 fixed means, computes adjacent pressure on the stack and stores no new state. Fresh HIL measures all channels, recommends/highlights 13 after 2 and 3 sweeps, changes 1,195 dynamic/zero unrelated static pixels, preserves byte-identical post-warm total/free heap, writes zero bytes and ends lease 0. The focused minimum is 76 B below 0.119 and does not supersede mixed-workload release endurance; IRAM remains full |
| RB-M123 | measured | channel-neutral Wi-Fi current-load bar palette | 2,891,644 B linked flash; 209,464 B static RAM; app/factory images 2,892,048/2,957,584 B; exact Wi-Fi HIL heap total/free/min 171,988/104,460/34,996 B; RTC no-init 108 B; IRAM 16,384/16,384 B | board-01 `0.121.0-wifi-channel-neutral-bars`, `E-BUILD-121`/`E-AUTO-085`/`E-HIL-145`/`E-UX-040`; −4 B linked flash, zero static RAM/image growth vs 0.120. Removing channel identity from the color function adds no state or allocation. Fresh HIL measures all 13 channels, recommends 13 after 2 and 3 sweeps, changes 998 live/zero static pixels, preserves byte-identical post-warm total/free heap, writes zero bytes and ends lease 0. Focused minimum does not supersede mixed-workload release endurance; IRAM remains full |
| RB-M124 | measured | passive BLE advertisement intelligence, company lookup and integrated radar | 3,049,684 B linked flash; 228,688 B static RAM; app/factory images 3,050,096/3,115,632 B; exact BLE HIL heap total/free/min 152,764/82,248/9,760 B; dedicated DIRAM 309,456/341,760 B (90.55%, 32,304 B remaining) | board-01 `0.122.2-ble-device-intelligence`, `E-BUILD-122`/`E-AUTO-086`/`E-HIL-146`/`E-UX-041`; +158,040 B linked flash, +19,224 B static RAM and +158,048/+158,048 B images vs 0.121. A 128,384 B flash asset holds 4,012 assigned companies; bounded advertisement facts widen shared Observation/queue/session/catalog state. Two physical lifecycles have byte-identical post-warm heap, zero drops/writes and final lease 0, but the 9,760 B historical minimum is far below RB-04. This focused functional checkpoint explicitly does not supersede accepted 0.89 endurance; mixed-workload memory consolidation and a new release-budget run are required after the baseline feature set changes |
| RB-M125 | measured | passive all-receiver nRF24 signal finder | 3,055,192 B linked flash; 229,448 B static RAM; app/factory images 3,055,600/3,121,136 B; exact nRF24 HIL heap total/free/min 152,004/81,772/67,540 B; dedicated DIRAM 310,216/341,760 B (90.77%, 31,544 B remaining) | board-01 `0.123.0-nrf24-signal-finder`, `E-BUILD-123`/`E-AUTO-087`/`E-HIL-147`/`E-UX-042`; +5,508 B linked flash, +760 B static RAM and +5,504/+5,504 B images vs 0.122.2. Fixed 83-bin baseline/response state, product route, diagnostics and HIL surface remain allocation-free. Focused physical minimum stays below RB-04 and does not supersede mixed-workload release endurance |
| RB-M126 | measured | passive wide-span CC1101 frequency finder with robust ambient rejection | 3,060,648 B linked flash; 233,288 B static RAM; app/factory images 3,061,056/3,126,592 B; exact CC1101 HIL heap total/free/min 148,164/77,932/63,700 B; dedicated DIRAM 314,056/341,760 B (91.89%, 27,704 B remaining) | board-01 `0.124.1-cc1101-frequency-finder`, `E-BUILD-124`/`E-AUTO-088`/`E-HIL-148`/`E-UX-043`; +5,456 B linked flash, +3,840 B static RAM and +5,456/+5,456 B images vs 0.123. Three fixed 1,099-bin arrays (baseline, raw rise and held response), 240-column projection and diagnostics are allocation-free. Two ambient runs preserve heap, reject retained predecessor false peaks and end lease 0. Focused minimum stays below RB-04 and does not supersede mixed-workload release endurance |
| RB-M127 | measured build / physical open | product IR Library metadata plus separate two-board NEC fixture foundation | product 3,061,504 B linked flash; 233,288 B static RAM; app/factory images 3,061,904/3,127,440 B; dedicated DIRAM unchanged at 314,056/341,760 B (91.89%, 27,704 B remaining). Separate fixture: 322,215 B linked flash; 22,724 B static RAM; app/factory 322,624/388,160 B; DIRAM 74,519/341,760 B | unflashed source `0.125.0-ir-fixture-foundation` / fixture `0.1.0-ir-nec`, `E-BUILD-125`/`E-AUTO-089`, source `f1b3394`; product delta vs 0.124.1 is +856 B linked flash, zero static RAM and +848/+848 B images. The separate fixture budget never enters the product image. No physical heap or two-board result exists yet, so RB-04 and accepted 0.89 endurance are not superseded |
| RB-M128 | measured build + physical positive | pre-app safety guard, physical IR envelope tolerance and closed-loop two-board NEC | product 3,062,560 B linked flash; 233,288 B static RAM; app/factory images 3,062,960/3,128,496 B; RTC no-init 128 B; physical heap total/free/min 148,164/77,932/63,700 B. Fixture remains 322,215 B linked flash and 22,724 B static RAM | board-01/02 `0.129.0-pre-app-watchdog`, `E-BUILD-129`/`E-AUTO-093`/`E-HIL-150`/`E-RADIO-014`/`E-STORAGE-031`; +1,056 B linked flash, zero static-RAM growth and +1,056/+1,056 B images vs 0.125. The physical run keeps heap invariant across NEC receive/save/cold reopen, but its 63,700 B focused minimum is below RB-04 and does not replace mixed-workload endurance |
| RB-M129 | measured diagnostic build + physical localization | isolated-main shared-MISO characterization with all receiver operations suppressed | product-derived diagnostic 3,063,436 B linked flash; 233,288 B static RAM; app/factory images 3,063,840/3,129,376 B; dedicated DIRAM 314,056/341,760 B (91.89%, 27,704 B remaining); isolated physical heap total/free/min 148,164/78,440/78,440 B | board-02 `0.131.0-isolated-main-miso`; +876 B linked flash, zero static RAM and +880/+880 B images vs exact product 0.129. The retained run samples GPIO13 only, clocks zero SPI bytes, performs zero receiver/TX operations and ends Home/lease 0. Its higher focused heap minimum is diagnostic-only and does not promote the product or supersede RB-04/mixed-workload release endurance |
| RB-M130 | measured build + focused physical safety | allocation-free deadline state and first Product Survey Wi-Fi worker trip/restart/clear | 3,066,128 B linked flash; 233,360 B static RAM; app image 3,066,528 B; boot-before exact HIL heap total/free/min 148,092/77,860/63,628 B | board-01 `0.133.0-worker-deadline-supervision`, `E-BUILD-133`/`E-AUTO-094`/`E-HIL-154`/`E-SAFETY-002`; +3,568 B linked flash and +72 B static RAM versus exact product 0.129. One Wi-Fi worker arm/two heartbeats/one trip cleanly releases lease and survives restart. This fault-focused run neither exercises a normal mixed Survey workload nor supersedes RB-04/release endurance |
| RB-M131 | measured build + normal/fault-focused physical safety | BLE-calibrated Product Survey deadline with normal cycle plus trip/restart/clear | 3,066,124 B linked flash; 233,360 B static RAM; app image 3,066,528 B; boot-before exact HIL heap total/free/min 148,092/77,860/63,628 B | board-01 `0.134.0-ble-worker-deadline`, `E-BUILD-134`/`E-AUTO-095`/`E-HIL-155`/`E-SAFETY-003`; −4 B linked flash and zero static-RAM/image delta versus 0.133. One normal BLE cycle accepts 34/34 with zero drops/retries and no false trip under a 6.1 s bound below the 8 s deadline; the second lifecycle trips at 8,001 ms and cleanly releases lease. This focused run does not exercise a normal mixed Survey workload or supersede RB-04/release endurance |

| RB-M132 | measured build + normal/fault-focused physical safety | Product Survey preparation/admission deadline before the calibrated Wi-Fi+BLE worker boundary | 3,067,656 B linked flash; 233,360 B static RAM; app image 3,068,064 B; boot-before exact HIL heap total/free/min 148,092/77,860/63,628 B | board-01 `0.135.0-survey-preparation-deadline`, `E-BUILD-135`/`E-AUTO-096`/`E-HIL-156`/`E-SAFETY-004`; +1,532 B linked flash, +1,536 B image and zero static-RAM delta versus 0.134. A normal BLE lifecycle arms preparation then worker, accepts 30/30 with zero scan drops/retries and no false trip; a pre-hardware 10 s stall trips preparation at 8,001 ms and cleanly releases lease. This focused run does not exercise a normal mixed Survey workload or supersede RB-04/release endurance |
| RB-M133 | measured build + normal/fault-focused physical safety | Wi-Fi Capture Store worker deadline plus no-PSRAM workspace consolidation | 3,059,360 B linked flash; 207,928 B static RAM; app image 3,059,760 B; boot-before exact HIL heap total/free/min 173,524/103,248/89,060 B | board-01 `0.136.0-capture-store-deadline`, `E-BUILD-136`/`E-AUTO-097`/`E-HIL-157`/`E-SAFETY-005`; −8,296 B linked flash, −25,432 B static RAM and −8,304 B image versus 0.135. Lifecycle-exclusive Session/FatFs workspaces are shared. Normal Capture Store mounts with 93,544 B free heap, 32,756 B largest block and error zero, saves 2 frames/433 B and advances generation 98→99; a pre-storage 10 s stall trips at 8,001 ms with zero writes and cleanly releases lease. This focused run does not exercise a normal mixed workload or supersede RB-04/release endurance |
| RB-M135 | measured build + normal/fault-focused physical safety | IR Capture Store worker deadline plus no-OS Safe Mode restart | 3,061,508 B linked flash; 207,960 B static RAM; app/factory images 3,061,920/3,127,456 B; normal pre-mount heap free/largest 94,136/51,188 B | board-01 `0.138.0-safety-restart-noos`, `E-BUILD-138`/`E-AUTO-099`/`E-HIL-159`/`E-SAFETY-006`; +12 B linked flash, zero static RAM and +16/+16 B image versus 0.137. Normal NEC Save advances generation 106→107; a pre-storage 10 s stall trips at 8,001 ms with zero writes, no-OS restart returns in 947.445 ms and final lease is zero. This focused run does not exercise a normal mixed workload or supersede RB-04/release endurance |

The probe's `heap_min_free` covers only its short diagnostic run. It does not predict
Wi-Fi/BLE buffers, display caches, Session queues, storage transactions, or the
≥45-minute/≥8-cycle Survey gate. The 0.x figure includes legacy functionality and feasibility
contracts, so it cannot define the clean platform shape.

## Provisional 1.x guardrails

These limits are review triggers, not evidence that the product meets its NFRs.

| ID | Guardrail | Rationale / closure |
|---|---|---|
| RB-01 | No required path may depend on PSRAM | board-01/BOM define N16/no-PSRAM; board-02 N16R8 memory collides with display pins and therefore confirms that ROM capacity alone cannot expand the portable envelope |
| RB-02 | Keep two bootable app slots and at least 12.5% free space in either selected slot | preserves OTA/rollback and growth; final values require the partition ADR |
| RB-03 | Clean S2 platform: static RAM ≤ 96 KiB and free internal heap ≥ 240 KiB after interactive boot | leaves room for the first radio/storage slice; measure on the independent target |
| RB-04 | S3 passive Survey steady state: free internal heap ≥ 160 KiB and minimum ≥ 128 KiB with no downward trend across ≥45 minutes and ≥8 complete release cycles | reserves bounded worker/parse/export headroom; close within the one-hour endurance budget using heap time series and queue high-water marks |
| RB-05 | Interactive UI ≤ 2 s after cold boot; UI callbacks ≤ 10 ms; Back/lease release ≤ 150 ms | existing NFR-001…003; close with device timestamps and external HIL timing |
| RB-06 | Sustained storage throughput ≥ 4× measured p99 ingress of the selected source set; commit/power-cut must preserve all prior committed records | avoids an arbitrary SD-only number; measure source rate, SD and LittleFS separately |
| RB-07 | A 10,000-transition radio→storage→radio test has zero bus errors, all non-owner CS lines inactive, and zero leaked leases | closes transaction policy only with HW-T03/HW-T05 trace evidence |
| RB-08 | No unmeasured receiver combination is enabled by default; accepted combinations must complete endurance without brownout/reset and stay inside measured regulator/thermal limits | power numbers require HW-T10; unavailable equipment narrows scope rather than inventing capacity |

## Measurement closure matrix

| Area | Current state | Next reproducible measurement | Gate impact |
|---|---|---|---|
| Flash/static RAM | platform/runtime through exact 0.104, Survey UI, codec, SessionStore v6 including RAW/IR pulses, persistent Library/export, SD metadata, guarded FAT persistence/reset/power-cut, Wi-Fi/BLE, receiver views, safety supervisor and passive IR capture are measured; exact 0.104 uses 172,760 B static RAM and 1,549,056 B linked flash inside the 4 MiB app slot, but the dedicated 16,384 B IRAM region has zero remaining bytes | recover or explicitly rebudget IRAM before any further ISR-resident code; retain exact size/map deltas as S5 adds complete module workflows without moving the product partition | S1 lower bound; S2–S4 accepted; S5 tracked with a critical IRAM headroom constraint |
| Runtime heap/queues | lease lifecycle is measured over 1,000 UI cycles; exact 0.89 passes 8 complete Wi-Fi+BLE→SD→Library cycles in 2,799.845 s with 367 forwarded observations, zero drops and invariant heap 231,772/166,812/147,460 B | keep the exact-candidate check in every release workflow and extend it only when a newly enabled source changes the workload | RB-04 and the S4 endurance gate are accepted |
| Boot/UI latency | capability-built home interactive-ready 0.373 s and TFT capture measured | measure external cold power-on and later product services, not only device milestone | blocks final NFR-001 verification, not S2 bootstrap |
| Storage throughput/atomicity | bounded SessionStore matrices, guarded FAT/remount/reset, isolated LittleFS recovery, exact 0.89 endurance and exact 0.101 six-boundary physical power-cut are measured; exact 0.102 host-tests schema-v5 RAW pulse commit/reopen/corrupt rejection and its physical no-save path leaves product 95/0 unchanged with zero writes | prove a known physical RAW burst through explicit atomic save and cold Library CSV, then repeat common recovery evidence only when the shared store/media policy changes | PR-005/RB-06 S4 slice is accepted for one board/card; CAP-030 persistence and S8 release-candidate recovery remain open |
| Shared bus | identity reads only | 10,000 transition loop with logic trace, error counters, and post-test identities | blocks RB-07 and coexistence ADR acceptance |
| Power/thermal | unknown, no instrument available | idle/backlight/SD/each passive receiver/combined rail min-avg-peak and temperature | limits combinations under RB-08; does not block Wi-Fi-first platform work |

## Decisions enabled now

- The clean 1.x target must be configured for no PSRAM and must report a profile
  mismatch as a fault.
- Passive Wi-Fi remains the first Survey-source candidate because it exercises the
  end-to-end workflow without relying on unresolved shield buses or external
  assemblies.
- HIL probe and 0.x numbers bracket current evidence but neither is a target budget.
- The automated probe UI passes RB-03 with 26,388 B static RAM and 341,492 B free
  heap; storage/runtime and Survey must preserve the guardrail through measured deltas.
- The first runtime lease path passes RB-05 for Back/release acknowledgement over
  1,000 cycles and returns to the exact pre-run free/minimum heap values.
- The bounded Session-codec target remains inside RB-03/RB-04 with 48,628 B static
  RAM and 319,252 B free heap; its 17,472 B delta is fixed self-check workspace, not
  evidence of filesystem transaction cost or endurance.
- The two-generation RAM SessionStore target remains inside RB-03/RB-04 at 74,148 B
  static RAM and 293,732 B free heap. Its extra 25,520 B deliberately retains a second
  maximum-size diagnostic generation; a physical adapter must measure its own cache.
- The offline Library target remains inside RB-03/RB-04 at 79,132 B static RAM and
  288,748 B free heap. Its 4,984 B static-RAM delta adds the bounded controller and
  caller-owned reopen result; the first stack-copy implementation was rejected.
- The bounded export target remains inside RB-03/RB-04 at 79,772 B static RAM and
  288,108 B free heap. Its 640 B delta is the static serial artifact buffer; no
  filesystem cache or persistence cost is represented.
- The read-only discovery target remains inside RB-03/RB-04 at 80,588 B static RAM
  and 287,292 B free heap. Its 816 B delta covers the record/formatter and board
  adapter; no SD driver, filesystem cache, or persistence cost is represented.
- Mount policy adds 1,016 B linked flash and no static-RAM/heap delta. The unchanged
  memory confirms that no SD driver or filesystem cache was started.
- The RO protocol plan adds 884 B linked flash and 512 B static RAM for its report;
  it still starts no SPI/SD driver or filesystem cache.
- The guarded FAT SessionStore remains just inside RB-03 at 94,996 B static RAM and
  272,648 B free heap after boot. Its 72,648 B linked-flash and 4,992 B static-RAM
  deltas over 0.27 include SDFS/FatFs plus the physical adapter; the 237,716 B observed
  minimum during the short postflight is below the RB-03 free-heap guardrail and must
  be reviewed before S2, not treated as an endurance result.
- The 0.29/0.30 ESP-IDF SDSPI images used 99,932 B static RAM, 1,628 B above the
  temporary RB-03 ceiling. Map review found a redundant 4,672 B physical-recovery
  `SurveySession`; 0.31 reuses the existing caller-owned validation session and drops
  to 95,260 B, 3,044 B below RB-03. A guarded boundary-6 reset/recovery passes on the
  shared workspace. The FatFs workspace remains caller-owned rather than hidden on
  the loop stack.
- Linking the first passive Wi-Fi source with the storage measurement image adds
  18,340 B static RAM and 395,209 B linked flash. Version 0.32 is an S3 source slice,
  not the clean S2 platform: it exceeds RB-03 but keeps post-run minimum heap at
  186,376 B, above RB-04's 128 KiB floor. The 32-scan p99 ingress requires 2,184 B/s
  under RB-06, exposing the need for bounded batching rather than per-scan sync.
- The fixed queue/policy adds 600 B static RAM to the combined source/storage image.
  Synthetic 64-observation batching delivers 9,068 encoded B/s and closes RB-06
  with 4.15x margin; this is service-rate evidence, not a substitute for real
  Wi-Fi→queue→SD HIL.
- The real fixed ring in 0.34 adds 4,672 B static RAM; postflight minimum heap of
  149,308 B remains above the 128 KiB RB-04 floor but leaves only 18,236 B headroom.
  Product UI/background workers require map/heap review and no duplicate full Session
  buffers.
- Current-boot persistent Library admission/export in 0.35 adds 608 B static RAM
  and 1,312 B linked flash. Minimum heap 147,692 B remains 16,620 B above the RB-04
  floor; the entry reuses caller-owned `librarySession`, while boot catalog and
  concurrent workers require a separate map/release-endurance review; an extended
  8 h qualification is optional after major storage/runtime/radio changes.
- Storage, power, and shared-bus limits remain explicit unknowns; features depending
  on them cannot be promoted from `unknown` to `available` by documentation alone.

Latest build delta `RB-M133`: exact 0.136 uses 3,059,360 B linked flash and 207,928 B
static RAM; its app image is 3,059,760 B. This is −8,296 B linked flash, −25,432 B
static RAM and −8,304 B image versus 0.135. The reduction aliases only workspaces
whose owning lifecycles are mutually exclusive: Survey/diagnostic Session and
product/diagnostic FatFs. Boot-before heap rises to 173,524/103,248/89,060 B. The
normal Capture Store reaches mount with 93,544 B free and a 32,756 B largest block,
reports mount error zero, persists 2 frames/433 B and advances generation 98→99.
The injected pre-storage path trips at 8,001 ms before any physical write. It does
not execute a normal mixed workload. Exact 0.129 remains the physical functional
baseline; RB-04 plus mixed-workload release endurance remain the resource/release
baseline.

The source-bound `0.2.4` diagnostic fixture uses 332,135 B program flash and 22,844 B
static RAM. Its +9,920/+120 B delta over the fixed-NEC fixture adds read-only identity
telemetry for all nRF chip selects, both data-pin orientations and shared-bus CC1101;
it does not enter or change the exact product image. The physical 2/2-step diagnostic
performs zero emissions and retains no runtime-heap claim; its negative receiver
inventory is recorded in
[board-02 evidence](../../tests/hil/evidence/board-02-rf-shield-inventory-0.2.4.json).

Latest candidate delta `RB-M134`: exact 0.137 uses 3,061,496 B linked flash,
207,960 B static RAM and a 3,061,904 B app image. This is +2,136/+32/+2,144 B
versus 0.136 for the shared IR/Sub-GHz Store deadline, cancel and telemetry path.
Fixture 0.2.5 uses 332,247 B linked flash, 22,844 B static RAM and a 332,656 B
image. Its +112 B linked-flash delta over 0.2.4 gives the physically shared GPIO14
IR/CE3 pad one LEDC-safe owner and adds a source guard. These are build facts only:
the current physical IR station gate remains fail-closed.

Latest accepted delta `RB-M135`: exact 0.138 uses 3,061,508 B linked flash,
207,960 B static RAM and app/factory images 3,061,920/3,127,456 B. This is
+12/0/+16/+16 B versus 0.137 for replacing both Safe Mode software restarts with
the no-OS primitive. The normal IR Save reaches the storage boundary with
94,136 B free heap and a 51,188 B largest block; the injected path writes zero
bytes and does not claim a mount allocation. This is physical safety evidence,
not mixed-workload resource or release endurance.

Latest accepted delta `RB-M136`: exact 0.139 uses 3,078,272 B linked flash,
208,304 B static RAM and app/factory images 3,078,768/3,144,304 B. This is
+16,764/+344/+16,848/+16,848 B versus 0.138 for the power safety policy, explicit
assembly profile, real light-sleep/resume reporting, truthful Power UI and bounded
HIL-only RX fixture. The fresh board-01 runtime gate starts at heap
total/free/minimum 171,012/100,736/86,548 B; 300 ms light sleep preserves both
free/minimum values exactly. The authorized Sub-GHz Store reaches mount with
91,656 B free and a 49,140 B largest block and advances catalog 109→110. The
low-voltage path opens no filesystem and performs zero writes. This is a focused
runtime checkpoint, not mixed-workload or release endurance, and it does not add a
physical positive-RF claim.

Latest accepted delta `RB-M137`: exact 0.140 uses 3,084,428 B linked flash,
210,984 B static RAM and app/factory images 3,084,592/3,150,128 B. This is
+6,156 B linked flash, +2,680 B static RAM and +5,824/+5,824 B images versus
0.139 for the OOK/FSK chooser, bounded 512-event GDO0 capture state, CC1101
asynchronous receive registers and diagnostics. Dedicated DIRAM is
294,164/341,760 B (86.07%, 47,596 B remaining); the dedicated IRAM region remains
exactly 16,384/16,384 B with no headroom. The one-flash board-01 delta preserves
heap total/free/minimum exactly at 168,076/97,800/83,612 B across FSK and adjacent
OOK no-signal lifecycles, with zero storage/TX side effects. It is not a physical
positive-RF or mixed-workload release budget. Compact retention reduces the checked
HIL bundle from 45,818,642 B to less than 1 MiB without discarding run, PNG or
source/artifact identities.

Latest accepted delta `RB-M138`: exact 0.144 uses 3,087,248 B linked flash,
211,208 B static RAM and app/factory images 3,087,744/3,153,280 B. This is
+2,820 B linked flash, +224 B static RAM and +3,152/+3,152 B images versus
0.140 for the plan-v10 Full/Guided receiver and artifact execution, split
current-free/boot-lifetime-minimum heap gates and applicability-aware PCAP audit.
Dedicated DIRAM is 294,388/341,760 B (86.14%, 47,372 B remaining); dedicated
IRAM remains exactly 16,384/16,384 B with no headroom. The accepted board-01
delta starts with 167,852 B total heap and finishes Full with 96,880 B free and
a 63,848 B boot-lifetime minimum, leaving 14,960 B above the 80 KiB current-free
gate and 14,696 B above the 48 KiB minimum gate. It runs bounded receive work on
three nRF24 modules, CC1101, OOK, FSK and IR plus read-only product and disposable
artifact audits; product generation 110/zero observations remains unchanged,
product writes and radio TX remain zero, and the 505 B scratch is removed. This
focused delta is not a mixed-workload release budget and does not replace the
stage-end matrix or a qualified physical RF-positive gate.

Latest accepted delta `RB-M139`: exact 0.145 uses 3,089,868 B linked flash,
211,224 B static RAM and app/factory images 3,090,368/3,155,904 B. This is
+2,620 B linked flash, +16 B static RAM and +2,624/+2,624 B images versus
0.144 for persistent EN/RU language, five brightness levels, the runtime
Forest/High Contrast semantic palette and a fail-closed unavailable Sound row.
Dedicated DIRAM is 294,404/341,760 B (86.14%, 47,356 B remaining); dedicated
IRAM remains exactly 16,384/16,384 B with no headroom. One-flash board-01 HIL
and two physical hard resets prove changed preferences survive reboot and the
restored RU/100%/Forest values persist again. The run issues zero radio TX,
keeps buzzer and nRF CE inactive, reports zero input errors/drops and finishes
Home/none/lease 0. This focused interface delta does not replace the stage-end
matrix or qualified physical RF-positive gate.

Test-only fixture measurement `RB-M140`: fixture `0.3.0-subghz-safe` at source
`4f97b3a751b96c7573c056d4ac7562ef410c06cc` uses 335,955 B linked flash,
22,876 B static RAM and app/factory images 336,352/401,888 B. Dedicated
DIRAM is 74,687/341,760 B and IRAM is exactly 16,384/16,384 B. Firmware,
factory, ELF and map hashes are
`32f3619f66beeacbd3e05b1148699494cc808a24b4779f4ded2d131c0f2ffb9c`,
`98b712c4f1979506e010c37e748b4f7d4aba4fc2a7ebfb04874479483e4b6586`,
`72dd88393fe1cbe9c3ef3f50e31f353ce6ffd883cd922429ed956b85d91c5798` and
`bd4d6582339441c9818525713467b64c85cb5997755157c351718d7d3ce65b35`.
This separate test image does not change the product budget and its passing build
does not constitute physical RF evidence.

Host/build Target-foundation measurement `RB-M141`: `E-TARGET-002` uses
3,090,668 B linked flash, 211,224 B static RAM and app/factory images
3,091,168/3,156,704 B. This is +800 B linked flash, zero static-RAM growth and
+800/+800 B images versus exact 0.145 for deterministic Target CBOR/manifest,
exact Observation admission and the reusable two-head Target journal. Dedicated
DIRAM remains 294,404/341,760 B (86.14%, 47,356 B remaining); dedicated IRAM
remains exactly 16,384/16,384 B. The ≤16 KiB `TargetCatalog`, 16 KiB codec
workspace and explicit recovery scratch are lifecycle-owned objects and are not
yet instantiated as permanent product globals; S6.4 product integration must
measure their live heap/static placement. This is host/build evidence, not HIL.

Host/build explainable-correlation measurement `RB-M142`: `E-CORR-001` uses
3,090,892 B linked flash, 211,224 B static RAM and app/factory images
3,091,392/3,156,928 B. This is +224 B linked flash, zero static-RAM growth and
+224/+224 B images versus `E-TARGET-002`; the correlation code is compiled but
its bounded service/log are not yet permanent product globals. Dedicated DIRAM
remains 294,404/341,760 B (86.14%, 47,356 B remaining), and dedicated IRAM
remains exactly 16,384/16,384 B. `CorrelationDecisionLog` is host-guarded at
≤16 KiB and contains at most 32 immutable decisions; S6.2 persistence and S6.4
runtime integration must measure its retained-storage and live placement costs.
This is host/build evidence, not HIL.

Host/build atomic Target-state measurement `RB-M143`: `E-CORR-002` uses
3,091,340 B linked flash, 211,224 B static RAM and app/factory images
3,091,840/3,157,376 B. This is +448 B linked flash, zero static-RAM growth and
+448/+448 B images versus `E-CORR-001` for deterministic schema-v2 encoding of
the Target graph and full decision history plus a dedicated six-boundary
dual-head journal. Dedicated DIRAM remains 294,404/341,760 B (86.14%, 47,356 B
remaining), and dedicated IRAM remains exactly 16,384/16,384 B. The 32 KiB
`TargetStateStoreWorkspace`, catalog and decision-log recovery scratch remain
explicit lifecycle-owned objects rather than permanent product globals; S6.4
runtime integration must measure their live placement and migration cost. This
is host/build evidence, not HIL.

Host/build reversible-Target measurement `RB-M144`: `E-CORR-003` uses
3,091,516 B linked flash, 211,224 B static RAM and app/factory images
3,092,016/3,157,552 B. This is +176 B linked flash, zero static-RAM growth and
+176/+176 B images versus `E-CORR-002` for schema-v1 merge/split Actions,
bounded graph restoration and schema-v3 atomic merge-history persistence.
Dedicated DIRAM remains 294,404/341,760 B (86.14%, 47,356 B remaining), and
dedicated IRAM remains exactly 16,384/16,384 B. `TargetMergeHistory` is 11,528 B
and bounded to eight complete two-Target snapshots; it, the 32 KiB state
workspace, catalog and decision log remain lifecycle-owned rather than permanent
product globals. S6.4 runtime integration must measure their live placement and
migration cost. This is host/build evidence, not HIL.

Host/build Target-comparison measurement `RB-M145`: `E-CORR-004` uses
3,091,760 B linked flash, 211,224 B static RAM and app/factory images
3,092,256/3,157,792 B. This is +244 B linked flash, zero static-RAM growth and
+240/+240 B images versus `E-CORR-003` for the read-only schema-v1
`target.compare` Action, exact two-Session lookup and bounded classification.
Dedicated DIRAM remains 294,404/341,760 B (86.14%, 47,356 B remaining), and
dedicated IRAM remains exactly 16,384/16,384 B. `TargetComparisonResult` is
7,736 B and holds at most 16 rows with four exact evidence references per side;
it remains lifecycle-owned and is not a permanent product global. S6.4 must
measure the combined live placement of Target state, two recovered Sessions and
the Compare view model. This is host/build evidence, not HIL.

On-device Targets measurement `RB-M146`: exact production
`0.146.0-targets` uses 3,108,996 B linked flash, 211,296 B static RAM and
app/factory images 3,109,152/3,174,688 B. Against exact accepted 0.145 this is
+19,128 B linked flash, +72 B static RAM and +18,784/+18,784 B images for
read-only pair recovery, bounded admission and the List/Compare/Detail product
route. Dedicated DIRAM is 294,476/341,760 B (86.16%, 47,284 B remaining), and
dedicated IRAM remains exactly 16,384/16,384 B. The foreground workspace is
22,544 B steady: 19,008 B of target/view state plus the 3,536 B controller. It
reuses the already lifecycle-owned Survey/Library Session buffers, while an
11,272 B scratch catalog exists only during atomic admission and is released
before rendering. Firmware/factory/ELF/map SHA-256 are
`f115f46b0e5e587ac1e1a4c83745c9f6d53818fd0c468de2adecf0bc99e1211c`/
`db8a396cf272e67662d31eb0ad13ddd890d36d85ed72e1402ad5e13ab32494c9`/
`d8d364734661e0c0b18c700cce1e16600a8e51ca318cf20f1053cec4f206ab0a`/
`b134c373147f553ba5aac2a8a511a726454c502a48ff82175bb9ecaf7fbba7ff`.
The corresponding physical rejection is retained as
[E-HIL-164](../../tests/hil/evidence/board-01-targets-stack-failure-0.146.json);
these size figures remain host/build evidence rather than an acceptance claim.

Targets stack-safety correction `RB-M147`: exact production
`0.147.0-targets-stack-safe` uses 3,107,636 B linked flash, 211,296 B static
RAM and app/factory images 3,108,144/3,173,680 B. Dedicated DIRAM remains
294,476/341,760 B (86.16%, 47,284 B remaining), and dedicated IRAM remains
16,384/16,384 B. The 7,736 B result now stays in the foreground workspace;
two comparison-side snapshots use 1,616 B of checked transient heap and
automatic release.
Native `-fstack-usage` measures 112 B at `compareTargetSessionsInto`, 1,088 B
at `buildSide`, and 496 B at the calling `TargetsController::loadBindings`.
Removing the duplicate Wi-Fi-menu PCAP route and adding the public persistent
Record visit route leaves static RAM unchanged and reduces linked flash by
1,360 B versus the failed 0.146 precursor. Firmware/factory/ELF/map SHA-256 are
`57b5fea451ed957a68c67f98a2d7964dfcf64007261d3bc580f8ba71b6808164`/
`2716812e80c6a728b85c813f911aa9a6c25ce173eb4fec482bb61bf041441b31`/
`f7a87222d5720109b5149623b95f6a7c4f6070a1dedb66de163f9768f9e89aaf`/
`9873506a75583169c08de1ddd9ac3f8c401de6d0f33f51e4cf5048c15626cf9d`.
This is host/build evidence pending the focused stack-canary regression.

Targets storage-order correction `RB-M148`: production
`0.148.0-targets-storage-order` uses 3,107,844 B linked flash, 211,296 B
static RAM and 3,108,352/3,173,888 B app/factory images. Dedicated DIRAM and
IRAM remain 294,476/341,760 B and 16,384/16,384 B. Firmware/factory/ELF/map
SHA-256 are
`6847673339df14538ddce4eb57f044088df825a20645f06f273e765187de066a`/
`65b0711a5940a9a863870efe7c5b37578f9af89728c52ed96873c24051096222`/
`57785567646cb45a2c885fbd71ca365b05e08084c34f56e4189ec4b1875f252f`/
`393cffd5859ed61845192464484a031f37e3e49874e3f13efa7961f1572d7397`.
The physical 0.147 precursor first proved the stack correction, then failed
read-only mount after workspace allocation; that distinct result is retained
fail-closed in
[E-HIL-165](../../tests/hil/evidence/board-01-targets-readonly-mount-failure-0.147.json).
The 0.148 path now recovers the exact-CID Session pair and closes FAT/SPI before
allocating the unchanged 22,544 B Targets workspace. This is host/build
evidence pending the gated short physical mount regression.

Targets in-place reset correction `RB-M149`: production
`0.149.0-targets-inplace-reset` uses 3,107,472 B linked flash, 211,296 B
static RAM and 3,107,968/3,173,504 B app/factory images. Dedicated DIRAM and
IRAM remain 294,476/341,760 B and 16,384/16,384 B. Firmware/factory/ELF/map
SHA-256 are
`743f31614df8891667293fdf755c7e53b9b4fc6ce105bc48d8a84a76d1e9c653`/
`9eeca0ecd29c7fdefe2315428f2fd3f01d5f232829af5926250d9a4aab0e9a37`/
`3293c8328bf946843c0035df7516fa47b8363d207acface51416967d51be62e9`/
`8fef982fadc2253d7a64ae01d272965d8bd29c701654d95b128c552f8c202051`.
Exact linked disassembly proves stack frames of 256 B for controller reset,
416 B for load bindings, 32 B for in-place result reset, 80 B for comparison
and 1,104 B for the deepest evidence builder. Both physical runners perform
this ELF check before flashing. The source contract rejects aggregate reset of
the 7,736 B result. Exact 0.149 physical acceptance then preserves
97,488/97,488 B before/after the short workspace and 96,452/96,452 B before/after
the full-delta workspace; both finish with lease zero in `E-HIL-167`.

Targets row-evidence checkpoint `RB-M150`: production
`0.150.0-targets-evidence` uses 3,112,664 B linked flash, unchanged 211,296 B
static RAM and 3,113,168/3,178,704 B app/factory images. This is +5,192 B linked
flash and +5,200/+5,200 B images versus 0.149, with zero static-RAM growth, for
class/signal order, selectable comparison rows, exact evidence detail, UTF-8-safe
pixel fitting and list-band incremental cleanup. Firmware/factory/ELF/map SHA-256
are
`bbb200a5a9ca4b8c1cd60dcdd665ec64eea70ecb2a4d0244ff642df240268e65`/
`37da3aaf7fe3a7101ab772e29020e901e619990154cbba40016edd8ec9b53dce`/
`e91cad765c55c08dc317e4099e173423a18af4aeba323f824b1759e3b8caae56`/
`5599e1d0835f81458d1647b31ed3a40d0fe5e67d55bab7d47f95a50a0516ae9c`.
Linked disassembly additionally bounds comparison-side loading at 272 B,
row ordering at 32 B and row comparison at 480 B; the prior 256/416/32/80/1,104 B
frames remain within their gates. Exact one-flash physical acceptance keeps the
22,544 B workspace lifecycle-owned, preserves 97,488/97,488 B before/after release
and ends at lease zero in `E-HIL-168`.

Targets Favorite checkpoint `RB-M151`: exact production
`0.151.2-targets-favorite-compact` uses 3,128,500 B linked flash, 211,512 B
static RAM and 3,129,008/3,194,544 B app/factory images. This is +15,836 B
linked flash, +216 B static RAM and +15,840/+15,840 B images versus 0.150 for
the Actions view, typed mutation service, schema-v3 catalog persistence and an
8 s supervised storage worker. Dedicated DIRAM is 294,692/341,760 B (86.23%,
47,068 B remaining); dedicated IRAM remains 16,384/16,384 B. The existing
22,544 B foreground Targets workspace remains lifecycle-owned. The mutation
allocates a separate 16,384 B catalog-only workspace before FAT mount; on the
real no-PSRAM board it sees 76,152 B free and a 34,804 B largest block, then
returns heap to 97,012 B after exit. Exact HIL records 148 µs UI acknowledgement,
2,689,541 µs worker time, 1,688 logical bytes, three writes plus three file and
three directory syncs, generation 1→2 and cold reopen. Firmware/ELF/map SHA-256
are `62a300adeb76514719a93de58757a78537a14766243140024920ebcd01d9dfee`/
`bab922a10e4dd6d1ddf0215f0ec9cb97c85379da37cdebe61941884378ada0e5`/
`7a7c598338633c0e6dae8ac7736be35021e6ecf6df36271e0510879583744c49`.
Two preceding 32 KiB allocation attempts fail before any write and are retained
with the accepted run in `E-HIL-169`.

Targets Name checkpoint `RB-M152`: exact production
`0.152.0-targets-name-edit` uses 3,131,792 B linked flash, 211,624 B static RAM
and 3,132,288/3,197,824 B app/factory images. This is +3,292 B linked flash,
+112 B static RAM and +3,280/+3,280 B images versus 0.151.2 for the bounded
name editor, its touch/key rows, strings and state probe. Dedicated DIRAM is
294,804/341,760 B (86.26%, 46,956 B remaining); dedicated IRAM remains
16,384/16,384 B. Both the 22,544 B foreground Targets workspace and separate
16,384 B catalog-only mutation workspace retain their existing lifecycle.
Exact HIL sees 75,992 B free and a 34,804 B largest block before mount, returns
heap from 85,072 B to 96,852 B after release, and records 155 µs UI
acknowledgement, 2,824,907 µs worker time, 1,689 logical bytes, three writes,
three file syncs and three directory syncs. Generation advances exactly 2→3
and physical cold reopen preserves name bytes `41` on the same Target ID.
Firmware/ELF/map SHA-256 are
`0599cb880921ec5cb11d39a681e64a324acc84f048f7dedfacae4ff200703506`/
`075a137a5b0cbe0dba1428e30f9fc223e59c940da87d3ca971406ea5f53941dd`/
`c52778fcfd8619a5847de5fb04ceddfeeccb5fcd1ff546a75a00792f4817198f`.
The exact one-flash delta and five reviewed TFT states are retained in
`E-HIL-170`; the cadence advances to 7/15 without a full physical matrix.

Targets Tags checkpoint `RB-M153`: exact production
`0.153.0-targets-tags-edit` uses 3,135,372 B linked flash, 211,624 B static RAM
and 3,135,872/3,201,408 B app/factory images. This is +3,580 B linked flash,
zero static RAM and +3,584/+3,584 B images versus 0.152 for the bounded tag
list/editor, add/remove Actions, strings, state probe and delta runner. Dedicated
DIRAM remains 294,804/341,760 B (86.26%, 46,956 B remaining); dedicated IRAM
remains 16,384/16,384 B. The 22,544 B foreground Targets workspace and separate
16,384 B catalog-only mutation workspace retain their existing lifecycle; the
state probe reuses the existing static diagnostic JSON buffer rather than adding
a loop-stack workspace. Exact HIL sees 75,992 B free and a 34,804 B largest block
before both mounts, returns heap from 85,072 B to 96,852 B, and records UI/worker
times of 158/2,914,830 µs for add and 141/2,918,739 µs for remove. Both mutations
use three writes, three file syncs and three directory syncs; generations advance
3→4→5, with a physical cold reopen after each transition. Firmware/ELF/map
SHA-256 are
`b9a49fe887baf595da01ea798eb1efa8dada57c5ac20af090f467fcb7b688651`/
`49d9c7cbb058158bda4ef19c88e6cfbf56c05f38b4a055e616841cb4091a0d56`/
`0cdaa2ec9f4874991d5c9738f876f7f87fe6e4f96064dd42f3c0685273a3adde`.
The one-flash delta and seven reviewed TFT states are retained in `E-HIL-171`;
the cadence advances to 8/15 without a full physical matrix.

Targets Notes checkpoint `RB-M154`: exact production
`0.154.0-targets-notes-edit` uses 3,138,180 B linked flash, 211,848 B static
RAM and 3,138,688/3,204,224 B app/factory images. This is +2,808 B linked
flash, +224 B static RAM and +2,816/+2,816 B images versus 0.153 for the
fourth Actions row, bounded notes editor, typed set/clear path, strings, state
probe and delta runner. Dedicated DIRAM is 295,028/341,760 B (86.33%, 46,732 B
remaining); dedicated IRAM remains 16,384/16,384 B. The current foreground
Targets allocation is 23,152 B: 19,008 B of Target/view state plus the 4,144 B
controller including its bounded editors. The separate catalog-only mutation
workspace remains 16,384 B; only a 24-byte notes prefix is hex-encoded in the
existing static diagnostic JSON buffer. Exact HIL sees 75,656 B free and a
34,804 B largest block before both mounts, returns heap from 84,736 B to
96,516 B, and records UI/worker times of 153/2,942,650 µs for set and
153/2,964,667 µs for clear. Both mutations use three writes, three file syncs
and three directory syncs; generations advance 5→6→7, with a physical cold
reopen after each transition. Firmware/ELF/map SHA-256 are
`f2d151dcfc955260a4cd0bee67de1887a46af9bab53b18477bb6633ae99dd095`/
`9eaf3896cd681932f397f87cdb4cc07a087b9ef6914f2693c485bc40330a6ebd`/
`4888aa7c2b1ef182121364a2e72e1e1f2a19eee769f4820613ac377574309ed7`.
The one-flash delta and seven reviewed TFT states are retained in `E-HIL-172`;
the cadence advances to 9/15 without a full physical matrix.

Targets Correlation checkpoint `RB-M155`: exact production
`0.155.7-targets-shared-codec` uses 3,157,569 B linked flash, 214,165 B static
RAM and 3,135,296/3,200,832 B app/factory images. Dedicated DIRAM is
297,365/341,760 B (87.01%, 44,395 B remaining). The 24,800 B
`TargetsStoreCodecWorkspace` union replaces the former permanent 22,824 B
Session codec workspace, so full Target graph/history persistence costs only
1,976 B additional permanent RAM rather than a second simultaneous allocation.
It switches lifetime with placement construction only after writable FAT mount
and restores the Session codec before releasing the worker. Linked stack
preflight records 416 B for `CorrelationService::propose`, 816 B for
`buildSessionCorrelationReview`, 432 B for `TargetsController::loadBindings`
and 1,104 B for `buildSide`. The adjacent exact mutation regression succeeds at
61,468 B free/29,684 B largest pre-mount heap, writes 2,079 logical bytes with
three writes, three file syncs and three directory syncs, and completes in
3,320,152 µs after a 212 µs UI callback. Exact Accept then advances state 8→9,
decision count 0→1 and Target revision 3→4; a separate zero-flash physical reset
reopens the same state with source identities invariant at 69. Firmware/ELF/map
SHA-256 are
`57cd9a4b2f84fbdd2ce7421f902497b1b57ea0a441adf64c20a6f37df93cdf2e`/
`47f483e9a65ede473fa4c9b5a3541267fdf6ea6e04dd9fb66efe29e6772cb89a`/
`17cdfbbfbe042a57c5b50eb31991015ca5a9b93ea72c49626c49132fe0020627`.
Six reviewed TFT states and the two zero-write rejected precursors are retained
in `E-HIL-173`; cadence advances to 10/15 without a full physical matrix.

Targets Reject rebuild checkpoint `RB-M156`: exact production
`0.156.0-targets-reject-rebuild` uses 214,168 B static RAM, 3,135,096 B of the
4,194,304 B app partition and a 3,135,600 B firmware image. The mutation worker
no longer duplicates the full 11,272 B catalog plus 11,272 B decision log while
its just-exited 8 KiB FreeRTOS stack awaits idle-task cleanup: after the atomic
write and verified reopen, runtime adopts those two worker allocations in place.
At the hard catalog bound 16/16 the physical Reject succeeds with 69,632 B free
before mutation mount, 60,552/32,756 B free/largest before the write, and fully
releases to the measured post-reset 94,108 B terminal heap. UI/worker times are
231/3,960,944 µs; 2,878 logical bytes use three writes, three file syncs and
three directory syncs. Target state advances 10→11 and the decision log 2→3,
while Target revision 5, visible ownership count 4 and catalog count 16 remain
unchanged. Firmware/ELF/map SHA-256 are
`68c809d0a529c76b629c2723c5f918c5288413fe7791d68e98b67dcab74c98b9`/
`e0bffd74505ed266cb6a48d9646fdf47c0290b462c9fb5234b5a4b010c8a50a7`/
`37e6fa1e70d3fe210324b13b3deb302741ec29ff36a2aff8b78a66c47ee50750`.
Seven reviewed TFT states and the fail-closed duplicate-rebuild precursor are
retained in `E-HIL-174`; cadence advances to 11/15 without a full matrix.

Targets load-memory checkpoint `RB-M157`: exact production
`0.160.0-targets-load-memory` uses 214,272 B static RAM, 3,147,108 B of the
4,194,304 B app partition and a 3,147,616 B firmware image. The retained
24 KiB target-state wire workspace now overlaps only the final 11,272 B
catalog, 11,272 B decision log and 11,528 B merge history; it is deleted before
the 7,736 B comparison, 2,704 B proposals and 4,240 B controller/runtime phase.
Under the exact post-Survey boundary that failed in 0.159, foreground load starts
with 67,436 B free, completes with 40,496 B free and releases to 93,040 B. The
complete persistence call chain is production-ELF-gated; `loadTargetsProduct`
uses 784 B and the nested decode frames use 32…752 B. Firmware/ELF/map SHA-256
are `a54d1509c01b1e6d77afed25e5cac74eb8d290221942391b45f65b44a50633cd`/
`af75ba520082f1491bee06dd741e77d2d17613e8edb1324d5ad58ff7c98d87d9`/
`5cf29818ec00b96e6d2e04d590b193d592d86dde55c7bda39fc1881b5d7455d8`.
Three reviewed TFT states and the exact no-flash/no-scan regression are retained
in `E-HIL-175`; cadence advances to 12/15 without a full matrix.

Targets merge/split checkpoint `RB-M158`: exact production
`0.165.0-targets-fixture-reopen` uses 214,285 B static DRAM, 3,159,796 B linked
flash and 3,160,304/3,225,840 B app/factory images. It adds the bounded fixture
continuity path and complete on-device merge/split interaction without allocating a
second graph: merge/split linked frames are 2,224/1,472 B, replacement helpers are
768/64 B, and both physical reset records retain 8,040 B minimum worker stack. The
isolated two-Target fixture opens with 67,896 B free, releases to 93,500 B and keeps
lease 13 only while Targets owns UI+Storage+RadioSPI. Two atomic mutations each use
three writes, three file syncs and three directory syncs. Firmware/ELF/map SHA-256
are `40af5486e8525998e86aa3c864e0cb0e21e3aace0d3dc40c8dd4eb1923f01d4b`/
`20968cb44e847c7e3b9338c462991b6710a2c23c1654e9b3692879c9f91a81ec`/
`7acc6be8c106566de2d877acae572171e790983a421bd226b9c2070a2a7063f1`.
Exact `E-HIL-176` restores the 4 MiB inactive OTA1 and original partition table
byte-for-byte, deletes private backups after verification, reopens product generation
161 read-only and ends Home/none/lease 0. Cadence advances to 13/15 without treating
the disposable fixture or unavailable PSRAM as product capacity.

Companion-contract checkpoint `RB-M159`: exact production
`0.166.0-companion-contract` at source
`d34135677e984b710ef061ca6886d7f08cd264be` uses 214,288 B static RAM,
3,159,808 B linked flash and 3,160,304/3,225,840 B app/factory images. This is
+3 B static RAM, +12 B linked flash and +0/+0 B images versus exact 0.165; dedicated
DIRAM is 297,504/341,760 B (44,256 B remaining) and dedicated IRAM remains
16,384/16,384 B. `CompanionConnectRequest` and `CompanionConnection` are each
compile-time bounded to at most 48 B. Parse frames are at most 512 B; response staging
uses 513 B only on the invoking stack and publishes no partial bytes. The protocol
translation unit is compiled and native-tested but is not yet referenced by product
runtime, so linker GC keeps the app/factory length unchanged; this budget does not
claim a running USB adapter. Firmware/factory/ELF/map/partitions SHA-256 are
`200bf8f5c04f5815821503748aac549aadc422eb6268b3c700356fd3227cd9af`/
`3f3729e6a71d539bb38d981213b895f0494e579bbb90cfd7fcb5cc8f00bd61c9`/
`c86a2b60a9264f456b8d6d3f07c5e33b437f3f8ffec247de8f47c0465e00e6a7`/
`e7416f269ad17c44324e9d0225fdfe23d7f4e82a20ea21795890538b18a14622`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
No physical cadence delta is consumed.

Companion-USB read checkpoint `RB-M160`: exact production
`0.170.0-companion-usb-rx` at source
`b58fbc054522cecfca5dd4afcd6ea61098cb05c0` uses 214,664 B static RAM,
3,172,080 B linked flash and 3,172,576/3,238,112 B app/factory images. This is
+376 B static RAM and +12,272/+12,272/+12,272 B linked/app/factory versus exact
0.166. The native adapter owns one 513-byte command/response workspace, keeps the
protocol frame bound at 512 bytes and configures a 576-byte hardware CDC RX queue;
the latter is required because the valid compare request exceeded the core's default
256-byte queue before its newline arrived. Physical Targets opens with 92,972 B free
heap before and after release; the minimum sampled free heap is 15,008 B during the
bounded load. Exact firmware/factory/ELF/map/partitions SHA-256 are
`6275e94fd34cf28018cb761dc877717a668e2fedb8b5f4d9de6a213dfe0583ad`/
`8f0a7a1696069225a96984480e88d66f9beacb7530399e28291e8ffde1b66528`/
`6c4da4273bfa0d11fc5b022125a320f61f45342ac34cc0ac870a3178fc0832cf`/
`c18e76d32054cb0be139be73f3b55d085f55179858ae828dad8c68950b48adef`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
`E-HIL-177` accepts the exact 512-byte boundary, full read pagination, invariant
released heap and zero storage writes, TX, drops or leaked lease. Cadence advances to
14/15; the next accepted physical delta triggers the established full-matrix gate.

Per-antenna LED and cadence-full checkpoint `RB-M161`: exact production
`0.171.0-antenna-status-leds` at source
`c2413c9e31b89efd646a0ca15d2eb2b574d90fe5` uses 214,696 B static RAM,
3,175,040 B linked flash and 3,175,536/3,241,072 B app/factory images. This is
+32 B static RAM and +2,960/+2,960/+2,960 B linked/app/factory versus exact 0.170.
The fixed four-pixel GPIO1 controller adds no frame buffer, heap allocation or timing
loop: it writes only when receiver state or the persisted raw 0/2/3/5/8/12 preference
changes. Exact firmware/factory/ELF/map/partitions SHA-256 are
`77d14d9ac10f64cb60fb97f2f3b6b3986d2cdac71085b454d6d25267794e0784`/
`04bb4a4fb78cd4de7e12e5a2c4b43311e8e1af097c8e5181173a0bc08500a0fe`/
`e5189daa424da4e2ca04e5e94390f19e9ef3d483c894b10a62c8da9da08d247c`/
`04e897a24e7bb68e1933bb95d19b9c30a546ae56a8a598f9138256ad9ac1a8b4`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
The periodic physical matrix returns heap total/free to 164,108/91,068 B after Home,
RF, Targets and companion, preserves generation 161/59 observations, and adds zero
flashes beyond the one already spent by the LED delta. `E-HIL-178` consumes delta
15/15; `E-HIL-179` completes the immediately required full checkpoint and resets the
cadence anchor to 0/15.

Companion Target-mutation checkpoint `RB-M162`: exact production
`0.172.0-companion-target-mutate` at firmware source
`6ec3a198562c2cffc998b18bbd5e0738dcae3428` uses 214,992 B static RAM,
3,183,044 B linked flash and 3,183,200/3,248,736 B app/factory images. This is
+296 B static RAM, +8,004 B linked flash and +7,664/+7,664 B images versus exact
0.171. The bounded mutation adapter adds no second catalog or storage path: its fixed
preview/status record carries a nonzero 128-bit token, exact optimistic revision and
one pending value, then delegates confirmation to the already supervised Target worker.
The physical Favorite round trip publishes two generations; every commit records three
writes, three file syncs and three directory syncs. Cold reset reopens Target-state
generation 17 and revision 12 with the original false value. Heap total/free returns to
163,812/91,068 B; the post-reset sampled minimum is 17,344 B after the full bounded
Targets load. Exact firmware/factory/ELF/map/partitions SHA-256 are
`7038ac9bd5995cea7b1dd203342e38514ced0b5b678fb625ef506c093b104e1c`/
`edf50e23cf071428c29c3031a1ecee7510e605bdd6c96aa0d9f9a4f0cb1f6658`/
`36ae2320517acf5625904aa5989d9253cce53c895ca6453ece39f81864df8da7`/
`8abb1b91b2273838171604ac427bedb22a16144cd23f3d483d249a4e1d926210`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
`E-HIL-180` reuses the one exact installation, preserves both rejected harness
precursors and accepts reconnect-aware cold reopen with zero TX, input drops, port
discovery, Cardputer opens or leaked lease. Verification source
`48d296537a8eb358663420918b19151e2aa19c09` changes host reset transport only. Cadence
advances to 1/15.

Local Web presentation checkpoint `RB-M163`: exact production
`0.173.0-companion-local-web` at source
`9ae7ee5a6013f219cb0cdf406ef5cf1ce57934e3` uses 214,992 B static RAM,
3,183,140 B linked flash and 3,183,296/3,248,832 B app/factory images. This is zero
static-RAM growth and +96/+96/+96 B linked/app/factory versus exact 0.172. The Web
translation unit and its self-contained page are compiled and native-tested but not
yet referenced by product runtime, so linker GC removes the presentation payload; the
remaining delta is build identity. Its request view is compile-time bounded to 32 B,
the shared body remains at most 512 B, transport errors stage at most 192 B and the
offline page is host-gated below 16 KiB. Exact firmware/factory/ELF/map/partitions
SHA-256 are
`392d7e34f5625dee1762b28be6d75c164376b882bbd75f0f746ef2d891afbc78`/
`187b0a17c3072312e3f3ca56f380fcd1eced78c050a867ed32885a0ecbdb4bd2`/
`a45bc9fe70622a5d910902606609428a70a28fc555d19f53a0e8c5fdd53d1652`/
`086cf6da062bf2b6c23807ed3f19377669e47138e58e72468d6f04ec5c65d330`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
Two consecutive builds from the workspace-local PlatformIO core produce those exact
hashes while remaining isolated from unrelated projects. No physical cadence delta is
consumed; runtime listener/connection memory is not yet admitted or claimed.

Physical local-Web lifecycle checkpoint `RB-M164`: exact production
`0.181.0-companion-web-deferred-worker-restore` at source
`6e0f2be76240e38d12805cfd654a7d70c61ae3d8` uses 222,800 B static RAM,
3,359,608 B linked flash and 3,360,112/3,425,648 B app/factory images. Versus exact
0.173 this is +7,808 B static RAM, +176,468 B linked flash and +176,816/+176,816 B
images because the ESP-IDF Wi-Fi/AP and HTTP runtime are now reachable instead of
linker-collected. The portable board still has zero usable PSRAM. Ready Targets has
32,660 B free; releasing its heavy foreground objects raises this to 39,924 B and
releasing the idle Survey worker/queues raises it to 60,788 B. Immediately before
`esp_wifi_start`, free/largest heap is 54,764/23,540 B and after start it is 16,868 B.
Stop returns 53,424 B while Targets is restored and the Survey worker remains deferred;
leaving Targets restores that worker, and the final boot metric is 75,972 B free with
156,004 B total and 14,088 B sampled minimum. Admission is fixed at one client, two
static RX buffers, one dynamic RX, one dynamic TX, one management buffer, six short
management buffers, one cached TX buffer, 600 s idle and 1,800 s absolute lifetime.
Exact firmware/factory/ELF/map/built-partitions SHA-256 are
`7491f450026c864f228df3164155afd1c388d1faa0b8a60bf9a9ef652933cd9d`/
`b1a391215039621da8f7acc3d8cba5311d3d19bae10100b8ead1748d5ab98abb3`/
`eb42e6f9002a708329cb2498b0b37dc7be4d26f74bd40676e331ca599a56c31e`/
`585c0b9ec83193e1d8d239119359a934e111b1b3d7ce15b75a2f499004f92c84`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
Installed partition preflight independently matches `339bda68…ba2`; no partition
flash occurs. `E-HIL-181` accepts lifecycle and cleanup only, advances cadence to 2/15
and explicitly leaves actual HTTP traffic for the next physical gate.

Pending HTTP-parity checkpoint `RB-M165`: production candidate
`0.182.0-companion-web-http-parity` uses 222,816 B static RAM, 3,360,828 B linked
flash and 3,361,328/3,426,864 B app/factory images. Versus exact 0.181 this is
+16 B static RAM, +1,220 B linked flash and +1,216/+1,216 B images. The firmware
delta is one 16-byte one-shot HIL entropy buffer plus exact parse/scrub/scope guards;
normal product starts retain hardware-RNG credentials. Host-only pagination, native
USB comparison, HTTP and macOS Wi-Fi restoration state live outside the firmware
budget. Exact firmware/factory/ELF/map/built-partitions SHA-256 are
`b7a1eea19c73c2d4fbd2be6487564b5a92e0e5cabff12bbe4ac92f6618692c5c`/
`bee589ee217579f3371c1ea2417ed78298ee0b716b2adfcb79e3e8baf5ad8a69`/
`e7452bf96285200b315b27e1532e8607cf1edfaa6c72e985a1969f831ff1bbee`/
`a2f8eb2aa6e5a3e3ac72cb894cf3be18fcbbb94a4f802aa13d12ab2edbbb95d2`/
`325d90a7000bdb14af736b3fdb08cfa17406889abf8a135c4cfe00cd33f7abb3`.
This is host/build evidence only: no board was flashed, no host Wi-Fi state changed,
runtime heap is not re-claimed and physical cadence remains 2/15.

Offline companion checkpoint `RB-M166`: exact installed
`0.195.0-companion-web-gzip-index` uses 223,112 B static RAM, 3,359,896 B linked
flash and a 3,360,400 B app image; the no-flash USB-only gate adds no firmware
memory. The host-owned canonical snapshot is 11,521 B and does not consume device
RAM or storage. After a clean reset, Targets/export starts and finishes with 82,892 B
free heap and releases back to the same value. A retained precursor began from only
60,584 B after an earlier Local Web run and failed the read-only mount with
`ESP_ERR_NO_MEM` (257); reset restored 82,892 B and immediate Targets readiness.
This records the then-open firmware lifecycle/reclamation defect, not an accepted
lower memory budget; `RB-M167` below closes it. Exact `E-HIL-182` accepts only deterministic offline USB snapshot/search,
advances cadence to 3/15 and proves zero network-tool or active-Mac-Wi-Fi use.

Post-Web continuity checkpoint `RB-M167`: exact
`0.196.2-companion-post-web-shared-scratch` uses 223,112 B static RAM,
3,360,064 B linked flash and a 3,360,560 B app image: +0 B static RAM,
+168 B linked flash and +160 B app versus exact 0.195. Session wire codec
(22,856 B), Target wire codec (24,808 B) and Target admission scratch
(11,272 B) are mutually exclusive and reuse one existing static union. The pinned
ESP-IDF cannot deinitialize `esp_netif`, so its network core is an explicit
process-lifetime allocation rather than falsely reported reclaimed heap. After Web,
suspending the idle Survey worker raises free heap to 96,624 B before Targets;
releasing Targets and restoring the worker ends at 75,760 B versus the 82,892 B
clean-boot start. This accepted difference is the retained network core, while the AP,
server, authorization, credential and leases are gone. Exact `E-HIL-183` starts/stops
the device SoftAP with zero clients, reopens 16 Targets and 7 comparison items,
reproduces the accepted 11,521-byte snapshot, ends Home/none/lease 0 and advances
cadence to 4/15. Fail-closed 0.196/0.196.1 preserve the duplicate-codec and
dynamic-scratch allocation boundaries. No host network tool or active Mac Wi-Fi is
used.

Bounded-BLE correction `RB-M168`: rejected exact 0.207 uses 225,680 B static RAM
and reaches interactive ready with only 29,576 B free after starting NimBLE at boot.
Independent read-only identity proves the 62,534,975,488-byte enrolled SD and exact
CID, while FAT mount returns `ESP_ERR_NO_MEM` (257). This is not missing media and
is not an accepted lower heap budget. Candidate `1.0.0-dev.208` uses 225,688 B static
RAM, 3,318,064 B linked flash and 3,318,224/3,383,760 B app/factory: +8 B static RAM
while moving the same required NimBLE allocation out of boot/storage lifetimes. The
host must stop, exit and deinitialize before commit FAT can mount; physical free-heap
recovery remains the next delta gate. Firmware/app hashes are
`1b72d9cc05353ba5f36b815a21af1e5d91224ccae451174508915dbb8858380f`/
`598dc7e8de07ac2dd8509a7e3e1d2fac154de98c20b27241cb449cd174e1fb09`.

Disjoint-radio correction `RB-M169`: physically rejected exact
`1.0.0-dev.208` boots with 153,116 B free heap, 80,316 B largest block and
66,632 B minimum, but keeps NimBLE resident while Wi-Fi attempts initialization.
Wi-Fi therefore returns `ESP_ERR_NO_MEM` (257) with zero completed Wi-Fi cycles,
while BLE completes six windows and publishes 205 accepted reports. The bounded
timeline retains 64 and drops 171 reports by declared queue policy; these are not
driver or storage drops. The degraded run does not prove terminal commit and later
latches `runtime_watchdog` Safe Mode with owner none, lease zero and outputs
quiesced. Candidate `1.0.0-dev.209` makes each radio lifecycle disjoint and uses
225,688 B static RAM, 3,317,692 B linked flash and 3,318,192/3,383,728 B
app/factory. Firmware/factory/ELF/map SHA-256 are
`63f55328d23082943945659fb63d55a771d388b427f5eca29dcecd2178aa3bab`/
`4ed3bdd0cb6f1b4f8990dd89406bc0147b06b27d373f4b25b9fde8fefdbd51db`/
`38d3cf0242707a13407c3123a207ab0c8e942242336ec396b31ccfc89083d868`/
`8a8e616323c176c702939813f35f3804a0ae67105f7ced4376f25c1ff51a4198`.
Exact `E-HIL-188` physically accepts this budget: boot heap is invariant at
153,116/80,316/66,632 B before and after, Wi-Fi accepts 12 and BLE 35 observations
with zero errors/drops, generation 162→163 commits 3,801 B, cold reopen/export
recovers all 47 observations and final state is Home/none/lease 0 with safety armed.
The first exact-flash run and accepted no-flash rerun form one one-flash lineage;
cadence advances to 5/15.

Integrated-demo acceptance `E-HIL-189` reuses that exact installed candidate and
the already accepted no-flash Survey pair, so it adds zero application flashes and
no RAM/linked-flash/image-size delta. Targets opens every one of five comparison
evidence views and releases heap invariant at 80,316→80,316 B. The 11,882-byte
canonical snapshot is host-side output containing two Sessions, 16 Targets and five
comparisons; it does not consume firmware storage budget or authorize a device write.
Because this is selective reuse of the same accepted candidate rather than a new
delta, cadence remains 5/15.

Airspace Guard foundation `RB-M170`: exact `1.0.0-dev.210` adds only fixed stack/
caller-owned detector state and does not add a resident task, radio owner or static
buffer. Static RAM therefore remains 225,688 B; linked flash is 3,317,732 B and
app/factory sizes are 3,318,240/3,383,776 B. Firmware/factory/ELF SHA-256 are
`835beabb6f47c5dcb51ceb3524a0a47a0d21596132f83230169b682863dd58c6`/
`fb52489d182af4c2111a8eafb1e25b2aa0a54cddf73befa39ac9e201f48c897d`/
`44d1106b24dc5e17d09ca442e1df3cb67e9dbcced1e7c2f2cd288a7afd97c8a4`.
This is source/build evidence only; no physical heap budget or HIL cadence change is
claimed.

Airspace Guard workflow `RB-M171`: exact `1.0.0-dev.211` adds a caller-owned
controller over the bounded report. Because no production runtime owns it yet, link
garbage collection preserves the same 225,688 B static RAM, 3,317,732 B linked flash
and 3,318,240/3,383,776 B app/factory sizes. Firmware/factory/ELF SHA-256 are
`8b8953c54f8da2fa6564c3f093c26803775946d575ed9f8a0d979e069b522cdf`/
`8ace219821ac93fbcde5e5c158c89df0d49085e2bfae39f47669d1f9324cb34f`/
`fd84dac3a3b5e40e19cf5c0532f3306336d73c082841565d42b3bfa1ab28c447`.
Live wiring must remeasure the controller/report lifetime rather than inheriting this
zero-growth source/build result.

Airspace Guard presentation `RB-M172`: exact `1.0.0-dev.212` adds 27 bounded EN/RU
catalog entries and caller-owned four-row presentation state. Static RAM remains
225,688 B; linked flash is 3,319,744 B and app/factory sizes are
3,319,904/3,385,440 B: +2,012 B linked flash and +1,664/+1,664 B images versus
dev.211, entirely within the source/build presentation delta. Firmware/factory/ELF
SHA-256 are
`300c8b748d7640bfa21cc54fc8cefd6164d980514f4ea433050e3052dfefbe56`/
`565494baab59a5004e9951d49efa84bd0ed7d00c553f38b8383a10cf1ef893fa`/
`8054fc7b82242721948379e53a5f2d725b8ea0241e3c892153373e10c7435dbc`.
The app/factory/ELF sizes are 3,319,904/3,385,440/22,332,172 B. Live capture and
TFT wiring must still remeasure foreground/report lifetime; zero resident-RAM growth
here is not a physical runtime budget claim.

Airspace Guard TFT integration `RB-M173`: exact `1.0.0-dev.213` gives the production
runtime one bounded controller/report instance and links the Navigator/TFT adapter.
Static RAM is 227,696 B and linked flash is 3,326,584 B: +2,008 B RAM and +6,840 B
linked flash versus dev.212. App/factory/ELF sizes are
3,326,752/3,392,288/22,385,524 B. Firmware/factory/ELF SHA-256 are
`8e01268b7c640bee4a9bf36132947b50b74327346a0dab29e610f4737a45b805`/
`6bb1ab8745c4641a5ff7cdf75b170e4882452aa76405dec3fe2dd1a997c53a7d`/
`a42ac823d58a5fad3eab452887089270c649281e545b23a8747357cfadbef27f`.
No live capture buffer, task or radio owner is added; physical heap remains
unmeasured until the live adapter and one delta HIL are ready.

Airspace Guard bounded live capture `RB-M174`: exact `1.0.0-dev.214` reuses the one
resident `BoardWifiPassiveCapture`, its fixed 16-frame buffer and the existing Wi-Fi
driver lifecycle; no second capture buffer or task is introduced. Added monitor/report
state raises static RAM by 64 B to 227,760 B. Linked flash is 3,330,584 B (+4,000 B);
app/factory/ELF sizes are 3,331,088/3,396,624/22,410,600 B
(+4,336/+4,336/+25,076 B). Firmware/factory/ELF SHA-256 are
`cc97e4ef5236105df17dc8a52c14e9bf72b08ebe28dc6e26afc27ce8cedc53ba`/
`91bff6744cf1c32cc2b0942eb909e02dd85d0ee6685053b5ce489b462ee195e5`/
`6e34eafe189f37cccb1c54abc5c35c32a103e3c3af85df0c7750a4af83957e1f`.
This is source/build evidence; live heap recovery and driver cleanup remain a physical
delta measurement rather than an inferred budget claim.

Airspace Guard Wi-Fi identity detector `RB-M175`: exact `1.0.0-dev.215` extends the
existing bounded report and EN/RU catalog without a task, radio owner or second
capture buffer. Static RAM is 228,080 B (+320 B) and linked flash is 3,334,152 B
(+3,568 B). App/factory/ELF sizes are
3,334,656/3,400,192/22,447,288 B (+3,568/+3,568/+36,688 B).
Firmware/factory/ELF SHA-256 are
`f0363d45d50603a1cbf2881a85b78d6eb6e5bcf61f25791b6801548711d07b5f`/
`7b8d1126502341f14e7cd01ade8b07e80766ce464363f25d31b19030c4aa0e4c`/
`f70492ea627c4499d5b217e52063e6737058c395afa067423c2630da1427412f`.
The optimized host compiler reports 2,640 B static stack use for the complete
detector call after disconnect and identity scratch lifetimes were separated and
the identity pass was changed to bounded rereads. This is a review aid rather than
Xtensa HIL proof. At this checkpoint the identity detector is disabled on its
incomplete live-retention path, so this build makes no new live-heap or physical-radio
claim.

Airspace Guard bounded live identity retention `RB-M176`: exact
`1.0.0-dev.216` reuses the same 16-frame capture and adds only eight fixed exact
identity keys; there is still no second frame buffer, task or radio owner. Static RAM
is 228,432 B (+352 B) and linked flash is 3,335,404 B (+1,252 B).
App/factory/ELF sizes are 3,335,904/3,401,440/22,429,812 B
(+1,248/+1,248/−17,476 B). Firmware/factory/ELF SHA-256 are
`2c9eecfef8f65067f5e1104189a6de1d8f34ce1c7365b926a5cfd58dc751d081`/
`abb1cfd2aca3d48fb647b518535082cbd7a89476b3b82c36284278846ad9e276`/
`49eb21f5c3be4e15bd3a4512bb5cf8025aea7624d4fa3bd0e5251c4084401813`.
The optimized host stack report is 2,592 B for `inspectWifi`, 176 B for identity
decode and 144 B for the ingress key helper. Live heap/cleanup remains unclaimed
until physical HIL; incomplete identity retention disables the detector and is
reported as source loss rather than a clear result.

Airspace Guard rapid identity-churn detector `RB-M177`: exact
`1.0.0-dev.217` reuses the complete bounded identity evidence and the existing
report/UI path; it adds no task, radio owner, second capture buffer or static-RAM
allocation. Static RAM remains 228,432 B and linked flash is 3,336,748 B
(+1,344 B). App/factory/ELF sizes are
3,337,248/3,402,784/22,471,948 B (+1,344/+1,344/+42,136 B).
Firmware/factory/ELF SHA-256 are
`d89ec463004b1c325af2655bac717bb699fc1da7ba3d15a6bba574f0840bee08`/
`5f19d2112b8ce7ebe61b18d2270ec205daf1ff9a85e1aae178a4643c8f091564`/
`bc9bdba79c75ed9b1c8be84ab2eeefdb105d8a9784d5065b33e55e79bebc0838`.
The optimized host stack report is 2,656 B for `inspectWifi` (+64 B), 176 B for
identity decode and 144 B for the ingress key helper. Live heap and physical-radio
behavior remain unclaimed until HIL; the detector is disabled when identity
retention is incomplete.

Airspace Guard BLE tracker-compatible presence foundation `RB-M178`: exact
`1.0.0-dev.218` adds a bounded normalized-observation detector but no live adapter,
task, radio owner, capture buffer, presentation path or automatic response. Static
RAM remains 228,432 B and linked flash is 3,336,848 B (+100 B). App/factory/ELF
sizes are 3,337,344/3,402,880/22,488,644 B (+96/+96/+16,696 B).
Firmware/factory/ELF SHA-256 are
`bddb74d5a43b7cd565189163321369a130895558b61ee319c8c74591a69cd38b`/
`db3e444fc6c262c0064c6ddcf4c845cb1d1dcee366a21d04b8ab8a5e55cc56f0`/
`7e1bb82c00f233f19a3e10962b6e138aa0774fe23a01b4ea228be71ab3135171`.
The optimized host stack report is 2,320 B for `inspectBle`, below the current
2,416 B `inspectWifi`. This is a review aid, not Xtensa HIL proof; because the live
adapter and product presentation are intentionally absent, no live heap, radio,
TFT or cleanup claim follows.

Airspace Guard channel-free BLE presentation `RB-M179`: exact
`1.0.0-dev.219` adds kind-aware controller validation and ten EN/RU catalog entries,
but no live adapter, task, radio owner or capture buffer. Static RAM remains 228,432 B
and linked flash is 3,337,992 B (+1,144 B). App/factory/ELF sizes are
3,338,496/3,404,032/22,491,624 B (+1,152/+1,152/+2,980 B).
Firmware/factory/ELF SHA-256 are
`2307faece5b5cb9c2061f79bd7acfffdccceecde507149f2053708e6147c523b`/
`7b119e5f3ee5f11b489a4b3205562b3fe3f58e7df19ff59e178400010e88d949`/
`c1211e966c67ff72498a3f9febeb79e1b01b50ba7402cfff2d55a03cecddeb0c`.
No live heap, radio, TFT or cleanup claim follows until bounded BLE retention/handoff
and physical evidence exist.

Airspace Guard bounded BLE retention foundation `RB-M180`: exact
`1.0.0-dev.220` adds one fixed 32-observation retention object and raw-report
accounting, but no new task, stack or radio owner. Product Survey keeps its default
address deduplication; only the future guard request preserves repeated reports.
Static RAM remains 228,432 B and linked flash is 3,338,104 B (+112 B).
App/factory/ELF sizes are 3,338,608/3,404,144/22,504,576 B
(+112/+112/+12,952 B). Firmware/factory/ELF SHA-256 are
`fa864011d49d1db7ccf1f3a4dcb62cd6f24a9ec5eb3bbeebecfe3cb4314406b1`/
`79c2ea1011edfc5dac0e356945d93e7950c0ea982ab97b897539f52b23428617`/
`02c2a0c653990e03bf262c90dd8e46009c9968fa7363d26f570ff487e2128bdc`.
The full tracked host suite and production build pass. Live worker stack/heap,
radio cleanup and TFT behavior remain unclaimed until runtime wiring and HIL.

Airspace Guard supervised BLE runtime handoff `RB-M181`: exact
`1.0.0-dev.221` reuses the existing Product Survey worker task, stack and NimBLE
lifecycle. It adds one fixed 32-observation Airspace Guard workspace and one
single-result queue, not a second task, BLE stack or radio owner. Static RAM is
235,424 B (+6,992 B) and linked flash is 3,352,048 B (+13,944 B). The linker
retains 23,124 B internal DIRAM and reports 71.8% static RAM use. App/factory/ELF
sizes are 3,352,544/3,418,080/22,544,696 B (+13,936/+13,936/+40,120 B).
Firmware/factory/ELF SHA-256 are
`88b0134205b5882c19db3caf7b1494b32de8bd49a1d88a4f90f300a14f202e8e`/
`109b92a2ec01ea48f2cfa0bf6f24c75bc1ddc717997737557c9edf1ffea4cdf2`/
`21d12b39c81812b5fa4d2558a55e2e827381f9636316e8c8371558a5a09f00c7`.
The complete tracked host suite and production build pass. Runtime heap/stack,
radio cleanup and TFT timing remain unclaimed until physical HIL.

Airspace Guard bounded Wi-Fi noise indicator `RB-M182`: exact
`1.0.0-dev.222` adds eight fixed normalized receive-noise samples and their
fail-closed accounting; it adds no task, radio owner, TX path or dynamic allocation.
Static RAM is 235,680 B (+256 B) and linked flash is 3,356,404 B (+4,356 B).
App/factory/ELF sizes are 3,356,912/3,422,448/22,567,052 B
(+4,368/+4,368/+22,356 B). Firmware/factory/ELF SHA-256 are
`7a75b5db714eabf1eb730c50e64e34670a5cbad82905c4c50ebac38b2c2756b6`/
`1341dd90ad7b7a7512cf963fabdacfa2c2b069cdfb68279e301d854fcab81024`/
`b1103ab3499d684f553e41fcf146dd72a740b6d849cb6fe625cc60e9d9760b5d`.
The complete tracked host suite and production build pass. Runtime heap/stack,
radio cleanup and TFT timing remain unclaimed until physical HIL.

CAP-049 authentication-capture parser foundation `RB-M183`: exact
`1.0.0-dev.242` adds an allocation-free host parser with hard bounds of 64 inspected
immutable Wi-Fi frames, 16 exact evidence references, four peers, four PMKIDs and a
1,536 B report. Malformed, truncated, unread, capacity-lost and unsupported input
fails closed before publication. `E-BUILD-172`/`E-AUTO-146` accept these host bounds;
there is no live driver, radio/lease, storage, UI or export allocation claim yet.
The combined production build uses 244,696 B static RAM and 3,372,276 B linked flash,
leaving 13,852 B internal DIRAM. Firmware SHA-256 is
`2b4a9fbdfa294bc3e632a6f707b37b3dcbc9151888320dc0ceda607794f21f5e` and the
embedded app identity is
`02b27bc09cbb507a621e6a69ae42b41090e50e371ec3c4f4d85c3de1e2116d5d`.

Airspace Guard full physical acceptance `RB-M184`: `E-BUILD-173`/`E-AUTO-147`/
`E-HIL-190` bind the same exact dev.242 bytes and prove that the complete baseline
and deterministic capacity-loss lifecycles do not leak their warmed working set.
Free heap starts/restores at 60,540 B, rises to 72,324 B after queue release and keeps
25,588 B largest block. The baseline retains 54 BLE records with zero drops; injection
retains 1 and drops exactly 904 of 905 observed, stays incomplete/inconclusive, and
finishes Home/none/lease 0. The retained run/index SHA-256 are
`3c2b372956563009893c060b4ea5fab365b7b6cad057527bb29af6c63e469956`/
`b728e5430b2de6ba73cccbe12c02b37497b17cdda9e37efea85537717498d766`.
This is a measured board-01 runtime bound for CAP-048, not a resource claim for the
still host-only CAP-049 integration.

CAP-049 repeated FAT/VFS mount acceptance `RB-M185`: exact `1.0.0-dev.246` at
source `54cf455810c15753220fb2bd0f497381dfabde48` uses a 3,395,568 B application
image inside the 4,194,304 B slot, leaving 798,736 B, and leaves 11,640 B internal
DIRAM. Firmware/app identity SHA-256 are
`8cdd2c01b9e3c8423d665e39b7a0581d0f5039ae4e96fa617fee934dc7ea3b6e`/
`3c4643e014262722c3ef3ce640e2d9964f0df1431ee49cd897d331291927a221`.
The fail-closed dev.245 diagnostic proved that hardware, SPI initialization and the
FatFs drive were still available on the second same-boot mount: bus error was zero,
but the 17,396 B largest internal block could not satisfy IDF 5.5.4's contiguous
29,512 B VFS workspace for unused `max_files=5`, returning error 257 after three
attempts. The product uses direct FatFs and exactly one serialized `FIL`, so dev.246
pins `max_files=1` and reduces the required workspace to 12,968 B without changing
the storage schema or concurrency policy. Physical `E-HIL-191` then completes the
first mount at 31,732 B and second at 17,396 B largest block on attempt 1/error zero,
with drive available, final cleanup and lease 0. The retained CAP-049 workflow is
receive-only and observes no authentication evidence, so this is a focused mount
headroom bound, not a CAP-049 completion, Product Survey terminal-commit proof or
mixed-workload release/endurance budget.

CAP-049 result-navigation and authentication-provenance foundation `RB-M186`: exact
host/build `1.0.0-dev.247` at source
`ccb4a3a5351d065e312ca29cf689d3acd9e6d93b` uses 247,016 B static RAM and a
3,403,120 B linked image (PlatformIO Flash-used report: 3,402,780 B). The
3,403,280 B application leaves 791,024 B in the OTA
slot, and internal DIRAM remainder is 11,528 B. Application/factory SHA-256 are
`b3bb3e3a787ef36aa306d0711a40c0b5b730a02f69fc1d72e4a59315b0435ed1`/
`186c24fbd831db40dc5b936c6bbd91bee7908cefc38c9aa651fbfd8676c09ff1`;
ELF/app identity is
`954a5a80064a951bac6a3f278cdd5e06292d7589871ab132f5cd680e36e9dba4`
and map SHA-256 is
`2fd0300e65fb4b4d4c4b2bc0a1f01bb97627e19a65eb7d1f51503b9b82f79ccf`.
The bounded result controller/presenter and schema-8/segment-8/wire-5 provenance
foundation add no dynamic allocation, task, radio owner or TX dependency. The full
host suite passed before independent review found the all-zero Key MIC P1; on this
exact post-fix source the focused capture/policy ASan+UBSan tests, focused review,
production build and budget pass. At this historical checkpoint no device was
flashed, so the accepted physical runtime/heap baseline was dev.246 `RB-M185` and
cadence was 11/15; `RB-M187` below supersedes that physical bound. Product
persistence and export are not wired, the standard
artifact serializer does not yet exist, and `exportEligibility` remains
`NotEvaluated`.

CAP-049 physical navigation and product-entry regression `RB-M187`: exact
`1.0.0-dev.248` at source `e62599c1827e249845105405797cb75aedaa5226` uses
229,960 B static RAM and a 3,413,764 B linked image. The exact flashed
application/factory sizes are 3,414,272/3,479,808 B with SHA-256
`15ab98ef95a85afae840b913ddeef60f0883bccf99a03e4f74ed50f1235ac40c`/
`d75ff42bfbd343d87e29022e4b16c1816db244c48705d769af679a290b3fffc0`;
ELF/app identity is
`1c908d29de25e84dba3423657464bedb0ced245115e7a18e93c9a3996c7bb5f1`
and map SHA-256 is
`c5484b781e923ef0d247aa274aa834832a29072e71b858420a0858cc908710a8`.
On the original DIV, two Bluetooth lifecycles preserve identical 75,380 B free heap,
zero driver drops and exact bounded retention accounting. The top-level menu and
CAP-049 navigation/Repeat/replay-negative paths all return to Home/none/lease 0 with
content-only repaint. This accepts the physical runtime/navigation bound and advances
cadence to 12/15; it does not add or claim the still-missing standard serializer,
product persistence/export, useful EAPOL/PMKID evidence or Product Survey cold
recovery.

CAP-049 standard artifact persistence/export foundation `RB-M188`: exact host/build
`1.0.0-dev.249` at product source
`d47b2ee5e1636981474398246c5e0c49d88db2ea` uses 230,000 B static RAM and
3,425,112 B linked flash. App/factory sizes are 3,425,616/3,491,152 B with
SHA-256
`2af18b4ea99c5128282077963537ec4bd5e4fd0877895bc0d038e2b195174a9b`/
`29013dda59a75d4c66d9c4b5c0067ee2c49ad4290ff1caa7b9675302a9dbac78`;
ELF/app identity is
`fb521cbe0e7c8e3fee2dbaf3765c3d101c236a9f3c0bc8cb7341f16ee63f1414`
and map SHA-256 is
`b5bb81217479e73a8962a98a9b9fe04480263f1881ea996ecf675d59ab2a8a0b`.
Against `RB-M187`, static RAM grows by 40 B, linked flash by 11,348 B and both
images by 11,344 B. The build preserves 28,544 B internal DIRAM remainder,
fills IRAM at 16,384/16,384 B and keeps 768,688 B inside the 4 MiB OTA app slot,
above the required 524,288 B reserve. The new bounded serializer, controller states
and generalized background store worker add no dynamic artifact-sized buffer and
stream exports from the exact reopened generation. This is a host/build bound only:
dev.248 remains the accepted physical heap/cadence baseline until Save, SD commit,
cold reopen and useful artifact export are exercised on the original DIV.

Bluetooth bounded-repaint physical bound `RB-M189`: exact `1.0.0-dev.250` at
source `bfe646e4d9408b4cd0ec1dc58c7c4e9c38a4ac0d` uses 230,400 B static RAM and
3,426,528 B linked flash. App/factory sizes are 3,427,024/3,492,560 B with
SHA-256
`4c82162eab199532fba475df8341c520d43bce8bf4ab04bc31f930bf5f310bce`/
`0b6c24cdc3ac4a90e7e2725be18bb62ca6d9a30c5eabb5f490f112782006a923`;
ELF/app identity is
`3c401f5b1a7ffb9e15298b6716506ec9475e7d4c980aa5adc0ddbd756d08b750`
and map SHA-256 is
`614a52bc07636efd0279ab4f100e7dfc78cd58c292a11de41c4a68cb05142e3f`.
Against `RB-M188`, the four-row Bluetooth visual cache, signal-card delta state and
instrumentation add 400 B static RAM, 1,416 B linked flash and 1,408 B to each image;
767,280 B remains in the 4 MiB OTA app slot. Physical HIL advances the catalog while
repainting exactly two visible rows, performs one detail delta repaint and no full
content clear, and returns Home/none/lease 0 with zero BLE driver drops. This accepts
the focused physical repaint/runtime bound and advances cadence to 13/15. It does
not accept the inherited CAP-049 persistence/export path.

Bluetooth atomic-card physical bound `RB-M190`: exact `1.0.0-dev.251` at source
`d84f8259c6781dcbe90ae00fba00f0c6f4379c32` uses 230,728 B static RAM and
3,434,756 B linked flash. App/factory sizes are 3,435,264/3,500,800 B with
SHA-256
`66b9f27a32159292d0ec168dce7bafe5871aadf2759541960fc2ab7edd9e4781`/
`e793b1a322a989824aeefc049fa1346e83a50e2b690067b599c5aa9de4845772`;
ELF/app identity is
`698c7a8ef19388762845ec7d95219a09ae132b3a6155bcf351af8486bb04202c`
and map SHA-256 is
`7f3e77e78a45f5516b812a0e617890aef1eb7f4799c687318c123366c9bc2c75`.
Against `RB-M189`, the reusable sprite object and atomic-row instrumentation add
328 B static RAM, 8,228 B linked flash and 8,240 B to each image; 759,040 B remains
in the 4 MiB OTA app slot. The actual no-PSRAM live buffer is one reusable
216×24 1-bpp sprite, 648 B, rather than a full-card RGB565 framebuffer. Physical
HIL observes three atomic row pushes with zero allocation failures and zero direct
fallbacks, one radar delta repaint with no new full repaint/content clear, invariant
73,936 B post-cleanup heap and final Home/none/lease 0. This accepts the remaining
Bluetooth card-flicker/runtime bound and advances cadence to 14/15; CAP-049
persistence/export remains open.

Bluetooth stable-scan-card physical bound `RB-M191`: exact `1.0.0-dev.252` at
source `30530812efe045aadd112d8b1b0961a48a48b89b` uses 231,056 B static RAM and
3,435,604 B linked flash. App/factory sizes are 3,436,112/3,501,648 B with
SHA-256
`7cab8fd8a85b9fb437d21cdbc6d81e4a24aa050a814a9714337697d5cdb100a1`/
`b581fff7b8911250b549e20414a409f797fd133086782139fee599fd2ce4bd45`;
ELF/app identity is
`19f2667f3b3a1a755417dce602f29977f04cc977541c04b33045bd8f4e3bf101`
and map SHA-256 is
`f46bdc1d538014a3c8f4cb5b053354d279cb543d1da8a083d9fc65c045da1d34`.
Against `RB-M190`, the second reusable 216×19 1-bpp/513 B metadata sprite,
4 Hz coalescing state and counters add 328 B static RAM, 848 B linked flash,
848 B to the app image and 848 B to the factory image; 758,192 B remains in
the 4 MiB OTA app slot. Physical HIL holds one real card across two complete
scan cycles for 2,633 ms, performs 6 refreshes while coalescing 19 redundant
events, drains the latest pending state and records zero full/content clears,
sprite failures or direct fallbacks. The same image then passes the periodic
Home/RF/Targets/companion matrix with invariant 147,748/73,608 B heap and zero
writes/TX, accepting the runtime/build bound and resetting cadence to 0/15.
CAP-049 persistence/export remains open at this dev.252 anchor.

Authentication persistence/export physical bound `RB-M192`: exact
`1.0.0-dev.255` at source `e6d3243104a5849d750176962b083949df792b82`
retains an app image of 3,445,824 B with SHA-256
`b03e61c0b954a686fe9c7478c9c55ab36eb78c23a5ddd4a4e3d996c597ddbf16`
and embedded app identity
`dee3deef1c7467a355e4b83abc7de13c4d66d74f38de7a3809d4e289de90f2bb`.
The deterministic fixture is bounded to two raw frames/284 bytes at 256-byte
snap length, one peer/two evidence references, a 370-byte/two-record radiotap
PCAP, and one 408-byte canonical `WPA*02` record. Boot heap is invariant across
the cold recovery at total/free/min 143,180/70,012/69,740 B; analyzer admission
records 63,316 B free and a 31,732 B largest block. The HIL runner retains neither
raw artifact in Git and proves zero radio/connect/TX calls, generation 169→170,
read-only recovery with zero writes, and final Home/none/lease 0. This accepts
the CAP-049 runtime/storage/export bound and advances focused cadence to 1/15.

Offline Field Survey host/build bound `RB-M193`: exact `1.0.0-dev.256` at source
`dab7394b0c2fbd36857fc1088e5454da3c48cbe5` adds one allocation-free 5,656 B
catalog containing at most 64 compact 88 B records. The catalog owns no second
Session-sized buffer, heap allocation or raw packet payload; it keeps only exact
six-byte identity, bounded label, first/latest/strongest evidence and the Wi-Fi/BLE
facts needed by comparison/export. A dropped source record, capacity loss, malformed
identity/radio or out-of-order update marks the complete-input contract false. WiGLE
serialization uses fixed caller storage and truthful blank location/time fields.
Static RAM/linked flash are 235,624/3,445,368 B. App/factory/ELF sizes are
3,445,872/3,511,408/23,151,372 B with SHA-256
`1e2095e50e12630648cdd488702f2aeb17943a658510d27cd70fee7392411e25`/
`d405706c45cc7dc79f708bac125a9b2fbeac1d5cddb7e1f793a7907bcd64f1d2`/
`b693220dc351d16000159abe4eac56fbdcbb8ed3b4df1e09dd2c13eeeec5eff1`.
The 4 MiB OTA slot retains 748,432 B, above the mandatory 524,288 B floor. This is
a host/build bound only; runtime heap, storage routing and physical cleanup remain
open with the product workflow.

Offline Field Survey product-tracker bound `RB-M194`: exact host/build
`1.0.0-dev.257` at source `c5634400dc7a0dea23358ef4f21ff3255ccbc59a`
adds one 6,200 B allocation-free tracker. It embeds the existing 5,656 B current
catalog and only 64 compact previous kind/identity entries; it therefore costs
6,192 B global RAM over `RB-M193`, not a second catalog or Session. Baseline
capture is exact-session-id and complete-input gated; result comparison is bounded
O(64²), happens only after Stop/commit, owns no heap and starts no radio or storage.
Static RAM/linked flash are 241,816/3,454,652 B. App/factory/ELF sizes are
3,455,152/3,520,688/23,394,676 B with SHA-256
`1ab506fe080244c56d2886ad1c9bcbd625acf3230735f41b89377e57e22f6ed6`/
`ae7d24e0393f741f4c6ac20dcd19326b26343e49f269afb2db23d8315c2002ca`/
`5753bf949b1237d4c3325ea953acdb61d275b2445f65f4317824af0ccc865d71`.
The 4 MiB OTA slot retains 739,152 B, above the mandatory 524,288 B floor.
Runtime heap and physical cleanup remain open until focused board HIL.

Offline Field Survey BLE-start regression bound `RB-M195`: exact physical
`1.0.0-dev.261` at source `b38464f93cdb7807734a24b1e1a08f03d4bbae24`
moves the 4,560 B CAP-049 HIL-only raw capture out of resident product RAM. It is
created with `nothrow` only after the exact authenticated fixture is admitted and
is released on every clear/rejection path. Static RAM is 231,624 B, exactly
4,560 B below dev.260 and 10,192 B below the dev.257 product-slice build; the
separate dev.260 terminal-workspace change and this allocation change must not be
summed from source object sizes because code and alignment also changed. Linked
image/app/factory/ELF sizes are 3,447,556/3,447,712/3,513,248/23,392,412 B.
SHA-256 app/factory/ELF/map are
`e5322abf49c43f8c7b561306bb811afc1c597a523a3b8d7ae8cb42fd3c26ca1e`/
`14db7f5b3418c665cfda8388f569a7fe7062ee9754faa1fd0d1b171c1dbdb59b`/
`fa7edeb12c95d14301702ff68e2c0a5d245ba8783bccda362b54ee724d42eb51`/
`0f422482266575d790e350d6fe9abce58bde6595986da3b40819a8368c1c8b36`.
The 4 MiB OTA slot retains 746,592 B, above the mandatory 524,288 B floor.
On original board-01 the boot heap is 74,012 B; BLE reaches `ready` from
73,360 B free/28,660 B largest block and completes one real 12-Wi-Fi/33-BLE,
45-forwarded, zero-drop cycle with zero writes and exact cleanup. The compact
[preflight evidence](../../tests/hil/evidence/board-01-field-survey-preflight-1.0.0-dev.261.json)
is regression-only, not a CAP-050 first/revisit capability gate. `RB-M196` closes
the repeated-cycle accumulation and committed-visit runtime boundary; native/WiGLE
routing, station capture and trusted GPS/UTC remain open.

Offline Field Survey one-pass/commit/recovery bound `RB-M196`: exact physical
`1.0.0-dev.262` at source `99aacd01336a065e18b52035ec243e2eb47abd92`
adds no measured static RAM over `RB-M195`: 231,624 B. A Field Visit now records one
outer selected-source pass and requests Pause only after Wi-Fi and BLE have each
either completed or declared themselves unavailable; generic monitoring remains
continuous. App/factory sizes are 3,447,824/3,513,360 B with SHA-256
`8e21225c6041126a7ff11b0fe50b64d2dd3e64705e9b592cc33d3820aa551ae1`/
`a60df4249a7005c9671dab14eeeea160cee553de199aa2055d16da1b4c0994ec`;
ELF/map SHA-256 are
`deeccd42afe1112da6b47c29eb5269ce6b9da332819aef2d0bd735b6321b91a6`/
`3aaeb56afed302d81003bf8e5494346db65b21b970e2c6a2261e4ac4140f77a2`.
The 4 MiB OTA slot retains 746,480 B, above the mandatory 524,288 B floor.
Preflight, first visit and revisit each complete exactly 1/1 Wi-Fi/BLE cycle with
zero source or pipeline drops. The committed visits contain 46 and 52 bounded
records, write 3,737 and 7,890 B, persist six timeline windows each and advance
generation 170→171→172. A deterministic incomplete-input query touches neither
radio nor storage. The final cold delta performs no scan or write and recovers exact
generation 172/52 on attempt 1, read-only, with zero physical/blocked writes and
owner/lease none/0. The original full runner incorrectly marked itself eligible
without a post-commit cold reopen; retained acceptance explicitly pairs that run with
the recovery-only delta, and the corrected runner now requires integrated cold
evidence before future full eligibility. The compact
[visit evidence](../../tests/hil/evidence/board-01-field-survey-visits-1.0.0-dev.262.json)
accepts the visit lifecycle, not native/WiGLE export, live station capture or trusted
GPS/UTC.

Offline Field Survey export bound `RB-M197`: exact physical `1.0.0-dev.263` at
product source `0f46b4db840bf38e3beac6424623c33fca8e749e` keeps static RAM at
231,624 B. Native Field Survey CSV formatting is allocation-free and uses bounded
caller storage; the Library serial path streams native or WiGLE output without
starting receivers or mutating storage. Linked flash is 3,455,384 B. App/factory
sizes are 3,455,888/3,521,424 B with SHA-256
`be9a5061a59db614e804e36bf1f08b325dff31da93075c92a1eace4b2f3a8d35`/
`82d4a023769178714aeaecd243a05a01e101bdbce5d40cb21e7fe3c7e05c13d5`;
ELF/map SHA-256 are
`9906543f7f541778f7ba5969a7b74e2de81f83b66a30ff1caebc0f509fd0571f`/
`47edfc75a3d18222b6ea68e4c2f0b59b3d5b21a1d47ba2fab5b20d9f6645239b`.
The 4 MiB OTA slot retains 738,416 B, above the mandatory 524,288 B floor.
Physical HIL read-only reopens exact generation 172/52 on attempt 1 and exports
52 native rows/4,650 B plus 52 WiGLE rows/3,573 B. It performs zero scans, commits,
physical or blocked writes, writes no raw CSV to host evidence, and exits
Home/none/lease 0. WiGLE remains `untimed_unlocated` and not upload-ready. The
compact [export evidence](../../tests/hil/evidence/board-01-field-survey-export-1.0.0-dev.263.json)
accepts routing/truthfulness, not live station capture or trusted GPS/UTC.

Offline Field Survey station bound `RB-M198`: exact physical `1.0.0-dev.266` at
source `ffd8f8f23cd3153a5de415049fc2665544af66c1` keeps static RAM at 231,624 B.
The receive-only station observer adds no persistent heap allocation and is bounded
to three complete 1–13 sweeps before it removes the promiscuous callback and releases
Wi-Fi for BLE. Linked flash is 3,458,056 B. App/factory sizes are
3,458,560/3,524,096 B with SHA-256
`c3638e1c0266eacf88cef69e275152bf6589e5f5cfcecb941501b82709026447`/
`cf2f69d5482bd5da5c966af8518156a96548462b6bf44d3b56d33791718bc27e`;
ELF/map SHA-256 are
`1066d57bcc0cb4fd4dce311a6db6e72a87be83e1513c93be26f2c434da4112aa`/
`376a659a1da05132e50e4fd8671e5e50c42c719ca49ff6ec3cb25887cf1730ab`.
The 4 MiB OTA slot retains 735,744 B, still 211,456 B above the mandatory floor.
Physical first/revisit runs retain 51 bounded records each with 2 stations and zero
drops, then cold-recover exact generation 175/51 read-only. The no-reflash export
delta preserves both station rows in 51 native rows/4,593 B and excludes exactly
those rows from 49 WiGLE rows/3,362 B with zero scans/commits/writes and final
Home/none/lease 0. The compact
[station evidence](../../tests/hil/evidence/board-01-field-survey-stations-1.0.0-dev.266.json)
accepts live station capture and its export boundary, not trusted GPS/UTC.

Offline Field Survey trusted-context bound `RB-M199`: exact physical
`1.0.0-dev.267` at source `eb23d614785420a10588a4ae5a8d3e351021702b`
uses 231,736 B static RAM, an increase of 112 B over `RB-M198`. Schema 9 adds one
fixed 64-byte checksummed `LTGC` record per segment and keeps schemas 1…8 readable;
no dynamic allocation or resident raw-GPS buffer is introduced. Linked flash is
3,459,768 B. App/factory sizes are 3,460,272/3,525,808 B with SHA-256
`8d6982923dafdca1d7522e197eb7119cf69cbcb7045087bb193a58d2313cca55`/
`b3ba37cb6201e73682dc4f1aed5ed3cd999567382cc4f76e8e44b967de7ad63c`;
ELF/map SHA-256 are
`c33fed0f41e7a5594342aa3f3bc58787048793460bf39b7de2cd0d6d1945f3a1`/
`5f6f24f36d1ea80bf7d1b2545b45addfe62cc52bd418c7ec19c42b1f6d1c7a46`.
The 4 MiB OTA slot retains 734,032 B, 209,744 B above the mandatory floor. Fresh-
flash focused HIL cold-recovers generation 175/51 read-only and exports 51 native
rows/4,593 B plus 49 WiGLE rows/3,362 B with zero scans/commits/physical writes.
Because stock hardware has no GPS source, it truthfully reports
`trusted_source=none`, `untimed_unlocated`, `upload_ready=false`; a separately
profiled GPS fixture remains required for physical located/timed acceptance. The
compact [trusted-context evidence](../../tests/hil/evidence/board-01-field-survey-trusted-context-1.0.0-dev.267.json)
accepts the bounded software/persistence slice and stock absence path.

BLE Inspector foundation bound `RB-M200`: exact host/build `1.0.0-dev.268` at
source `52b2d1655b486ae029ce2402317c2f270bf88c0c` keeps static RAM unchanged at
231,736 B. The raw capture is a caller-owned 1,856 B object containing 32 fixed
56-byte records; the GATT controller is a caller-owned 2,136 B object containing
16 fixed 32-byte service and 48 fixed 32-byte characteristic facts. Neither is a
resident product global in this slice. Linked flash grows only 508 B to 3,460,276 B.
App/factory sizes are 3,460,784/3,526,320 B with SHA-256
`af6b6a2d67308c39c469461b1b866786d5b9b892504d292c99ac891176bd5b66`/
`a7b7eac59a4415a399a2fb7a8bade1d58552c505c2856b96bea331f293d913fe`;
ELF/map SHA-256 are
`502fee63a64cebac3373be98cbccdff05ac928b8de0dbff191800d7972f52b69`/
`7f14b592d9712dbe005e2445b41176549da5e393bb5bcf702d99292d4ba346a7`.
The 4 MiB OTA slot retains 733,520 B, 209,232 B above the mandatory floor. Product
integration must choose explicit non-stack lifetime for these bounded objects and
re-measure live NimBLE heap before physical admission.

BLE Inspector passive product bound `RB-M201`: exact physical
`1.0.0-dev.270` at source `cd542afac79f696a2cdcf3d7abe4bd18f3bc4a82`
uses 231,760 B static RAM, only 24 B above `RB-M200`. Rejected dev.269 had made the
1,856 B raw capture resident, raised static RAM to 233,616 B, reduced boot heap total
to 145,188 B and bounced the Bluetooth route to Home before a live scan. Dev.270
places that capture under explicit lifetime in a union with the already resident
4.6 KiB Airspace Guard BLE event; runtime guards forbid simultaneous ownership.
Linked flash is 3,462,848 B. App/factory sizes are 3,463,344/3,528,880 B with
SHA-256 `b4a97811ec6b36fd623e471e866b69dc2659a49c1dab6934c1b35dc156cb4c37`/
`b504f9e68006bc0c4c26b29575fca771006a44b928da652f8ea5b3f1113d1b47`;
ELF/map SHA-256 are
`ea4321b7ff7e5ca31b1f58183fe821e18baa358e948d9fda90e50214ed848d62`/
`db96451afd033fb264826ba413df4d70d276bb63fe0db010606cf7e01a094d7b`.
The 4 MiB OTA slot retains 730,960 B, 206,672 B above the mandatory floor. Physical
boot heap total/free/min is 147,044/73,876/73,604 B. The stable entry sample reports
1,816 B free/1,012 B largest after NimBLE start; after the 32-device catalog fills,
telemetry reaches 572 B/500 B. This is sufficient only for the accepted passive
capture. Live GATT may not be admitted until passive-scan/catalog memory is released
or reused and the connected lifecycle is re-measured. The compact
[acceptance](../../tests/hil/evidence/board-01-ble-inspector-1.0.0-dev.270.json)
retains hashes/counts only; raw BLE addresses, payloads and screenshots are omitted.

BLE Inspector connected-success bound `RB-M202`: exact physical `1.0.0-dev.272` at
source `fcd0683cb169ac41e42ff302d074a146457c1b1d` uses 231,968 B static RAM. Its
accepted 3,480,368 B app image leaves 713,936 B in the 4 MiB OTA slot and has
SHA-256 `5b6e12091e5704ef05b29f8e8095ce48b50eee4c0753f3931bda3fde3e70e1ca`;
the embedded ELF identity is
`afe1793ec768a65b914c878bddaf2f6150cfa767d43035a9bc582c102e786e11`.
The live product has one bounded static recursive task mutex; it replaces the
interrupt-disabling spinlock that caused the rejected dev.271 interrupt-watchdog
reset and adds no callback-time heap allocation. Physical boot heap total/free is
146,836/73,668 B. After releasing passive scan/catalog ownership, GATT admission
starts with 72,664 B free; after NimBLE host initialization it reports 908 B free
and an 820 B lifecycle minimum while retaining 5 services/7 characteristics inside
fixed 16/48 capacities. This is sufficient for the accepted single connection and
metadata enumeration only; characteristic pair/read/write/subscribe operations are
absent. The compact [acceptance](../../tests/hil/evidence/board-01-ble-gatt-1.0.0-dev.272.json)
retains exact hashes/counts and omits the fixture label, PID, BLE address, selected
identity and screenshots. Physical wrong-peer, timeout, conflict and failed-cleanup
paths remain mandatory before CAP-051 completion.

BLE Inspector fail-closed matrix and recovery bound `RB-M203`: exact physical
`1.0.0-dev.276` at source `6b5d27b2253bd7b335bab8754379a5ce51a0a5d2` uses
230,680 B static RAM and 3,480,736 B linked flash. Its accepted app/factory images
are 3,480,896/3,546,432 B with SHA-256
`e98bf5e4825c438ec5629ffd05ddf58168552a42fef3d40969aa0b9c1206cae9`/
`6a3f0463819066d4ae8ea8ab548491a0c58da76dcb7d073d56025a66b774c735`;
the embedded ELF identity is
`ae9782374b0a9b17da9e8d7a52c4ed86d9a71b74c10962660c79125d0e561dbd`
and the map SHA is
`dbddd1990055251ce6509ea7c176019608aeb289157489207a5348370d7d3bf3`.
The app leaves 713,408 B in the 4 MiB OTA slot. Reducing the drained-at-5-ms passive
callback queue from 64 to 32 reports returns 1,304 B static RAM; the full physical
matrix reaches high-water 3/32 with zero drops. Fresh boot heap total/free is
148,124/74,828 B. Steady recovery starts GATT with 73,308 B free and 32,756 B as
the largest block; after NimBLE initialization it retains 1,540 B free and a
1,480 B minimum while enumerating 5 services/7 characteristics. One fresh focused
timeout→recovery run and one no-flash exact-reuse full matrix accept wrong peer,
timeout, resource conflict and failed disconnect as visible terminal failures with
complete cleanup, then accept positive recovery with zero pair/read/write/subscribe
operations. The compact
[acceptance](../../tests/hil/evidence/board-01-ble-gatt-negative-1.0.0-dev.276.json)
retains hashes/counts only and omits fixture label/PID, raw address, selected identity
and screenshots. This completes CAP-051 without using clone, Cardputer or Mac Wi-Fi.

Product Survey terminal/cold-reopen bound `RB-M204`: exact physical
`1.0.0-dev.276` reuses the accepted dev.276 image and therefore adds no firmware
resource delta beyond `RB-M203`. One automatically paused Wi-Fi+BLE pass forwards
20+31=51 observations with zero drops and commits generation 175→176. Cold reset
reopens exact generation 176/51 and enrolled CID read-only on attempt 1 with zero
physical or blocked writes; boot heap remains 148,124/74,828 B. Library export
reuses the retained `field-visit-live` result and final cleanup is Home/none/lease 0.
The compact acceptance retains only hashes/counts and permits the historical raw
run's corrected session-name oracle solely for its exact pinned one-error list and
raw-runner SHA; no ambient identity, export payload, screenshot or extra radio cycle
is retained.

Device Lock foundation bound `RB-M205`: exact host/build `1.0.0-dev.277` at source
`4c4af42178e783d8d18e48e2a2ab301af41073a3` uses 230,800 B static RAM and
3,484,208 B linked flash. The app/factory images are 3,484,704/3,550,240 B with
SHA-256 `7a4a5d148c91769677846b941bf4a8ad7077557d074fb03f86d4ab3dda49543f`/
`b15e21c82d051d79ecb3311f900ebf1c6dd7c0bcdb6744a6dae53877a17d6eaa`;
embedded ELF identity is
`f00c54521d5593e8581ee4a271eb3f87eb69015da73d32adc8a8f612af8cc2bc`
and map SHA is
`a06094c9ae6bf955a51a516efa5fc04d42fab4d06feb268005f05b665db69b3d`.
The app leaves 709,600 B in the 4 MiB OTA slot. Linking the actual production
PBKDF2/NVS boundary and boot restore costs 120 B static RAM, 3,472 B linked flash
and 3,808 B padded app beyond dev.276. The resident credential/state objects are
fixed-size; no PIN or evidence buffer is retained. Runtime KDF latency, transient
heap and watchdog margin remain unclaimed until physical dev.278-or-later HIL.

Device Lock physical UI/KDF bound `RB-M206`: exact `1.0.0-dev.278` at source
`e6d6ecbaa957015335bec986fe11d32809072d39` uses 230,960 B static RAM and a
3,495,264 B app image, leaving 699,040 B in the 4 MiB OTA slot. The
app/factory/ELF/map SHA-256 values are
`b832b856ba60ce6dfb49ebd0c1d6e4ad0810f500e140b02ec631ee85185e7fd1`/
`f9c8950d2175643325e3c3e60a80486bffeb1d6ac42647a1dbe829c725c2d365`/
`ec752911e4250e26b1c8be67f7fd4470f82339ccd4f46cbeb6f00a674e6b46e5`/
`374f448add21961d6eb6da5e87b7f3a257814d0510032aed0e7d1494d2c4c507`.
On original board-01, one-time crypto initialization consumes exactly 120 B
(67,608→67,488 B); the next full 120,000-round KDF is byte-invariant at
67,488 B and takes 7,467,462 us. Cooperative 256-round batches acknowledge an
injected UI event in 19.929 ms without input drops or a watchdog reset. This bound
does not reserve storage or resident buffers for enrollment, protected-action
admission or encrypted data at rest.

Device Lock persistence bound `RB-M207`: exact `1.0.0-dev.280` at firmware source
`c79e1d24d65e38e3fd1878f2893c8879f43a1b6e` uses 230,968 B static RAM and a
3,497,472 B app image, leaving 696,832 B in the 4 MiB OTA slot. The
app/factory/ELF/map SHA-256 values are
`df62eee22ecd4dc17b9e33c2189a1081bb154ec42950905341e0136aa21a4653`/
`2f7c11a263e2e335b5e0129aec2ecb623f0917ee6866d283d7df3f0ac4916b21`/
`c1d60e205635a296c6651dd068b8720683152c0b9e94ed2ff1504e14317841dc`/
`d6850af5e2dd79a8ac03a04786a9883bd88ad9572742d8de693c14e400790ff2`.
The eight static bytes and 2,208 padded app bytes beyond dev.278 add only the HIL
namespace selector and cleanup-continuity flags; production continues to default to
`leshy1-lock`. On original board-01 the final cold boot retains 74,332/74,104 B
free/minimum heap after four 7.47–7.48 s KDFs, two cold retry restores and explicit
fixture cleanup. The runner retains no PIN/digest or NVS image and performs no
product-namespace write, so this bound does not claim encrypted data at rest.

Device Lock recovery/admission bound `RB-M208`: exact physical
`1.0.0-dev.281` at source `4abf92b10e55adfdd1287962bc7da6f14fad8f92` uses
230,992 B static RAM and a 3,501,568 B app image, leaving 692,736 B in the 4 MiB
OTA slot. The app/factory/ELF/map SHA-256 values are
`d5f77b79bd5f550fd3657a21fde6052b3b136622ce665e9bc9ebe805f7904c26`/
`e9587b4fbdf67b00de2dc01431d3fa84d98d83b175baecdfdccbc38fb53f18c1`/
`100d0d498e27c06b0a6d0c06489de0d6ff904a205c9ac315d3999b6a09415e0e`/
`2398e9ab553b2511a74914e5df22c53f7fd78e8834debb3ec96495ee12fd47d7`.
One fresh original-board run executes six 120,000-round KDFs in
7,475,299…7,488,007 us, all four full post-KDF retry gates and one cold
`recovery_only` restore. Final free/minimum heap is 74,308/74,080 B with zero
input errors/drops, runtime owner none and lease 0. The complete protected/safe
matrix, actual UI/export denials and factory-reset ordering require no retained
dynamic payload. The isolated namespace is erased and the product namespace cold
reopens virgin, so `RB-M208` still does not fund or claim encrypted protected data
at rest.

Authenticated protected-storage bound `RB-M209`: exact physical
`1.0.0-dev.283` at source `695b2e9fc09ca9f34aa2175b5866972b54c224e3`
uses 231,488 B static RAM and a 3,512,320 B app image, leaving 681,984 B in the
4 MiB OTA slot. The app/factory/ELF/map SHA-256 values are
`28dee1f8a715396b5c7846f3e90ba6bb910bc91dba6752e68950b56d15800482`/
`21f4f1ba5e17b51da32fb40871a93c71600ce6ac56fd81a90a84beeeae17900b`/
`380a98d6106843417d417f916622cf697ff2f4b0a72dd6366dc791ea43c36325`/
`da413356e51f281f36b0d23bb6d5cf25f65811a26b5290893d734a89320d18bd`.
The fixed resident delta beyond dev.281 is 496 B static RAM and 10,752 B padded
app. It funds the v2 credential/data-key boundary, AES-GCM adapters and bounded
encrypted SessionStore workspace; no whole file or unbounded evidence buffer is
resident. A 615-byte plaintext physical sample occupies 695 bytes: one 32-byte
header plus a 16-byte tag per 256-byte chunk. The exact physical run commits with
zero queue/append drops and cold-reopens the prior generation with zero physical
writes, ending Home/none/lease 0. The dev.282 synchronous path tripped the 5 s task
watchdog fail closed; dev.283 checkpoints each bounded phase and 256-byte chunk
without increasing the watchdog deadline.

CAP-053 Action-boundary foundation `RB-M210`: exact host/build
`1.0.0-dev.284` at source `82453d60c17647d894c8f988c35d9cb412883669`
uses 231,488 B static RAM and a 3,512,464 B app image, leaving 681,840 B in the
4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`967fb68f870711f06ffe63b504430969e6ec206fc4bd53722c8cf940f94b7f26`/
`11e12acc3c941096382f4ffbc9597a4fb0e3676e666deffa86bb35f3ed6f4463`/
`893056fff6fd0c5136c0346fe75279e67cf65038f98201cf43efdd746279789c`/
`30c1751b73b7a0078af267c273a15f5598da75814adcb1cbb3187ea98a94ac02`.
The typed dispatcher, strict CLI and two ownership bits add 144 B app and zero
static RAM beyond dev.283. No UART buffer or product screen is funded yet, and no
physical serial, radio, device or host-network claim is made by this bound.

CAP-053 bounded product-path bound `RB-M211`: exact physical `1.0.0-dev.285` at
source `8a5799aca03f96ae518ae0c7c7391b43828d6f4f` uses 232,072 B static RAM and a
3,523,472 B app image, leaving 670,832 B in the 4 MiB OTA slot. App/factory/ELF/map
SHA-256 values are
`9119f8c86e2ca9822fc18b754e58d25536e4ff1f11d15b412e01be3b5e02d993`/
`5ea9f9e43733a538718650b05f3ec9f5a6add31e5b2f839a12bdbb3aad94e63d`/
`f662101891a7857435e576374ff2a250558b0487ee4c306829499473dfe93348`/
`37d38edcafce37bcf2423b6fcacc4a76f475fb7162687c9006ef49114ea30428`.
The 584 B static and 11,008 B padded-app delta beyond dev.284 funds the fixed
256-byte volatile ring, `Serial1` endpoint, bounded 64-byte service path, product UI
and CLI integration. The stock-profile HIL leaves free heap byte-invariant at
72,576 B because admission stops before UART configuration. This budget does not
claim positive serial traffic, a second transcript buffer or encrypted transcript
storage; those remain gated by the reviewed no-RF fixture and a separate Save action.

CAP-054 passive package-foundation bound `RB-M212`: exact host/build
`1.0.0-dev.286` at source `90a9ada94ce02d446b47cb1bf5f14305a6fea955`
uses 232,072 B static RAM and a 3,523,504 B app image, leaving 670,800 B in the
4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`1b2c42a4e7f13906cc673324ce0139875105452aa8856f62756cd416bb3c0cca`/
`9bd7ff81a2516d4eb1b242176610a2d4225f187b770446fe78bccaba73df7683`/
`963bdde97494ce47499ef82252389cae0a979b15f73a40970eae9257967080a1`/
`b584a30c7b6f4611306db6b4124e82e6d92fceb92116d22627b475e8a845335e`.
Static RAM is unchanged from dev.285. The 32-byte padded-app delta is only the
build/version identity: the production project compiles the allocation-free parser,
but its sections are deliberately discarded by the linker until the passive product
Inspector references them. The host API admits packages no larger than 4,096 bytes
with at most 32 steps, 128 active events, 1,024 output bytes and 300 seconds; caller
storage for the package and trust adapter remains unfunded. No resident package,
signature, HID report, target or script buffer and no execution resource is claimed.

CAP-054 passive product-route and no-PSRAM BLE-startup bound `RB-M213`: exact physical
`1.0.0-dev.288` at source `3d232d2e5aff8e914ccb7e7414194c1ce7e89bbf`
uses 232,440 B static RAM, 3,531,976 B linked flash and a 3,532,144 B app image,
leaving 662,160 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`8cab98cb4a141ee771311c8ad2a848e3f33a2cf831f786c878d6b877f276bb83`/
`2f87d13a04891709d6999a53c0d2d90be6c870569581c87d1c7be270dee890e4`/
`106f09dc2c97ced6ef0d005ecfb6f5f68f8377d4925e23a638266116295896d2`/
`cfd7d9de39f50f7e88800b3c16529ae61ef70b1d0e1732ab90e394bc3c36d217`.
The +368 B static/+8,640 B padded-app delta over dev.286 funds the linked Inspector,
one on-demand 4,096-byte package buffer, read-only FAT package reader, Lab route and
telemetry. The BLE corrective itself adds zero static RAM: only the BLE-only idle
observation queue is resized from 64 to 32 records before first NimBLE initialization
and restored to 64 on exit. Physical minima are 76,768 B free/31,732 B largest before
NimBLE and 4,992/2,932 B after; five cycles accept 122 advertisements with zero driver
drops and queue high-water 3/32. This bound does not fund a resident package, real
trust store, signature-verifier workspace, HID report queue, execution engine or a
dense-environment claim above the observed load.

Inspector presentation and catalog-contract bound `RB-M214`: exact host/build
`1.0.0-dev.289` at source `94e04134a5174165824800537ff02942a7bca7ea`
uses 232,440 B static RAM, 3,531,620 B linked flash and a 3,532,128 B app image,
leaving 662,176 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`3668a267ea2239d96a98105a7e6055aebebf0ad4941186ab5ae4c4d0ad19bf20`/
`bba49775efbcbbbe0211caa51642aa877582cb72c4e2278477a4ee8075f2fbf8`/
`5f2743919b6b7792120ff2d664e27fe27f7fe68d513387bdbb02a1684be5ebd2`/
`2db5bccf30d4750c003a80d3afd66117769250e2168b46ceba0868a1ff570094`.
Static RAM is unchanged from dev.288; linked flash/app shrink by 356/16 B. The
delta restores the exact lowercase package path, fits the Russian untrusted-signature
result within 212 px and updates historical catalog assertions from eight to nine
Home entries. Full host, documentation and production-build gates pass. No physical
runtime, package fixture, radio, host network, clone or Cardputer claim is added;
exact dev.288 remains the accepted physical baseline until the due full checkpoint.

Product Survey terminal-commit supervision bound `RB-M215`: exact host/build and
physical `1.0.0-dev.301` at source
`d34a9b0c6f61d43b462b1a638ce1c7781fe77947` uses 232,496 B static RAM,
3,533,256 B linked flash and a 3,533,760 B app image, leaving 660,544 B in the
4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`d45fcdadb39bc1ea3851c65bb96792abcc5251cbdf9b1677f23914dc6f72255f`/
`8b611677b0622a0594c926f5d64366ade352ad50e84bc3e29e72cd776729e35f`/
`921e1eff0f5083cdda8533e9d376cc4b08fbffcdba0c4353fe24e66978008fe5`/
`452cb9d01a23132a2f2551649b857939e291c51b00b1a4230a16c8694deaadcd`.
Against dev.289 this is +56 B static RAM, +1,636 B linked flash and +1,632 B app,
with 1,632 B less OTA headroom. The delta funds no new resident product buffer: it
moves exact-media terminal reopen/write/cleanup to the existing Survey worker and
adds real storage-progress heartbeats under the existing 8 s worker deadline. Two
physical commits retain 54 observations each with zero source/pipeline drops. The
post-run worker ledger is inactive/armed with 6 arms, 2,263 heartbeats and zero trip;
final product state is Home/none/lease 0 with persistent generation 8. This focused
bound does not replace the due periodic full checkpoint, stage-end/RC matrix or the
one-hour release qualification.

Periodic full checkpoint and protected read-only HIL bound `RB-M216`: exact physical
`1.0.0-dev.302` at firmware source
`48a27c74cfb3dca1ff1c2ed612bb4a3019133451` uses 232,496 B static RAM,
3,533,980 B linked flash and a 3,534,480 B app image, leaving 659,824 B in the
4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`bf20b0d6f163e5bb27d9fb948c72a0a5c7635bc5c8039cdf5878e5ca2be7cbc0`/
`1b570ea9fcfc43b563aa0dc9ab3dec34a4aa576dbdf6b227fc2fcb326a115bf9`/
`f10daa7434e147b0dedbac03d8724de5d68c2596ac59ee1ceb096a98a3928559`/
`dc6b90c1749fb7f45f9aa76d17d3fe3819a77fa290e13be11ce6103ae1871262`.
Against dev.301 this is zero static RAM, +724 B linked flash and +720 B padded app,
with 720 B less OTA headroom. The delta funds a RAM-only protected-read HIL boundary
and scope stripping; it allocates no persistent credential, data key, product file or
companion buffer. The full checkpoint stabilizes at 146,308 B total/71,744 B free
heap after one retained 260 B cold lazy initialization and returns exactly to that
warm baseline after Home/RF, Targets and companion matrices. This is a regression
budget, not release endurance, physical LED-color or instrumented RF evidence.

Physical nested Automation Inspector bound `RB-M217`: exact physical
`1.0.0-dev.303` at firmware source
`ca5bf300289b310dd39845a530aa3fe7a2acd9c2` uses 232,624 B static RAM,
3,541,796 B linked flash and 3,541,952/3,607,488 B app/factory images, leaving
652,352 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`0976943e76b5d03feefb9acda58d07301597175bc41e62183a1cbcff884e95a2`/
`8fc16699e4383b6e31050671ac04e2774ac58dcc368065ef1e9f4727b3e2b9ce`/
`28a67093c3bedf01cae20289fa7bc162f973f614dff43b549eacc82be6216125`/
`f81d234557e19250b9fe99c7118942f2640108e6e66e1d0788d9e5a03b74979d`.
Against dev.302 this is +128 B static RAM, +7,816 B linked flash and +7,472 B
app/factory, with 7,472 B less OTA headroom. The delta funds the exact-CID bounded
scratch fixture, public HIL commands and fail-closed cleanup telemetry; it does not
add a resident package, trust store, signature workspace, HID queue or execution
engine. Accepted boot heap is 146,180 B total/71,660 B free/55,160 B minimum while
the isolated Device Lock KDF and nested inspection run. The final lease is zero and
all scratch data is removed. This focused delta advances cadence to 1/15; it does not
replace the dev.302 full checkpoint or claim real trust/execution.

Real passive P-256 trust foundation bound `RB-M218`: exact host/build
`1.0.0-dev.304` at source `96a55a4d46f3171690cb3778d99acc2a95cbd0c2`
uses 233,048 B static RAM, 3,546,516 B linked flash and
3,546,672/3,612,208 B app/factory images, leaving 647,632 B in the 4 MiB OTA
slot. App/factory/ELF/map SHA-256 values are
`31aa125abb98b5ec3ad9f3c9d20d08ea13cb8910238bf43eeacd3dfb77af1c45`/
`c26e5349f9747ef268841139592f47288bbd034703adc2c130979f19f303fd94`/
`a0e288aea0a96574675e65f264042dbf30dd55999c6b9e3e6866a537ec6c538b`/
`1a7cede1af9897f43205d6413a749bc10f025a332c84c0bb59569b8d9a0d2c08`.
Against dev.303 this is +424 B static RAM and +4,720 B linked/app/factory,
with 4,720 B less OTA headroom. The delta funds a fixed four-key NVS record,
real mbedTLS P-256 verification and production wiring; it adds no resident package,
private key, HID queue or execution engine. Focused host and build checks pass; no
physical heap claim is made and cadence remains 1/15.

Owner-visible Automation trust UI bound `RB-M219`: exact physical
`1.0.0-dev.306` at firmware source
`41bf103008202e742598dfd3e092b28aeda45d95` uses 233,304 B static RAM,
3,552,484 B linked flash and 3,552,992/3,618,528 B app/factory images, leaving
641,312 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`fff7ac4b2b6c9ab66370a6b3bd0cd5c2b205d55ad55028debefebde94a969615`/
`069648d2fde7cc6e4f2c4ec44ef23e1a0f1c6a0b88a6127d3ecdf5bc9c185786`/
`d8155e1dd75b6c4b82e5ce08d41fec406eeee63475f1e2653b1f043d6aa892de`/
`0f1161041f1812c44fdf42c9dfdbd2c579a02a5f107ccca8a9e56251c8c59150`.
Against dev.304 this is +256 B static RAM, +5,968 B linked flash and +6,320 B
app/factory, with 6,320 B less OTA headroom. The delta funds the protected Device
list/import/revoke presentation, fixed 128-byte public-bundle reader, state telemetry
and EN/RU strings; it adds no resident private key, package, HID queue or execution
engine. Physical boot reports 145,500 B total heap, 71,196 B free and 71,004 B minimum.
The accepted read-only import keeps trust count/generation unchanged and ends with
zero output and lease; cadence advances to 2/15.

Authenticated public-only trust lifecycle bound `RB-M221`: exact physical
`1.0.0-dev.308` at firmware source
`c70ab42739faab639b65c2fb77905718921fa676` uses 233,632 B static RAM,
3,563,004 B linked flash and 3,563,504/3,629,040 B app/factory images, leaving
630,800 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`d68155a47d47181547843d1ab2f89056fd98a5ce5863a05846604fae2637e866`/
`658eb147d214ac8f0fdd0b8bfe40d9a15b6928167974b69efae0cb28e590522f`/
`66e29c6337fddf89a3fe554def643c3cc167843c5a88125f765c952951e9c4c0`/
`96f803134e9dc83f849cdc6856a252be1035cb329c36dc3f873859b7d87e0128`.
Against dev.306 this is +328 B static RAM, +10,520 B linked flash and +10,512 B
app/factory, with 10,512 B less OTA headroom. The delta funds the isolated HIL trust
namespace/cleanup marker and exact 128-byte SD fixture; it adds no resident private
key, HID queue or execution engine. The accepted run reuses the installed candidate,
performs exactly two one-attempt cold resets, writes one 128-byte public file with
one file and one directory sync, and restores product trust/Device Lock with zero
Action/HID/RF output. Cadence advances to 3/15.

Functional-review correction bound `RB-M222`: exact physical
`1.0.0-dev.311` at firmware source
`65402c4f2de77a8568e07e0e14ea9382d6123589` uses 233,632 B static RAM,
3,563,180 B linked flash and 3,563,680/3,629,216 B app/factory images, leaving
630,624 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`0b749437c42b192bb3148f0cb3f248c676ac7b49c6735e58e0645ae94c8e964b`/
`dce42aa071d4937cf8009ab8b32d28d3c5d007d03cbef2e927e7fe5e8ebaef34`/
`ccdaec43a12863259194f49c42624963c3e7145ad6208b555bd152ef8b1699f7`/
`6d2551841095e2af5ec624bfc10250bcb7e2f6d6903696eca0962eb05c8bee6c`.
Against dev.308 this is zero static-RAM growth, +176 B linked/app/factory and
176 B less OTA headroom. The delta funds only truthful null-runtime presentation
and the retained feature-state HIL oracle. One exact-CID identity/mount succeeds,
the read-only empty Targets state performs zero blocked writes, cleanup completes,
and final owner/lease is none/0. Combined with the dev.309 Automation correction,
this completes the FF-0 review and advances focused cadence to 5/15; it does not
replace the dev.302 periodic full checkpoint or claim nested-feature, flicker,
calibrated-RF or release-endurance acceptance.

Atomic Wi-Fi-device Radar bound `RB-M223`: exact physical `1.0.0-dev.312` at
firmware source `a2964985eff8bd33d8c429d4ec37350446d56834` uses 233,760 B
static RAM, 3,565,108 B linked flash and 3,565,616/3,631,152 B app/factory
images, leaving 628,688 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256
values are `1805260181a6246bb8d919141d812ddd63a80641cd46609d509400632ef35e5c`/
`897d8bda7c86d74e9ca17a6aea1291850fe1efdaf02abce61ef56ea532108ddb`/
`f46083a165a4859a4795b91425a69aea773ce6c09feb899e7962103e30a6a2b7`/
`b4141963c3688776c963aa383a3ab021a7bb5b1ae63b51833c7e2c87f98c790d`.
Against dev.311 this is +128 B static RAM, +1,928 B linked flash, +1,936 B
app/factory and 1,936 B less OTA headroom. The delta funds allocation-free visual
state, atomic detail rows and machine-observable repaint counters. Two complete
monitor lifecycles keep heap byte-invariant at 68,836 B; content clear/full repaint
remain 1→1, identity/chrome change by 0 pixels and only 49 live-data pixels change.
Storage remains 8/54 with zero writes, the disposable HIL Device Lock namespace is
removed, and final owner/lease is none/0. Cadence advances to 6/15; this accepts the
Wi-Fi-device part of FF-1 without claiming calibrated distance or the remaining
Targets/cross-radio review.

Targets Radar/localize bound `RB-M224`: exact physical `1.0.0-dev.327` at firmware
source `b8b0daed3ef30854b8b8e607609774f71a24384b` uses 234,064 B static RAM,
3,578,100 B linked flash and 3,578,256/3,643,792 B app/factory images, leaving
616,048 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`78d8d175afad80ee85ee991876624f24a0cc4813a214ece9684b263948c483ca`/
`b75359a066be9540f13b752d02592e2f9746dd57cd7f89612476393fb4f96228`/
`734ceaded8662212138612cef94e0d934faf6b180d59af2d1ae9cabfdc32893f`/
`7864ee11a869c7032d7d44a1876118f9cc4de54b742e71127b34671dfa46ca98`.
Four BLE×2/Wi-Fi×2 Radar lifecycles keep heap invariant, preserve identity and
generation/observation continuity and finish with zero writes/drops/TX and no
lease. Cadence advances to 7/15.

Task-first Home/Lab bound `RB-M225`: exact physical `1.0.0-dev.328` at firmware
source `8b8ff984c8c881d13ca95abbbbb43f634747ffec` uses 234,064 B static RAM,
3,578,092 B linked flash and 3,578,592/3,644,128 B app/factory images, leaving
615,712 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`a069ce661f56add492ece0d9f33df0343cfe7da20092048f9b315582e1a268c0`/
`8076b250c3bd87e0ad25ae1b3237fd8178125e89f407289051acaa5b5a13723d`/
`e0d2d5acf53fa65f804e7866cab7f6fb20e52abd27a0f9864c21b04ce60a8306`/
`d4df20565d5c8414578ede7932292784328c27582ad482cafbbd96d6b4f616a6`.
Against dev.327 this is zero static-RAM growth, -8 B linked flash and +336 B in
both padded app/factory images, leaving 336 B less OTA headroom. The delta funds
only task-first strings, one optional label tone and its HIL observability. Eight
stable Lab dwell samples, 1,160 danger pixels, 565 independent focus pixels, zero
input errors/drops and complete cleanup pass. Cadence advances to 8/15.

Cross-radio review bound `RB-M226`: exact physical `1.0.0-dev.328` is reused with
zero additional firmware growth and zero additional flashes. Independent Wi-Fi/BLE
focused lifecycles keep total/free heap byte-invariant after warmup, preserve storage
generation/observations 8/54 with zero physical writes and finish Home/none/lease 0.
Their live cards change 93/74 pixels while identity/static/chrome change by zero.
Accepted Targets dev.327 is composed only after machine-checking ancestry and the
bounded three-file Home-only source delta. Cadence advances to 9/15; periodic full
matrix remains anchored at dev.302.

Protected screenshot bound `RB-M227`: host/build `1.0.0-dev.329` at firmware source
`54d787ab982fc85948321f7642d3d3b658682ddd` uses 234,768 B static RAM,
3,592,880 B linked flash and 3,593,040/3,658,576 B app/factory images, leaving
601,264 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`0a950489a5e88d41ee7c25445891f5a29243f5f0062741d166b00408819c469c`/
`7237ed5800c5f9d78cc58acfd7439fbb44844efc94882f9fa23d717de25e8274`/
`cf6a4c3555839dd575a6a86c77a7a412960a6507cf8e0ac2190f6f47fe65862b`/
`633255c9ef5eb4a932043980ab9f71b0f51f9bea5d30761d304d01dd0a67e34e`.
Against dev.328 this is +704 B static RAM, +14,788 B linked flash, +14,448 B in
both app/factory images and 14,448 B less OTA headroom. The delta funds the generic
two-head ScreenshotStore, bounded encrypted stream adapters, Screenshot Library
entry, exact framebuffer capture/export and boot recovery. The 153,600-byte frame
never resides in static RAM: product capture uses PSRAM and four-row chunks, while
encrypted filesystem IO uses independent bounded 256-byte plaintext/ciphertext
workspaces that are wiped. Native atomic fallback and policy tests pass. The exact
candidate's physical run stopped at the deliberately external owner Device Lock
precondition before any protected write, so cadence remains 9/15 and no runtime-heap
or physical persistence claim is made yet.

Non-destructive PIN-disable bound `RB-M228`: exact host/build and physical
`1.0.0-dev.331` at firmware source
`43aa366ea57bfbdb7126c2587712b943236eb233` use 234,784 B static RAM,
3,595,528 B linked flash and 3,596,032/3,661,568 B app/factory images, leaving
598,272 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`e25b7684598308470219a1c4be24a1dbd220d0b087ebecd970e26e44d25c0427`/
`b9708dc1c3d4898f9dd3edd068e93c6af77ea994104259979ac8d3fcc9354bbd`/
`be18d3989c3521bf30ffbe1b3ed011e0a13d0690fd6b81a2100b3604f0a99317`/
`542aee5b8ade84a31fb0cc30b3e9f7cd8face6cb52c3fc88c7b3627b97784a51`.
Against dev.329 this is +16 B static RAM, +2,648 B linked flash, +2,992 B in
both app/factory images and 2,992 B less OTA headroom. The delta funds an explicit
disabled state/latch, fail-closed key-preserving transition, confirmation/status
UI and later re-enrollment. Normal post-clear physical heap is 144,020 B total,
69,664 B free and 69,516 B minimum. Cold exact-CID reopen preserves storage
generation/observations 8/54 and one Library entry with zero physical writes;
cleanup ends Home/none/lease 0 with zero drops/TX. Cadence advances to 10/15.

Smart-repaint bound `RB-M229`: exact host/build `1.0.0-dev.332` at firmware
source `54bc7d0bcc5a57327eed73d2964550af6a1164bf` uses 235,048 B static RAM,
3,596,336 B linked flash and 3,596,832/3,662,368 B app/factory images, leaving
597,472 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`fd472945e5291ee7545c7b15598b7f83845b72246a55e130965478055d66d0b8`/
`4902819ec0181fa61a91da1264b5b2f1dedf56dae1c6c3d9c45d172c4e94f7a5`/
`8fc69da69d3ac52ab8fee512825818b0c08beaba3368349f67d2a1ed3f95d41a`/
`921b07bfcc1852e987a165fb9ea7b04a4ba2d32975beac1f1f3df8815f73b7a5`.
Against dev.331 this is +264 B static RAM, +808 B linked flash, +800 B in both
app/factory images and 800 B less OTA headroom. The bounded cost is one 1-bpp
Bluetooth note compositor plus explicit repaint telemetry and the truthful
Automation-folder state. The clean build and repaint/content/language/component
guards pass; no device was connected, so physical heap and TFT acceptance remain
dev.331 and cadence stays 10/15.

Protocol Workbench IR-slice bound `RB-M230`: exact host/build
`1.0.0-dev.333` at firmware source
`61d8d90f652b0e198bbf18674092a4edcc954993` uses 236,184 B static RAM,
3,599,972 B linked flash and 3,600,480/3,666,016 B app/factory images, leaving
593,824 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`72f45936f2dae55f06e5196d97469bc5941a294960197d95dfa60fff04804fe9`/
`60570816d2a26d6891bdc9a68a922bbc0580a66f0e6c4c31a959f580bd94e4f3`/
`d7b1871550018f4c084ac0c49c9cf31ff01090fcae834e66e2fd97a13f6629e8`/
`9c091c0b158565a7999cf029737631c1af8f815ed8a8d4f49e7a4dc7851c1fd3`.
Against dev.332 this is +1,136 B static RAM, +3,636 B linked flash, +3,648 B
in both app/factory images and 3,648 B less OTA headroom. The only explicit
analysis workspace is 512 16-bit pulse durations (1,024 B); the immutable source
is reopened by exact generation and no full-frame buffer, heap allocation, radio
lease, TX, replay or output API is added. The waveform renders only on entry;
pulse movement updates a bounded cursor strip and one atomic 1-bpp text row.
Protocol, clean-target, repaint, language, content, component and production-build
checks pass. Board-01 is disconnected, so physical heap/TFT acceptance remains
dev.331 and cadence stays 10/15.

Bluetooth repaint-cadence bound `RB-M231`: exact host/build
`1.0.0-dev.334` at firmware source
`97fcc0d5a1b70daefe1e4a0197cb5ea90e27f3bd` uses 236,208 B static RAM,
3,600,544 B linked flash and 3,601,040/3,666,576 B app/factory images, leaving
593,264 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`d28e1f88a6f49d245db7022d9d9f624b1c510f542b0c4d50dcebb206c7d057d5`/
`719f20fe561972b8e7dd27f0cdceaf13af3048bca8245c0a1336d8bbfbac386f`/
`612d54478ec453d63057795fc87ab5d27f28b8e120af1fdf8c25eaacabf09d41`/
`e2a5271fd5b0f282e4b655ac14819ccdb75f8b3e878e9e233edba82f8c436f39`.
Against dev.333 this is +24 B static RAM, +572 B linked flash, +560 B in both
app/factory images and 560 B less OTA headroom. The fixed state is two deadlines,
two pending flags and two telemetry counters; it adds no heap allocation or frame
buffer. Catalog-only list churn is bounded to one visual pass per 250 ms, while
navigation/state changes remain immediate. A deadline service flushes the newest
pending list or detail model without a later radio event. Focused renderer,
language, content, component, clean-target and production-build checks pass.
Board-01 is disconnected, so physical heap/TFT acceptance remains dev.331 and
cadence stays 10/15.

Bluetooth scan-window list-cadence bound `RB-M232`: exact host/build
`1.0.0-dev.335` at firmware source
`4e6869df6714b49cef3c1d2d7bd4f9662697c589` uses 236,208 B static RAM,
3,600,588 B linked flash and 3,601,088/3,666,624 B app/factory images, leaving
593,216 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`9634622588596290e90e8fc40eebed5733b5aa49a24b8819e3c3ec80582f035c`/
`ffdf6f6fb97fe5b7226e91ee8135eddc5cbf08b917793a2f1e7fc19091fc5734`/
`23019ab94cfbb22d0bbc50f6870b66b702862d8573d29163f1320298540293b8`/
`2e7a756c34414132227aab9683e272755bc906535a8d55424a2b0a9a2d392804`.
Against dev.334 static RAM is unchanged, linked flash grows 44 B, both
app/factory images grow 48 B and OTA headroom falls 48 B. No buffer or heap
allocation is added: one list-period constant and the existing deadline/pending
state make catalog-only list publication follow the current two-second passive
scan-window cadence. Detail/radar remains at 250 ms, while navigation and source
state remain immediate. Focused BLE/live-render guards, runner policy, Python,
language, docs and production-build checks pass. Board-01 is disconnected, so
physical heap/TFT acceptance remains dev.331 and cadence stays 10/15.

Bluetooth physical scan-window/re-entry bound `RB-M233`: exact
`1.0.0-dev.341` at firmware source
`1eb29a75e5764adaf217d4fa3a74e7210a292f01` uses 233,552 B static RAM,
3,600,028 B linked flash and 3,600,528/3,666,064 B app/factory images, leaving
594,276 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`c249837fee92c7b362a041aa067f09c8377a21d568d194e7fba5abb9af39459e`/
`c2e17162f9bd2829957a923400398ff08f9f36196f6c401e5cfa3d5d9ee80498`/
`c750f436deb09f86f60ba2924c8e3017d9303c893a69cb9f3c728424c10e762a`/
`fbc50d6c876c1be239440f6b175bc94f66894b03a390e2b2eceed7f9c389acf6`.
The exact one-scanline RGB565 readback retains 240×320 coverage while reducing
permanent internal RAM by 1,440 B. Physical HIL proves that both BLE lifecycle
endpoints retain 74,388 B free heap and that the second controller admission sees
74,388 B free with a 29,684 B largest block, above the 73,000/28,000 B floors.
The two-lifecycle run performs zero storage writes, RF TX or final resource leases.
Because the owner still observed flicker, this remains a diagnostic resource and
re-entry bound; it does not accept UX or advance focused cadence beyond 10/15.

Bluetooth stable-snapshot candidate bound `RB-M234`: exact `1.0.0-dev.343` at
firmware source `a6617692d32913b281e23950831fdee53894b0e3` uses 233,592 B static
RAM, 3,600,812 B linked flash and a 3,601,312 B app image, leaving 592,992 B in
the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`ecc5d198cce1a2ccf5a2898f8f0b1f1976ab523791f79ba573fad7a4f97a1f97`/
`b8097fda6cea90a910456c91332dd2f8cefcbf39f3337e96cfb90793264c80cd`/
`abe53484218146b6cd9f4aa9329202cd418313b842490889d6ec254ef116a2d6`/
`5c31aa7f7b1569f6168d9d3ae69531629ad99f5fc87d8892cf3089f9c51666bd`.
The stable row/card presentation adds 40 B static RAM and 784 B linked flash over
dev.341. Exact two-lifecycle HIL retains 74,348 B warm free heap, starts re-entry
with 74,348 B free and a 29,684 B largest block, performs zero storage writes/RF
TX/final leases, and observes no live full-row repaint. The resource/implementation
bound and direct owner visual acceptance are accepted as `E-UX-077`; focused
cadence advances to 11/15.

Board-02 adds a physical-variant fact, not usable memory budget. Its ROM reports
16,777,216 B flash and 8,388,608 B embedded Octal PSRAM on an N16R8 module, while
the exact compatibility product reports `psramFound=false`. GPIO35/36/37 are already
the stock display bus and the OPI-enabled experiment does not reach a stable product
boot. Therefore the portable ledger remains 16 MiB flash / zero PSRAM; the apparent
8 MiB must not fund buffers, caches or feature admission. The source-bound details are
retained in [variant evidence](../../tests/hil/evidence/board-02-hardware-variant-20260823.json).

Contextual task-tree build bound `RB-M235`: exact host/build `1.0.0-dev.345` at
firmware source `ba7391c` uses 233,600 B static RAM, 3,602,552 B linked flash and
3,602,720/3,668,256 B app/factory images, leaving 591,584 B in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`b9400c372162d2db9c7747b178c8b227961c1669d2b216a8e8b682a5aac133a7`/
`31e207ff5dbf96c94be6a9ecb5566f137cba75fd97d4e83cb4bf2ed40c8c8b3f`/
`ef5c192602171d6cbc8caab9c6b8df589519f1524db287aa9a13980cc8479af4`/
`8acf5ca920af34cc41907c82c50fd3cb0f13dfb9eeb1a55b1d37a28645fd9dc2`.
Against dev.343, static RAM grows 8 B, linked flash 1,740 B and app/factory
images 1,408 B. The delta adds one enum state and plain-language explanation
screen plus strings/guards; it adds no capture buffer, queue, radio worker or
storage allocation. Focused host checks and the production build pass; physical
heap and TFT acceptance remain bound to dev.343.

Contextual Bluetooth/radio/Library task-path bound `RB-M236`: exact host/build
`1.0.0-dev.346` at firmware source `f525810` uses 233,600 B static RAM,
3,602,528 B linked flash and 3,602,688/3,668,224 B app/factory images, leaving
591,616 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`62601d12b8e808569160fd82b0ca5983c980a61979ff720d47086b69338cb700`/
`1b8c0426238a6d9397ad5bad05d891e5bca8eccafcc108050a7aedceee05505b`/
`8314ad11c6d51f2d5d517e6b4d82acbc661bfa2df3b32b013492b08e250ae443`/
`2fad542bf3765e77f3962854a681a214bbd8ede06d5f8b54853d0cea17a13a3d`.
Against dev.345, static RAM is unchanged, linked flash falls 24 B and
app/factory images fall 32 B. The delta changes strings, two navigation labels
and host guards only; it adds no runtime allocation, buffer, queue, worker,
storage operation or radio activity. Focused host checks and production build
pass; physical heap and TFT acceptance remain bound to dev.343.

Explicit Library Actions bound `RB-M237`: exact host/build `1.0.0-dev.347` at
firmware source `752f1b5` uses 233,600 B static RAM, 3,602,984 B linked flash and
3,603,152/3,668,688 B app/factory images, leaving 591,152 B in the 4 MiB OTA
slot. App/factory/ELF/map SHA-256 values are
`3bb3f01601636cf8d021a27494b98ea7896ea9d98407ac265d0077f2d41d5819`/
`afa7ff73079ce85d983c77106560ad33380b2d8114c7f4c04429ce1be9e67a7e`/
`7a921db443ec3a817f7ab0173679662d15a9eecc6c4e85db894150cd37494597`/
`be66cd01f2da34d540f724a4882648b3442d9b9a70006143d9c8dad5783079d0`.
Against dev.346, static RAM is unchanged, linked flash grows 456 B and app/factory
images grow 464 B. The delta adds one bounded controller state and only renders
the selected action rows; it adds no capture buffer, queue, worker, storage I/O or
radio activity. Focused native/host checks and production build pass; physical
heap and TFT acceptance remain bound to dev.343.

Protected Screenshot/Library physical bound `RB-M238`: exact physical
`1.0.0-dev.349` at firmware source
`0f9b755aea6d4625942fc4500ea14ef5678193c9` uses 233,600 B static RAM,
3,603,604 B linked flash and 3,604,112/3,669,648 B app/factory images, leaving
590,192 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`f300636d14fdd7d5f1a9053b2388c550dfa35b56f3a732237823020a298ee353`/
`6ed02f486322b5b03c281c9693a28cc5f8512f4d9fe6abc702b19243cb16fcd2`/
`3b94218305bdec829ed7b734383cea07e5543b739c36f253e1c3eac4491c8969`/
`9588b6074b5eeb82e458b0af4ba14a671d0856a7cab726cfb6e0b87e55c4e57c`.
Against dev.347 static RAM is unchanged, linked flash grows 620 B, app/factory
images grow 960 B and OTA headroom falls 960 B. The delta funds bounded raw
read-only SD identity retry for Screenshot save/export; CID mismatch and every
mount, filesystem or write failure remain fail-closed and are never retried.
Accepted export uses one attempt and zero retries. The exact 153,600-byte TFT
capture/export is byte-identical, cold recovery admits the same generation 4
read-only with zero physical/blocked writes, and boot total/free/minimum heap is
145,204/70,848/70,700 B. Final cleanup is Home/none/lease 0 with safety armed.
This closes FF-2 and advances focused cadence to 12/15 without a broad matrix.

Receive-only Protocol Workbench physical bound `RB-M239`: exact physical
`1.0.0-dev.351` at firmware source
`91badbfd0eb55e32867c548330fd2eeb1401ddd1` uses 233,600 B static RAM,
3,605,260 B linked flash and 3,605,760/3,671,296 B app/factory images, leaving
588,544 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`d9ac38be505436139db61ed34c0b1db0d81af3f4125ff101063a330761137f48`/
`740ccbdf2d08c11d41e9e393969b13a8db5ce398bdf3b5d920e01f70bf087bf1`/
`d17d32585d12c46f94fc5d96210c6becbf5f24ff4b16733bc551fb22f7b1cca3`/
`7e58eda37ef5cd7831ea055b78730a3904611091177a6cd53059398c7657fc4a`.
Against dev.349, static RAM is unchanged, linked flash grows 1,656 B and
app/factory images grow 1,648 B. The production analyzer still uses its fixed
1 KiB workspace; the retained 67-pulse NEC source exists only in a bounded RAM
HIL fixture and is cleared with the HIL session. Two cursor moves cause zero full
repaints and change only 492/426 pixels in the two declared dirty regions.
Boot total/free/minimum heap remains 145,204/70,848/70,700 B, storage stays
read-only at generation 8/54 observations with zero physical writes, and final
cleanup is Home/none/lease 0 with safety armed. This advances focused cadence to
13/15 without a broad matrix; annotations, comparison and derived decode remain
inside FF-3.

Immutable Protocol Workbench annotation foundation bound `RB-M240`: exact
host/build `1.0.0-dev.352` at firmware source
`3f37150d140e6c4c531a55a59d52738f1e2f2d14` uses 233,600 B static RAM,
3,605,932 B linked flash and 3,606,432/3,671,968 B app/factory images, leaving
588,372 B in the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`c2088eb43d94b4a8fe0acb4e102faefbb4311e85b16f3bdbcc8be7436d5ad76f`/
`a6712b11309061a005c962994ddb2a32a121c984bf39707b39170cf1c25804af`/
`3aeb6357832cd87f7ec602ee101dd52160c8f624f284a895b6f52bc15d57405f`/
`ed5898f9e29ab9272c41843266e655d45d38d83a9ee841f05f32459d5349808c`.
Against dev.351, static RAM is unchanged, linked flash grows 672 B and app/factory
images grow 672 B. The bounded working set is one 88-byte codec payload, one
16-byte manifest, two 24-byte heads and twelve five-byte semantic ranges; it has
no raw Capture copy, heap allocation, worker, queue, radio lease or output path.
Host fault injection accepts atomic fallback and source mismatch rejection. No
hardware was touched; physical heap/TFT/SD acceptance remains dev.351.

Task-first Protocol Workbench annotation bound `RB-M241`: exact physical
`1.0.0-dev.353` at firmware source
`9222f5f98ae3d186335a3db8ff8f0c69d3e4315a` uses 234,024 B static RAM,
3,618,896 B linked flash and 3,619,392/3,684,928 B app/factory images, leaving
574,912 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`f3707c7be6d2a368e6640f9e626e5710f87dda278a8a681954969dfbb38334f9`/
`495aa5168ef1e321024a620bdabf16a5d0f2a9f9d07f048ca30cbab82723cd36`/
`b958ba8029e5fc25c72b580fe553cbb2312f5a31d2655884e34789f5b9b67da2`/
`3b01167ce5266252299213a8ba44db78adb7c5f67c871fd847abf7326b0a7c7c`.
Against dev.352, static RAM grows 424 B and linked flash plus app/factory images
grow 12,964/12,960/12,960 B. The delta funds the allocation-free task controller,
plain EN/RU presentation, bounded dirty-region model and production protected-store
wiring. Physical HIL keeps the retained 67-pulse fixture in RAM only: boot
total/free/minimum heap is 144,780/70,424/70,276 B, range navigation changes 429
pixels and zero outside its three declared regions, product storage remains 8/54
with zero writes, and final cleanup is Home/none/lease 0 with safety armed. This
advances focused cadence to 14/15 without claiming physical annotation persistence.

Protocol comparison and derived-decode foundation bound `RB-M242`: exact
host/build `1.0.0-dev.354` at firmware source
`9c1ca24a155bf79f9f1ecf1d39f31993fed2a48c` uses 234,024 B static RAM,
3,619,684 B linked flash and 3,619,840/3,685,376 B app/factory images, leaving
574,464 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`70b030c5421757ca0e5f641c8bd4a9e18f4155c3a36b07a33f44d303ac6e2ccc`/
`3218a9e33f582d6bf8442ad59ca5bd6aa2c38503c9f6cef525d7ffc3630ca173`/
`21ceb7fca16ea371fa78c50225948636ed924db900036b1cde2e55d5bb83e1f3`/
`4a6889ed26ae547bc0326ef4d5f5fa363f9e33610f022d2a69b2504a37e04210`.
Against dev.353, static RAM is unchanged; linked flash and app/factory images
grow 788/448/448 B and OTA headroom falls 448 B. The host working set is bounded
to two immutable source references, sixteen changed regions, twelve derived
fields, one 228-byte codec payload, one 16-byte manifest and two 24-byte heads;
no raw Capture copy, heap allocation, worker, queue, radio lease or output path
exists. This core is not yet retained by a product screen, so its device-side
lifetime and physical protected-store behavior remain the next FF-3 boundary.

Periodic full checkpoint and repeatable BLE-entry bound `RB-M243`: exact physical
`1.0.0-dev.357` at firmware source
`56e6ebe67b2b4d2e77e28bbf2cf0d29bed17a568` uses 234,976 B static RAM,
3,636,516 B linked flash and 3,637,024/3,702,560 B app/factory images, leaving
557,280 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`dd8f1325c50fce9e5503f41606f7365ccd8495f4ef9a708630f61edd8bc62425`/
`e27f7429e24bcda1b93c26d99b52cc4a1435e073ef158cdcd7fa2e97a0706455`/
`a949f6073f1e016d9d455638e4b7673c70215c7cb85858fb329c20cdbeacc5d4`/
`6da5d4b7e278278d2c669d78ce3d21aadb773da0ddb8be0f3bfca287747939f3`.
Against dev.354, static RAM grows 952 B, linked flash 16,832 B and app/factory
images 17,184/17,184 B; the product delta includes the task-first Protocol
Workbench product wiring from dev.355 plus bounded BLE diagnostics and three
persistent UI compositors. Allocating those compositors before controller startup
keeps both complete passive BLE lifecycles at exactly 143,828/72,412 B total/free
heap after cleanup. The subsequent 21-screen Home/RF, Targets and USB companion
matrices preserve that same warm heap, generation 8/54, zero input errors/drops,
zero storage writes, zero RF TX and final Home/none/lease 0. The historical
`heap_min_free` of 508 B was recorded while NimBLE owned its runtime arena and is
not available allocation headroom; admission continues to require a 72,000 B free
and 28,000 B largest block before controller startup. This periodic regression
bound resets cadence to 0/15 but does not supersede the one-hour release endurance
gate or accept FF-3 real-Capture protected commit/reopen.

Protocol Workbench task/result presentation bound `RB-M244`: exact physical
`1.0.0-dev.358` at firmware source
`738435159bc54aa2f99be2a869a2ccb2a521719f` uses 234,976 B static RAM,
3,637,032 B linked flash and 3,637,536/3,703,072 B app/factory images, leaving
556,768 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`8973dc6035e1b23f67c4e396d3bb1c522aaec7be5d4eb890e14c1c77b53082fb`/
`4125da568c602208b93ba47cd667f8b67d93219cefa32a14650df5463b76cb41`/
`aeedd731d60263dd00a7b5ab270060dbb02f58d68b1fa612df0ca92f91bf45d3`/
`8ba576835bb911ff86bc4546e7f692818433e8870b788aefee631b6aa3c5f171`.
Against dev.357, static RAM is unchanged; linked flash and app/factory images grow
516/512/512 B and OTA headroom falls 512 B. The delta adds role-correct compact
result typography and a physical left-gutter overflow oracle. The focused HIL boot
heap is 143,828/69,472/69,324 B total/free/minimum, captures 14 exact TFT frames,
keeps storage 8/54 with zero writes and finishes Home/none/lease 0. It advances
focused cadence to 1/15 without accepting protected real-Capture persistence.

Protocol Workbench protected-recovery bound `RB-M245`: exact host/build
`1.0.0-dev.359` at firmware source
`3754a91a2ee8752c684e4967467752eaf9c21796` uses 234,976 B static RAM,
3,638,908 B linked flash and 3,639,408/3,704,944 B app/factory images, leaving
554,896 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`ee6db665de5869332af64f94c5b8bdb8462cdcf2e2ff16bb4e1e6474aca66f99`/
`db9bec0463e9e6a6ff2caffa7bc3bc0ba39dd72832ecbf5c20430ecbff5f6b95`/
`517663c996781d5a70e48c7820d995773e3039ac95deb87e6d526fa195f255c3`/
`76c389883a700c8e6a8a4d846db708fa007ccb444514739230857a7d340c37cb`.
Against dev.358, static RAM is unchanged; linked flash and app/factory images grow
1,876/1,872/1,872 B and OTA headroom falls 1,872 B. The delta adds exact
annotation-generation-scoped decode recovery, a read-only product oracle and a
focused persistence runner/checker. Two original-board attempts observed no IR
edges and stopped before any product write; they do not establish a physical heap,
storage or cadence claim. Exact dev.358 therefore remains the focused physical
baseline and cadence remains 1/15.

Local Web search/export bound `RB-M246`: exact host/build `1.0.0-dev.360` at
firmware source `db952ecf45eff4e719c9f15b3bcb86ca017d561f` uses 234,976 B
static RAM, 3,641,328 B linked flash and 3,641,824/3,707,360 B app/factory
images, leaving 552,480 B of actual application-image headroom in the 4 MiB OTA
slot. App/factory/ELF/map SHA-256 values are
`9983f6f466e13466a7341624802669d4bd07f4ea7e4f476ae6f8d41bbddb39bf`/
`b32aae33b236e45f33b5cd6d4435631f4e83c81a77311e5aa6606c4b74e2219c`/
`46d73f9e68c9c23c0576c4cc54e0e88a346660e463f8fc827b42d1614c3ad545`/
`317888d837cc482e65f3e6f8d739a31f0d10795aa0bbbb39491dae2eba9eaa67`.
Against dev.359, static RAM is unchanged; linked flash and app/factory images
grow 2,420/2,416/2,416 B and OTA headroom falls 2,416 B. The immutable local
Web index and application compress from 2,431/10,079 B to 1,174/3,885 B, each
below one 4 KiB response window. The delta adds bounded Target search, useful
detail and canonical SHA-256-bound offline export without an external asset,
board flash or host-network change. Physical HTTP parity, progress and cadence
remain open/unchanged.

Localized task-first Web bound `RB-M247`: exact host/build `1.0.0-dev.361` at
firmware source `39640cf7ca6b29d67404f17daaa2bf6a65c73946` uses 234,976 B
static RAM, 3,644,032 B linked flash and 3,644,528/3,710,064 B app/factory
images, leaving 549,776 B of actual application-image headroom in the 4 MiB OTA
slot. App/factory/ELF/map SHA-256 values are
`b94b0349478210a6dc2e296bca116b36a1be2b46335052f65ba327f2b2b1edff`/
`89b225f33aa47b9385137b418587e71e5a4520ecb066dee996a9f19ee9133024`/
`ee00685e532735351d1f6680c52ed3173d744dd1f6c3fa45f192fc5fe557b984`/
`751030caf14b2c01986a9796d552e199ec7897000215bcadf0fe66a155a25af9`.
Against dev.360, static RAM is unchanged; linked flash and app/factory images
grow 2,704/2,704/2,704 B and OTA headroom falls 2,704 B. Complete EN/RU task
copy and the browser-language switch grow immutable index/application source to
8,963/10,276 B and gzip to 3,501/3,956 B; both compressed responses remain below
the independent 4 KiB bound. The exact production assets pass full host/build
checks and loopback-only mobile visual review without a board, host-network or
radio operation. Physical dedicated-client HTTP parity, progress and cadence stay
open/unchanged.

Field Survey end-to-end bound `RB-M250`: exact physical/build
`1.0.0-dev.366` at firmware source
`48845265fc969ed7062793f85bf8251bec948bcb` uses 234,976 B static RAM,
3,647,128 B linked flash and 3,647,632/3,713,168 B app/factory images,
leaving 546,672 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`b20d8be892133742a14384496d140ef54032526b11d340eeeb127d6c125a7151`/
`4c0d2285b3ff840b6d2b3dd18cf8abd23c8bd4bf0694fa0fd66b70bd1d708a3f`/
`0f4bf17987f688cff4e554768f8a2381030608f6013dbd5785ffa727a7d8cf2a`/
`c03289236aa8c234597f9cb1dc40010c154f3ede73c1695c5b2a01c17af71527`.
Against dev.365, static RAM is unchanged while linked/app/factory sizes shrink
156/160/160 B and OTA headroom grows 160 B. BLE-first Field Survey scheduling
restores a 31,732 B largest internal block at both controller bootstraps, versus
the retained Wi-Fi-first failure at 26,612 B; both visits then complete one
Wi-Fi and one BLE pass with zero pipeline drops. The accepted run writes only
the two explicit visit generations, reopens generation 10/51 read-only with zero
physical writes, and its separate export performs zero radio/storage writes.
This closes focused `WF-14`, moves cadence to 4/15 and does not claim optional
trusted-GPS completion or the broad release matrix.

Wi-Fi Live Companion bound `RB-M251`: exact physical/build `1.0.0-dev.367`
at firmware source `9febce4bb08cdc9965e03133850dcdc9c1259e30` uses 234,976 B
static RAM, 3,649,260 B linked flash and 3,649,760/3,715,296 B app/factory
images, leaving 544,544 B of actual application-image headroom in the 4 MiB
OTA slot. App/factory/ELF/map SHA-256 values are
`42954e66ba4a60cdc213a9c1806bbb9250506662283e67aa9fbe639619492cdc`/
`5f972f09e87e593a6da23519bfb2ca2154138a9ec624cbac07a8c2508fdd4bb0`/
`950fa5e8fe26acbeb80f23ecd08720b9176398a8fe3db8de3a70862c3892198e`/
`8d7ef949a60f8943262b354c14aac7aafe267625f162f3c946e55359586a49a6`.
Against dev.366, static RAM is unchanged while linked/app/factory grow
2,132/2,128/2,128 B and OTA headroom shrinks 2,128 B. Runtime storage is
bounded to 16 captured records with 256-byte frame snapshots: the accepted run
serves 4,076 PCAP bytes across 194 requests, reports 269 capacity drops, and
scrubs all records after cleanup. Boot heap remains 143,828/68,844/25,340 B
total/free/minimum. This closes focused `WF-15`, moves cadence to 5/15 and does
not retain raw packets or claim instrumented physical no-TX.

Scoped Connection bound `RB-M252`: exact physical/build `1.0.0-dev.368` at
firmware/runner source `4f1d92c0c366373f9b33c4cb50c1ddfe47b1a9c4` uses
234,976 B static RAM, 3,652,316 B linked flash and 3,652,816/3,718,352 B
app/factory images, leaving 541,488 B of actual application-image headroom in
the 4 MiB OTA slot. App/factory/ELF/map SHA-256 values are
`b41b12b0c17c52dbf04950dbe4c901e33a02eeb716f0621b22e9ba9a6a1f254c`/
`6d6aa09626592a09ee975d242e0ebe380c9135b98bb4cb6f5013e956819f6e96`/
`2337a0b27084318a7e3268b052d0706e963b52a73402a9a71628c8af15b5d50c`/
`a512d6ab5a60583cc8731803b85dea7e3dc8c9a01a4ec6f35f5e53b617873cba`.
Against dev.367, static RAM is unchanged while linked/app/factory grow
3,056/3,056/3,056 B and OTA headroom shrinks 3,056 B. Physical boot heap is
143,828/69,472/69,324 B total/free/minimum. The accepted run allocates no
credential or network core and never starts SoftAP; exact-CID storage remains
read-only with zero physical writes and cleanup reaches Home/none/lease 0. This
closes `WF-16`/`FUNC-46`, moves cadence to 6/15 and does not claim physical HTTP
payload parity or instrumented no-TX.

Private own-Wi-Fi-identity bound `RB-M253`: exact physical/build
`1.0.0-dev.369` at firmware/runner source
`fa55cd1aeb78cc921e40879f2708e7870ccc351a` uses 235,000 B static RAM,
3,656,388 B linked flash and 3,656,896/3,722,432 B app/factory images,
leaving 537,408 B of actual application-image headroom in the 4 MiB OTA slot.
App/factory/ELF/map SHA-256 values are
`9591e4555dcab9ba26e3e7f3aa33a8454feef63baa6ed21b2a9be27f3f3e65a9`/
`f606ac113ab6e34a6bfd6c0f7369062a60938409eae6e4ff60e6a876ad0c3367`/
`7203f50d0bd02d1a95a86f8e3bf4cbf577e08b71e17b0dded5adcf1151dd4b7e`/
`08786fd7aa7b8fa4db86c6c82a9bea6944406e623115147b14d19817bb54b56c`.
Against dev.368, static RAM grows 24 B; linked/app/factory grow
4,072/4,080/4,080 B and OTA headroom shrinks 4,080 B. Physical boot heap is
143,804/69,448/69,300 B total/free/minimum. Two sequential passive receiver
sessions advance private generation/application counters without failure; raw own
addresses are not retained, exact-CID storage stays read-only, and final cleanup is
Home/none/lease 0 with safe outputs quiescent. This closes `WF-17`, moves cadence
to 7/15 and does not claim synthetic owned-Capture identity, SoftAP execution or
instrumented no-TX.

Owned Wi-Fi password-check no-image-delta bound `RB-M254`: the accepted `WF-11`
journey reuses exact physical/build `1.0.0-dev.369` and therefore keeps the
`RB-M253` firmware resources unchanged: 235,000 B static RAM, 3,656,388 B linked
flash, 3,656,896/3,722,432 B app/factory images and 537,408 B OTA headroom. The
device path retains at most the existing bounded authentication artifact and exports
one 408-byte canonical `WPA*02` record; atomic save, cold reopen and final cleanup
pass. The computer checker is separately bounded to 64 MiB corpus, 1,000,000
candidates and 3,600 seconds, with an exact-hash checkpoint. Retained acceptance
contains no raw export, password or network identity. This closes `WF-11`, moves
cadence to 8/15 and introduces no firmware, heap, storage-schema or OTA delta.

Shared live-list compositor bound `RB-M255`: exact physical/build
`1.0.0-dev.372` at accepted source
`f4cb03580a92ae573f6eb0499f090adc8aa23a6e` uses 235,376 B static RAM,
3,660,700 B linked flash and 3,661,200/3,726,736 B app/factory images,
leaving 533,104 B actual application-image headroom in the 4 MiB OTA slot.
Firmware/factory/ELF/map SHA-256 values are
`e6f4420dc7514f93c09063329bf35fdf887aaa506fef61402df71bfe8ece2dd9`/
`77e5d1bc0df5a7f3565d333c0b9ed791dbaad6a56d1767f380e52c2b38b887e8`/
`78a8d251d3b67c59bea1efca9de249a4d005471f5b72fd3a1fcbecf1a5b8f145`/
`ed17a463841c335ec679a709f39eed9ef807d1a4d061cca92e6598c06ab326fc`.
Against dev.369, static RAM grows 376 B; linked/app/factory grow
4,312/4,304/4,304 B and OTA headroom shrinks 4,304 B while remaining 8,816 B
above the 512 KiB floor. Two complete passive Wi-Fi lifecycles return exactly to
143,428/60,512/18,896 B total/free/minimum heap, so post-warm drift is zero.
Atomic 4-bpp/1-bpp row compositing remains bounded and allocation-free after its
preallocated row buffers; list and detail repaint escape zero chrome pixels.
This moves focused cadence to 9/15 and does not claim instrumented RF silence.

Bounded IR replay foundation bound `RB-M256`: exact host/build
`1.0.0-dev.373` at source
`e124bffa0d838dae1314b786783265fdcb5d3e77` uses 235,760 B static RAM,
3,667,284 B linked flash and 3,667,792/3,733,328 B app/factory images,
leaving 526,512 B actual application-image headroom in the 4 MiB OTA slot.
Firmware/factory/ELF/map SHA-256 are
`91522af7d492dce53d947fa95b527d87c9f2f5a7ef7f4a501e29750eb00643bb`/
`23c534bf86e7747832aa4f2c39a3188a35d080bf9c611ed81152927a878d6d32`/
`0ac7d6467f0d2f42455cba932795151dc7f142b9f1dfbaa33b1373bac2c417f7`/
`8a0b5dfebfb04d764f684053f7e3552d4f6559a898cc48732a78687cd5e7ed99`.
Relative to dev.372, static RAM rises by 384 B, linked flash by 6,584 B and
both app/factory images by 6,592 B. Headroom shrinks by 6,592 B and remains
only 2,224 B above the 512 KiB floor, so subsequent slices must treat image
size as active optimization pressure. The RMT adapter remains one-frame,
loop-zero and allocation-free after initialization. This host checkpoint has
no physical heap, board, output, progress or cadence claim.

Sustained Wi-Fi runtime/watchdog correction bound `RB-M257`: exact physical
`1.0.0-dev.374` at firmware source
`57c7bb5cdf5cdbad2f595c8e1af0699cf5c0e6c8` uses 235,792 B static RAM,
3,669,196 B linked flash and 3,669,696/3,735,232 B app/factory images,
leaving 524,608 B actual application-image headroom in the 4 MiB OTA slot.
Accepted firmware/factory/ELF/map SHA-256 are
`cac4f4df882576bd4784f286cf16b0e2948ce9db36ee98abacfca1f032a7d4bc`/
`c8cc669daa79e82444c0d6619f8a9d93ba676ce2fac443495c4e78f9a7b13b23`/
`006dd7ce41ea58e857078c2c2c6c3e030cdb33a0cf2fb4358af3ec778862906f`/
`09c1f83973fd8855ffd846bd8bb369f45b09b48c9387b2a76a69e80b9f9fa854`.
Relative to dev.373, static RAM rises 32 B, linked flash 1,912 B and both
app/factory images 1,904 B. OTA headroom shrinks 1,904 B and is only 320 B
above the 512 KiB floor, so image-size optimization is now immediate pressure.
Physical heap is 142,756 B total. Wi-Fi Devices reaches 21,512 B free at a
checkpoint and the shared historical minimum reaches 2,980 B under transient
pressure; Networks and both post-warm lifecycle endpoints return to 59,684 B
free with zero drift. Devices advances 1,477 channel hops in 180.122 s and
Networks completes 66 scans in 180.008 s, with zero receiver drops or watchdog
recurrence. The low transient minimum remains tracked under `R-007`; stable
recovery is evidence against a leak, not permission to grow resident memory.

Durable runtime-watchdog journal bound `RB-M258`: exact physical
`1.0.0-dev.376` at firmware/runner source
`7c0bee4292dff8ebedd62c1fa5009d263e662870` uses 236,008 B static RAM,
3,612,980 B linked flash and 3,613,488/3,679,024 B app/factory images,
leaving 580,816 B actual application-image headroom in the 4 MiB OTA slot.
Firmware/factory/ELF/map SHA-256 are
`7f0dbccf345c10333eaf49421f2c9e2d000e7fbb358658e1bd862a22be02d833`/
`07587ad6748ea5a2599053fc0cca7ccff213016d9679bb6764e03d9da719039c`/
`a4923e57639c78537f22b0eb5872e1c6fde8cbbefc9f6e8ae13c026eedb3fa9f`/
`667e007e47df3357522ae3e924c9507067ffa68695afbc733080ee01a167e2e7`.
Compared with dev.374, static RAM rises 216 B while linked flash and the app
image fall 56,216/56,208 B, restoring 56,528 B margin above the 512 KiB OTA
floor. The failed dev.375 incident measured a 4,496 B `writeSd` stack frame and
triggered the 8 KiB loopTask canary under nested FatFS work. Dev.376 reuses one
nothrow heap `SdWriteWorkspace`; disassembly measures 384 B for `writeSd` and
160 B for `exactFile`. Allocation failure is bounded and reported, while the
mandatory NVS journal remains available independently of SD.

One-action Wi-Fi menu-entry bound `RB-M259`: exact physical
`1.0.0-dev.377` at firmware source
`53cc36c4a45fb72cabbf171b8fa828788d776025` uses 236,008 B static RAM,
3,612,708 B linked flash and 3,613,216/3,678,752 B app/factory images,
leaving 581,088 B actual application-image headroom in the 4 MiB OTA slot.
Firmware/factory/ELF/map SHA-256 are
`ec140e78bac945e6d067dfb2ba2707722f13c86a6f32ce061e3bb4fe5507300a`/
`2c1223fc2b283e5177863917aebc1e822cc2abaf75ad54b129362a617d3622b7`/
`555abc7f46c1d7d244a9d45a591274c2eaea04ba068a0afae2649286fcdd27a8`/
`5f37093a792b9550c5f8537fefc12309f16c79ae7875a8eb61817884934455a8`.
Relative to dev.376, static RAM is unchanged while linked flash and app/factory
images each fall 272 B. OTA margin grows 272 B to 56,800 B above the 512 KiB
floor. Physical heap is 142,284 B total: the one-time cold Wi-Fi transition is
66,664 → 59,320 B, consuming 7,344 B within the explicit 8,192 B ceiling; both
post-warm endpoints are exactly 59,320 B free, and the transient minimum is
17,940 B. This focused passive Wi-Fi run touched neither active host Wi-Fi nor
the disconnected Cardputer, performed zero storage writes and advances focused
cadence to 12/15.

Long-idle first-action correction bound `RB-M260`: exact `1.0.0-dev.378` at
firmware source `c4293a4adaabb1c46ca3cc66f84805dd2938a8d3` uses 236,008 B
static RAM, 3,612,752 B linked flash and 3,613,248/3,678,784 B app/factory
images, leaving 581,056 B actual application-image headroom in the 4 MiB OTA
slot. Firmware/factory/ELF/map SHA-256 are
`8c1c0bd62aa4b6807b78153afb6493f6c8e258e4754970467738a23dd85a4e83`/
`ac69d0ea1ba383f60048d1e9147f4ff5b50a7139060a684ab2492e9cee701c08`/
`709c213c5a9f6ef989dd9f38bb7db0f707bfd09093ff87f3230c98cd50ce8a86`/
`269bc7cd5d89f69ec4e9b02fbada6491784976a55612afe6408f3a02238c2505`.
Relative to dev.377, static RAM is unchanged, linked flash rises 44 B and both
app/factory images rise 32 B. OTA margin is 56,768 B above the 512 KiB floor.
The retained physical-key observation covers at least 42,551,505 ms and
8,510,301 valid samples before exactly one successful Select, with zero input
errors, ambiguity, queue drops or hot-path writes. Touch counters are zero, so
this does not advance physical touch acceptance or focused cadence beyond 12/15.

Denied-entry UX bound `RB-M261`: exact `1.0.0-dev.379` at source
`266fea8eb399a9a82ac4d4b0ab4db3d14ffd822a` uses 236,008 B static RAM,
3,613,300 B linked flash and 3,613,808/3,679,344 B app/factory images.
Firmware/factory/ELF/map SHA-256 are
`74137ccd50b15bb503ce57fe875ec10cfffb02501d373ae51716376d0b0c9519`/
`519d3a692390ee6dc3c48b0d98a220003554036bc30e78bf132bbcadbc201dfa`/
`5ac2f1d03bbb70cdeaa50d2bd96d862a99c388c48e1ce302ba134f25a25694a1`/
`abfb24fc073bf7016a0f9789be53eec903a4a5f16fde82a87f1d4dc5106feaba`.
Relative to dev.378, static RAM is unchanged, linked flash grows 548 B and
app/factory images each grow 560 B. App headroom is 580,496 B; the 512 KiB
OTA-floor margin remains 56,208 B. The physical board-03 admission-only delta
has five navigation roundtrips, unchanged credentials and stable idle TFT
pixels/repaint counters, ending Home/none/lease 0. It does not run unlocked
radio applications or establish a new RF heap/endurance baseline.
Focused cadence advances once to 13/15; no full matrix or new RF TX.

Optional first-boot PIN bound `RB-M262`: exact `1.0.0-dev.380`, source
`343119bbd29dc78615a10b32e888c46141a96fce`: static RAM 236008 B,
linked flash 3613400 B, app/factory 3613904/3679440 B. Relative to
 dev.379 RAM is unchanged, linked flash +100 B, app/factory +96 B.
App headroom 580400 B; margin above the 512 KiB OTA floor is 56112 B.
SHA-256 app/factory/ELF/map:
`a0f9483bb31341dd73505b9df09f0f6cfbb8ad312d6bff6c286bca1b76bd2158` /
`5796c8bd981012be309709543c53935df5ed1694497477813b95bd245ac0d7c6` /
`2a41a35a6dc0c29d354667e048b5ee8cdb89c243dc91c2d0ebed302b5ba230e1` /
`657ff877ccadf1a4868de67ebddc0067c3c4771825a9e347853a34755e034803`.
Board-03 retains generation 0, stable idle Lock pixels/repaint counters,
three nRF24/CC1101 RX and Home/none/lease 0 across two resets. Wi-Fi menu
entry passes, but reception is not accepted on unenrolled SD; its failure
is retained. No new RF heap/endurance baseline. Focused cadence is 14/15.

Live browsing without SD `RB-M263`: exact `1.0.0-dev.381`, source
`4d395ec43a2f0df345311fbe51a5a03a00a22b50`. Static RAM 236008 B (+0), linked flash
3613812 B (+412), app/factory 3614320/3679856 B (+416).
OTA headroom 579984 B; margin above 512 KiB floor 55696 B.
SHA-256 app/factory/ELF/map:
`cef80a6d80a00dffd4ab4a5f61138b8a052f523e891d8c057ffd11e3a11653bc` /
`52d1193d4fbf535db07e192b75cd8858b6fface48a0cdc595e70f3e476fde494` /
`2f39fa772fc9536dad4340c979962bd8fea3147089aeda7202567fd61c58c54c` /
`de0637de5da998ad41893a84ccbc3954d66244744b97b7e81e346f5e9cc6d4dc`.
Live Wi-Fi without SD admission: networks/detail, device frames, all 13 channels; three equal heap endpoints 142284/61000 B, PIN generation 0 and zero SD operations/drops. Cold BLE receives 32 devices; warm BLE safely rejects largest block 14324 < 28000 B. Partial acceptance, not full matrix.
Full host suite passes. Cadence 15/15; broad physical matrix is due, not accepted. Memory reserve unchanged, PSRAM not enabled.
