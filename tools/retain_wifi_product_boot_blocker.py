#!/usr/bin/env python3
"""Retain a privacy-minimal blocked two-product-DIV deployment, never a pass."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from esp_app_identity import app_elf_sha256, app_elf_sha256_from_bytes


def retain_console_timeout(folder, deploy_log):
    """Keep the one-retry/ROM-entry incident distinct from other startup failures."""
    image = (folder / 'firmware.bin').read_bytes()
    logs = {name: (folder / name).read_bytes() for name in (
        'source-boot.log', 'source-post-deploy-probe.log',
        'receiver-post-deploy-probe.log', 'source-one-reset.log')}
    logs[deploy_log.name] = deploy_log.read_bytes()
    deploy = logs[deploy_log.name].decode().splitlines()
    writes = [line for line in deploy if line.startswith('Wrote ')]
    verified = 'Hash of data verified.'
    timeout = 'TimeoutError: timed out synchronizing the firmware console'
    if (len(writes) != 1 or not re.match(
            rf'Wrote {len(image)} bytes .* at 0x00010000\b', writes[0]) or
            deploy.count(verified) != 1 or deploy[-1] != timeout or
            deploy.index(writes[0]) >= deploy.index(verified)):
        raise ValueError('expected one app write, verification, then a console timeout')
    if logs['source-post-deploy-probe.log'] or logs['source-one-reset.log']:
        raise ValueError('not a silent-console case; inspect new evidence')
    records = [json.loads(line) for line in logs['receiver-post-deploy-probe.log'].splitlines()
               if line.strip()]
    receiver = records[-1] if records else {}
    if (receiver.get('schema') != 'leshy.ui.v1' or receiver.get('kind') != 'state' or
            receiver.get('page') != 'home' or receiver.get('lease_mask') != 0 or
            receiver.get('safety_latched') is not False):
        raise ValueError('receiver not verified idle')
    boot = logs['source-boot.log'].strip().splitlines()
    if (len(boot) < 3 or not boot[1].startswith(b'ESP-ROM:esp32s3-') or
            not re.fullmatch(rb'entry 0x[0-9a-fA-F]+', boot[-1]) or
            any(line.startswith((b'{', b'ESP-ROM:', b'entry ')) for line in boot[2:-1])):
        raise ValueError('expected a retry followed by one ROM boot ending at entry')
    retry = json.loads(boot[0])
    if (retry.get('schema') != 'leshy.storage.product_boot_retry.v1' or
            retry.get('kind') != 'restart' or retry.get('reason') != 'transient_missing_media' or
            retry.get('completed_attempts') != 1 or retry.get('next_attempt') != 2 or
            retry.get('cleanup_complete') is not True or retry.get('owned_after') != 0 or
            retry.get('blocked_write_attempts') != 0):
        raise ValueError('missing clean boot-retry evidence')
    return dict(schema='leshy.wifi_product_boot.console_timeout.v2', status='blocked',
        two_board_acceptance=False, application_runtime_verified=False,
        app_elf_sha256=app_elf_sha256_from_bytes(image),
        image_sha256=hashlib.sha256(image).hexdigest(), image_bytes=len(image),
        verified_flash_writes=1, observed_sd_retry_attempts=[retry['completed_attempts']],
        source_post_flash_state='unknown',
        receiver_state={key:receiver[key] for key in ('page','lease_mask','safety_latched')},
        cause='Unknown. The boot log ends at ROM entry after a missing-media retry.',
        private_log_sha256={name: hashlib.sha256(raw).hexdigest() for name, raw in logs.items()},
        limits='The write log matches the candidate length only. Empty logs cannot prove a reset, '
               'its duration, or the final radio state. No hardware acceptance.')


def retain(before, after):
    def records(path):
        result = []
        for line in path.read_text().splitlines():
            try:
                value = json.loads(line)
                if isinstance(value, dict): result.append(value)
            except ValueError:
                pass
        return result

    observed = records(before / "source-postdeploy-safety.log")
    boot = next(v for v in observed if v.get("schema") == "leshy.boot.v1")
    safety = next(v for v in observed if v.get("schema") == "leshy.safety.v1")
    identity = app_elf_sha256(before / "firmware.bin")
    assert boot["app_elf_sha256"] == identity
    assert safety["watchdog_journal_app_elf_sha256"] == identity
    assert safety["latched"] and safety["reason"] == "runtime_watchdog"
    assert safety["watchdog_trace_valid"] and safety["watchdog_journal_nvs_verified"]
    assert safety["runtime_owner"] == "none" and safety["lease_mask"] == 0
    assert safety["buzzer_inactive"] and safety["nrf_ce_inactive"]
    retry = records(before / "source-clear-boot.log")
    attempts = [v["completed_attempts"] for v in retry
                if v.get("schema") == "leshy.storage.product_boot_retry.v1"]
    assert attempts == [1, 2, 3, 4]
    failed = (after / "source-deploy.log").read_text()
    assert "Failed to connect to ESP32-S3: No serial data received." in failed
    assert "Writing at" not in failed and "Hash of data verified" not in failed
    assert "'ready_ms': None" in (after / "source-usb-recovery.log").read_text()
    names = [before / n for n in (
        "deploy.log", "source-postdeploy-safety.log", "source-clear-boot.log",
        "source-clear-boot-continuation.log", "source-final-read.log")]
    names += [after / n for n in ("source-deploy.log", "source-usb-recovery.log")]
    return {
        "schema": "leshy.wifi_product_boot.blocker.v1", "status": "blocked",
        "two_board_acceptance": False, "test_network_started": False,
        "installed_source_version": boot["version"], "app_elf_sha256": identity,
        "image_sha256": hashlib.sha256((before / "firmware.bin").read_bytes()).hexdigest(),
        "retained_stop": {k: safety[k] for k in (
            "reason", "reset_reason_code", "watchdog_trip_stage",
            "watchdog_triggered_cpu_mask", "watchdog_incident_sequence",
            "watchdog_journal_nvs_verified", "watchdog_journal_sd_write_attempted",
            "runtime_owner", "lease_mask", "buzzer_inactive", "nrf_ce_inactive")},
        "observed_sd_retry_attempts": attempts,
        "followup_app_elf_sha256": app_elf_sha256(after / "firmware.bin"),
        "followup_image_sha256": hashlib.sha256((after / "firmware.bin").read_bytes()).hexdigest(),
        "followup_written": False, "receiver_unchanged_version": "1.0.0-dev.385",
        "cause": "unconfirmed: startup Task-WDT; later SD retries and unresponsive USB",
        "limits": "Follow-up adds startup-stage logging and a completed-recovery feed; neither its boot nor the AP role is physically accepted. No new feature/cadence credit.",
        "private_log_sha256": {str(p.parent.name + "/" + p.name):
            hashlib.sha256(p.read_bytes()).hexdigest() for p in names},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path)
    parser.add_argument("--after", type=Path)
    parser.add_argument("--timeout-run", type=Path)
    parser.add_argument("--deploy-log", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.timeout_run and args.deploy_log and not (args.before or args.after):
        result = retain_console_timeout(args.timeout_run, args.deploy_log)
    elif args.before and args.after and not (args.timeout_run or args.deploy_log):
        result = retain(args.before, args.after)
    else: parser.error('use --before/--after or --timeout-run/--deploy-log')
    with args.output.open("x") as output:
        output.write(json.dumps(result, indent=2) + "\n")
    print("retained blocked deployment; no HIL acceptance")
