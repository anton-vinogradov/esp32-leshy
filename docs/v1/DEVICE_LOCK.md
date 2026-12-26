# Device Lock contract

*Read in: **English** · [Русский](DEVICE_LOCK.ru.md)*

Device Lock is the local security boundary for protected settings, secrets,
saved evidence, export, backup and companion access. It must never disable Stop,
panic, cleanup, update recovery or a destructive factory reset.

## Current implementation boundary

Exact physical `1.0.0-dev.278` accepts the responsive on-device status/PIN editor
and watchdog-cooperative production PBKDF2 path over the dev.277 foundation. Exact
physical `1.0.0-dev.280` accepts isolated PIN enrollment, cold locked restore and
reset-resistant retry. Exact physical `1.0.0-dev.281` then accepts all five wrong
attempts through cold-restored `recovery_only`, the complete protected-deny/safe-allow
operation matrix, an opaque real Library launch denial, content-free export denial,
non-destructive reset preview, erase-before-credential destructive recovery and
explicit fixture cleanup. Exact physical `1.0.0-dev.283` adds authenticated encrypted
product storage: a PIN-wrapped random data key, chunked `LENC` AES-256-GCM files,
path/header/chunk binding, ciphertext separation, exact-size validation and
authenticated read-only cold reopen. These checks cover storage and PIN handling.
The [remaining checks](STATUS.md#work-plan) include screen privacy and the
lock overlay during an ongoing Capture, with Stop available. Power loss and
update recovery still require release tests. Exact physical
`1.0.0-dev.331` adds and accepts an owner-visible, separately confirmed
**Disable PIN** transition. It preserves the exact protected-data key and existing
ciphertext, exposes the resulting state, survives cold restore and permits later
PIN re-enrollment over the same data.

## User contract

- Under [ADR-007](adr/ADR-007-optional-device-lock.md), PIN is optional from first
  boot on a genuinely virgin device after successful local key initialization.
  No-PIN mode provides no PIN-based protection against possession of the device;
  existing, missing-expected or corrupt credentials can never be skipped.
- The owner may choose a 6–12 digit local PIN. Repeated and simple ascending or
  descending sequences are rejected.
- The raw PIN is never persisted, logged, exported or retained by Device Lock.
- After a successful unlock, the owner can choose **Disable PIN** and confirm it on
  a separate screen. The transition removes only the PIN credential: protected data
  and its exact data key remain intact and accessible. A new PIN can be enrolled later.
- Unlock is volatile: it expires after 10 minutes idle, after 30 minutes total,
  on clock rollback, reset, update/recovery or another system boundary.
- A wrong PIN is durably counted before another attempt is admitted. Delays are
  5 seconds, 15 seconds, 60 seconds and 5 minutes; the fifth failure enters
  destructive-recovery-only state. Resetting cannot shorten a delay.
- Recovery never reveals protected content. It erases protected data first and
  clears the credential and provisioned latch only after that erase is durable.
  Any partial failure stays locked.

## States

| State | Meaning | Protected access |
|---|---|---|
| `unconfigured` | no credential ever published; local key successfully initialized | allowed without PIN; denied before initialization |
| `disabled` | owner explicitly removed PIN protection; exact local data key retained | allowed without PIN |
| `locked` | valid credential, attempt allowed | denied |
| `retry_delay` | persistent failed attempt, timer running | denied |
| `recovery_only` | five failed attempts | destructive recovery only |
| `unlocked` | bounded volatile owner session | allowed by operation policy |
| `fault` | missing expected, corrupt or unavailable security state | denied |

Status, Lock, Stop, panic, cleanup, update recovery and confirmed factory reset
remain available in every state. Protected UI/evidence, secret reads, export,
backup, companion and sensitive settings permit initialized `unconfigured`,
`unlocked` or explicit `disabled` mode. Their independent target/transport/
storage/strong-authentication admission rules still apply.

## Credential and storage

- verifier: PBKDF2-HMAC-SHA-256, 120,000 iterations;
- salt: 16 bytes from the ESP32-S3 hardware RNG;
- verifier: 32 bytes, compared in constant time;
- record: fixed 128-byte little-endian `LDLK` schema v2 with generation, persistent
  failure count, wrapped data-key material, reserved-byte validation and CRC32
  transport-corruption check;
- storage: NVS namespace `leshy1-lock`, credential `credential.v2`, bootstrap key
  `data-key.v1`, independent `enrolled.v1` latch and explicit `disabled.v1` latch;
- publication order: credential commit, then latch commit;
- disable order: publish disabled latch and exact bootstrap data key, then remove
  credential and enrolled latch; every interrupted intermediate state fails closed;
- destructive clear order: protected data, credential commit, then latch commit.

The latch distinguishes a genuinely virgin device from a missing expected
credential. It cannot defeat a complete physical flash erase. Protection against
offline reading of stored evidence uses a random 256-bit data key. Before PIN setup,
that key is bootstrapped in NVS so normal product storage is encrypted immediately.
PIN configuration derives independent verifier and wrapping-key domains from the
120,000-round PBKDF2 master, wraps the data key with AES-256-GCM, durably publishes
the v2 credential and erases the bootstrap copy. Lock, reset, watchdog and update
boundaries erase the volatile data-key copy. Protected Session files use a disjoint
`enc-` namespace and a 32-byte `LENC` header; each 256-byte plaintext chunk has its
own nonce and 16-byte authentication tag, with file path, header and chunk index in
the AAD. Legacy plaintext files are never interpreted as encrypted heads.

Physical persistence HIL uses the separate disposable namespace
`leshy1-lock-hil`. Every boot defaults to the product namespace; a surviving HIL
fixture only raises `cleanup_required` and prevents the HIL session from ending
until explicit cleanup. The runner never reads or copies the whole NVS partition,
never writes or erases `leshy1-lock`, wipes the ephemeral PIN buffer, and proves a
virgin product state again after a final cold boot.

## Evidence gates

1. `done` — pure state machine, retry/recovery negatives, record corruption,
   production crypto/NVS build and read-only boot restore (`dev.277`).
2. `done` — physical non-persistent status/PIN editor, two exact production KDFs,
   cooperative watchdog scheduling, incremental repaint and zero credential/storage/
   radio mutation (`dev.278`).
3. `done` — physical PIN enrollment, cold credential restore, reset-resistant
   5/15-second retry delay and explicit isolated-fixture cleanup (`dev.280`).
4. `done` — physical fifth-attempt `recovery_only`, cold restore, destructive
   recovery ordering, safe-operation matrix and real protected UI/export denial
   without returned content (`dev.281`).
5. `done` — authenticated-encryption key envelope, encrypted product storage,
   physical ciphertext separation and authenticated exact-CID cold reopen (`dev.283`).
6. `done` — separately confirmed physical PIN disable, exact data-key continuity,
   cold disabled restore, exact-CID protected reopen and tested later re-enrollment
   (`dev.331`).
7. `planned` — destructive recovery/power-cut matrix, signed update/recovery
   interaction, privacy review and release HIL.
