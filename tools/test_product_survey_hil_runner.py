#!/usr/bin/env python3

from __future__ import annotations

import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from typing import Any
from unittest.mock import patch


def load_tool(filename: str, module_name: str) -> Any:
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


RUNNER = load_tool("run_1x_product_survey_hil.py", "product_survey_hil_runner")
VERIFIER = load_tool(
    "verify_1x_product_survey_bundle.py", "product_survey_bundle_verifier"
)
CID = "FE343253440000002000000055019CB7"


class ProductSurveyHilRunnerTests(unittest.TestCase):
    def test_flash_accounting_requires_completed_write(self) -> None:
        source = Path(RUNNER.__file__).read_text(encoding="utf-8")
        self.assertIn("flash_completed = False", source)
        self.assertIn(
            "flash_candidate(args.port, candidate, args.flash_offset, args.flash_baud)\n"
            "            flash_completed = True",
            source,
        )
        self.assertIn('"flashed": flash_completed', source)
        self.assertNotIn('"flashed": args.flash', source)
        self.assertIn(
            '(flash_completed or args.reuse_exact_flash) and not failures',
            source,
        )
        self.assertIn('"reuse_exact" if args.reuse_exact_flash else "none"', source)

    def test_boot_acceptance_requires_bounded_input_probe_accounting(self) -> None:
        ready = {
            "version": "test", "app_elf_sha256": "a" * 64,
            "buzzer_inactive": True, "input_detected": True,
            "input_probe_attempts": 2,
            "input_probe_transient_retries": 1,
        }
        recovery = {
            "status": "admitted", "enrolled": True,
            "expected_fingerprint": CID, "observed_fingerprint": CID,
            "fingerprint_matched": True, "mounted_read_only": True,
            "read_only_guaranteed": True, "blocked_write_attempts": 0,
            "catalog_admitted": True, "cleanup_complete": True,
            "physical_write_calls": 0, "generation": 1,
            "attempts": 1, "transient_retries": 0,
        }
        self.assertEqual(
            [], RUNNER.boot_failures(ready, recovery, "test", "a" * 64, CID)
        )
        ready["input_probe_transient_retries"] = 0
        self.assertTrue(
            RUNNER.boot_failures(ready, recovery, "test", "a" * 64, CID)
        )

    def test_running_acceptance_requires_exact_real_bounded_accounting(self) -> None:
        state = {
            "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
            "survey_simulated": False, "survey_persistent": True,
            "survey_workflow_state": "running", "survey_pipeline_status": "drained",
            "survey_product_status": "running", "survey_product_backend_open": False,
            "survey_product_storage_mounted": False,
            "survey_product_store_status": "permitted",
            "survey_product_admission_status": "permitted",
            "survey_product_expected_cid": CID,
            "survey_product_observed_cid": CID,
            "survey_product_identity_status": "valid",
            "survey_product_identity_attempts": 1,
            "survey_product_identity_transient_retries": 0,
            "survey_scan_status": "valid", "survey_scan_rejected": 0,
            "survey_scan_dropped": 0, "survey_dropped": 0,
            "survey_queue_depth": 0, "survey_product_cleanup_complete": False,
            "survey_observations": 17, "survey_scan_accepted": 10,
            "survey_ble_scan_accepted": 7,
            "survey_forwarded": 17, "survey_product_cached_free_bytes": 2_000_000,
            "survey_product_capacity_bytes": 4_000_000,
            "survey_product_worker_ready": True,
            "survey_product_source_active": True,
            "survey_product_scan_cycles": 1,
            "survey_product_start_action_us": 250,
        }
        self.assertEqual([], RUNNER.running_failures(state, CID))
        state["survey_product_observed_cid"] = "0" * 32
        state["survey_scan_dropped"] = 1
        self.assertEqual(2, len(RUNNER.running_failures(state, CID)))

    def test_commit_and_recovery_require_next_exact_generation(self) -> None:
        committed = {
            "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
            "survey_workflow_state": "result", "survey_workflow_status": "committed",
            "survey_pipeline_status": "committed", "survey_product_status": "committed",
            "survey_product_backend_open": False,
            "survey_product_storage_mounted": False,
            "survey_product_cleanup_complete": True,
            "survey_product_source_active": False,
            "survey_product_stop_action_us": 300,
            "library_persistent": True, "library_simulated": False,
            "survey_generation": 8, "library_generation": 8,
        }
        self.assertEqual([], RUNNER.committed_failures(committed, 7))
        committed["survey_generation"] = 9
        self.assertTrue(RUNNER.committed_failures(committed, 7))

    def test_running_detail_back_preserves_session_and_meets_budget(self) -> None:
        detail = {
            "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
            "survey_view": "detail", "survey_workflow_state": "running",
            "survey_running": True, "survey_observations": 17,
            "survey_product_backend_open": False,
            "survey_product_storage_mounted": False,
            "survey_product_cleanup_complete": False,
            "survey_product_source_active": True,
            "survey_product_scan_cycles": 2,
        }
        self.assertEqual([], RUNNER.detail_failures(detail, 17, 2))
        detail["survey_running"] = False
        self.assertTrue(RUNNER.detail_failures(detail, 17, 2))

        list_state = {
            "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
            "survey_view": "list", "survey_workflow_state": "running",
            "survey_running": True, "survey_observations": 17,
            "survey_product_backend_open": False,
            "survey_product_storage_mounted": False,
            "survey_product_cleanup_complete": False,
            "survey_product_source_active": True,
        }
        self.assertEqual(
            [], RUNNER.list_after_detail_failures(list_state, 17, 99.5)
        )
        self.assertTrue(
            RUNNER.list_after_detail_failures(list_state, 17, 150.1)
        )

    def test_release_pause_is_stable_and_radio_inactive(self) -> None:
        paused = {
            "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
            "survey_view": "list", "survey_filter_focused": True,
            "survey_workflow_state": "running", "survey_running": True,
            "survey_product_status": "paused",
            "survey_product_backend_open": False,
            "survey_product_storage_mounted": False,
            "survey_product_cleanup_complete": False,
            "survey_product_source_active": False,
            "survey_scan_rejected": 0, "survey_scan_dropped": 0,
            "survey_ble_scan_rejected": 0, "survey_ble_scan_dropped": 0,
            "survey_dropped": 0, "survey_queue_depth": 0,
            "survey_observations": 17, "survey_product_scan_cycles": 1,
        }
        self.assertEqual([], RUNNER.paused_failures(paused, 17, 1))
        paused["survey_view"] = "detail"
        paused["survey_filter_focused"] = False
        self.assertEqual(
            [], RUNNER.paused_detail_failures(paused, 17, 1)
        )
        paused["survey_product_source_active"] = True
        self.assertTrue(RUNNER.paused_detail_failures(paused, 17, 1))

    def test_release_cycle_accepts_complete_auto_paused_state(self) -> None:
        paused = {
            "page": "survey", "runtime_owner": "wifi", "lease_mask": 15,
            "survey_view": "list", "survey_workflow_state": "running",
            "survey_running": True, "survey_observations": 54,
            "survey_product_scan_cycles": 1,
            "survey_product_status": "paused",
            "survey_product_backend_open": False,
            "survey_product_storage_mounted": False,
            "survey_product_cleanup_complete": False,
            "survey_product_source_active": False,
            "survey_simulated": False, "survey_persistent": True,
            "survey_pipeline_status": "drained",
            "survey_product_store_status": "permitted",
            "survey_product_admission_status": "permitted",
            "survey_product_expected_cid": CID,
            "survey_product_observed_cid": CID,
            "survey_product_identity_status": "valid",
            "survey_product_identity_attempts": 1,
            "survey_product_identity_transient_retries": 0,
            "survey_product_worker_ready": True,
            "survey_scan_status": "valid", "survey_scan_accepted": 24,
            "survey_scan_rejected": 0, "survey_scan_dropped": 0,
            "survey_ble_scan_accepted": 30,
            "survey_ble_scan_rejected": 0, "survey_ble_scan_dropped": 0,
            "survey_forwarded": 54, "survey_dropped": 0,
            "survey_queue_depth": 0,
        }
        self.assertEqual(
            [], RUNNER.paused_cycle_failures(paused, CID, "wifi")
        )
        paused["survey_forwarded"] = 53
        self.assertTrue(RUNNER.paused_cycle_failures(paused, CID, "wifi"))

    def test_paused_browser_accepts_filter_or_coherent_row_focus(self) -> None:
        browser = {
            "view": "list", "filter": "all", "draft_filter": "all",
            "filter_focused": True, "total": 51, "visible": 51,
            "selected": False, "selected_radio": "none", "selection": 0,
            "history_valid": False, "history_samples": 0,
            "history_retained": 0, "history_latest_rssi_dbm": 0,
            "history_min_rssi_dbm": 0, "history_max_rssi_dbm": 0,
            "radio_touched": False, "storage_touched": False,
            "read_only_query": True,
        }
        self.assertEqual([], RUNNER.paused_browser_failures(browser, 51))

        browser.update({
            "filter_focused": False, "selected": True,
            "selected_radio": "wifi", "history_valid": True,
            "history_samples": 2, "history_retained": 2,
            "history_latest_rssi_dbm": -72,
            "history_min_rssi_dbm": -80,
            "history_max_rssi_dbm": -65,
        })
        self.assertEqual([], RUNNER.paused_browser_failures(browser, 51))
        browser["selection"] = 51
        self.assertTrue(RUNNER.paused_browser_failures(browser, 51))

    def test_library_export_requires_current_field_visit_identity(self) -> None:
        artifact = {
            "status": "valid", "generation": 176,
            "integrity": "valid", "persistent": True,
            "simulated": False, "storage_backend": "persistent_media",
            "radio_touched": False,
            "session": {
                "id": "field-visit-live", "observations": 51, "dropped": 0,
            },
        }
        self.assertEqual([], RUNNER.export_failures(artifact, 176, 51))
        artifact["session"]["id"] = "product-passive-live"
        self.assertTrue(RUNNER.export_failures(artifact, 176, 51))

    def test_corrected_oracle_recheck_is_pinned_to_exact_failure_and_runner(self) -> None:
        run = {
            "passed": False, "gate_eligible": False,
            "failures": list(VERIFIER.CORRECTED_ORACLE_FAILURES),
            "runner_source_sha256": VERIFIER.CORRECTED_ORACLE_RUNNER_SHA256,
        }
        self.assertTrue(VERIFIER.is_corrected_oracle_run(run))
        run["runner_source_sha256"] = "0" * 64
        self.assertFalse(VERIFIER.is_corrected_oracle_run(run))
        run["runner_source_sha256"] = VERIFIER.CORRECTED_ORACLE_RUNNER_SHA256
        run["failures"].append("another failure")
        self.assertFalse(VERIFIER.is_corrected_oracle_run(run))

    def test_boot_parser_ignores_noise_and_keeps_product_record(self) -> None:
        raw = (
            b"noise\n"
            b'{"schema":"leshy.storage.product_boot_recovery.v1",'
            b'"kind":"state","generation":3}\n'
            b'{"schema":"leshy.boot.v1","kind":"ready","version":"x"}\n'
        )
        ready, recovery = RUNNER.parse_boot_records(raw)
        self.assertEqual("x", ready["version"])
        self.assertEqual(3, recovery["generation"])

    def test_reset_capture_retries_first_empty_then_keeps_success(self) -> None:
        successful_raw = (
            b'{"schema":"leshy.storage.product_boot_recovery.v1",'
            b'"kind":"state","generation":166}\n'
            b'{"schema":"leshy.boot.v1","kind":"ready","version":"x"}\n'
        )
        reset_module = types.ModuleType("capture_1x_boot")
        reset_module.reset_and_capture_reconnecting = unittest.mock.Mock(
            side_effect=[
                (b"", None, 1, 2),
                (successful_raw, 417.5, 1, 1),
            ]
        )
        with tempfile.TemporaryDirectory() as directory, patch.dict(
                sys.modules, {"capture_1x_boot": reset_module}):
            output = Path(directory)
            ready, recovery, timing = RUNNER.reset_capture(
                "/dev/test", output, "boot-after", 1.0,
                maximum_attempts=2,
            )
            self.assertEqual(b"", (output / "boot-after.attempt-1.ndjson").read_bytes())
            self.assertEqual(
                successful_raw,
                (output / "boot-after.attempt-2.ndjson").read_bytes(),
            )
            self.assertEqual(
                successful_raw, (output / "boot-after.ndjson").read_bytes()
            )
        self.assertEqual("x", ready["version"])
        self.assertEqual(166, recovery["generation"])
        self.assertEqual(2, timing["capture_attempts"])
        self.assertEqual(1, timing["capture_transient_retries"])
        self.assertEqual(
            ["attempt 1: missing ready,recovery marker(s)"],
            timing["capture_errors"],
        )
        self.assertEqual(2, len(timing["attempt_records"]))
        self.assertFalse(timing["attempt_records"][0]["ready_present"])
        self.assertTrue(timing["attempt_records"][1]["recovery_present"])

    def test_reset_capture_exhausts_two_empty_attempts_fail_closed(self) -> None:
        reset_module = types.ModuleType("capture_1x_boot")
        reset_module.reset_and_capture_reconnecting = unittest.mock.Mock(
            side_effect=[(b"", None, 1, 2), (b"", None, 1, 2)]
        )
        with tempfile.TemporaryDirectory() as directory, patch.dict(
                sys.modules, {"capture_1x_boot": reset_module}):
            output = Path(directory)
            ready, recovery, timing = RUNNER.reset_capture(
                "/dev/test", output, "boot-after", 1.0,
                maximum_attempts=2,
            )
            self.assertEqual(b"", (output / "boot-after.ndjson").read_bytes())
            self.assertTrue((output / "boot-after.attempt-1.ndjson").is_file())
            self.assertTrue((output / "boot-after.attempt-2.ndjson").is_file())
        self.assertEqual({}, ready)
        self.assertEqual({}, recovery)
        self.assertEqual(2, timing["capture_attempts"])
        self.assertEqual(1, timing["capture_transient_retries"])
        self.assertEqual(2, len(timing["capture_errors"]))
        self.assertEqual(2, len(timing["attempt_records"]))
        self.assertEqual(
            2,
            reset_module.reset_and_capture_reconnecting.call_count,
        )

    def test_reset_capture_can_accept_ready_then_query_recovery(self) -> None:
        ready_only_raw = (
            b'{"schema":"leshy.boot.v1","kind":"ready","version":"x"}\n'
        )
        reset_module = types.ModuleType("capture_1x_boot")
        reset_module.reset_and_capture_reconnecting = unittest.mock.Mock(
            return_value=(ready_only_raw, 417.5, 1, 1)
        )
        with tempfile.TemporaryDirectory() as directory, patch.dict(
                sys.modules, {"capture_1x_boot": reset_module}):
            output = Path(directory)
            ready, recovery, timing = RUNNER.reset_capture(
                "/dev/test", output, "cold-ready", 1.0,
                maximum_attempts=2, require_recovery_marker=False,
            )
            self.assertEqual(
                ready_only_raw, (output / "cold-ready.ndjson").read_bytes()
            )
        self.assertEqual("x", ready["version"])
        self.assertEqual({}, recovery)
        self.assertEqual(1, timing["capture_attempts"])
        self.assertEqual(0, timing["capture_transient_retries"])
        self.assertEqual([], timing["capture_errors"])
        self.assertFalse(timing["recovery_present"])
        self.assertEqual(
            1,
            reset_module.reset_and_capture_reconnecting.call_count,
        )

    def test_cid_autodiscovery_requires_exact_admitted_enrollment(self) -> None:
        recovery = {
            "status": "admitted", "enrolled": True,
            "expected_fingerprint": CID, "observed_fingerprint": CID,
            "fingerprint_matched": True,
        }
        self.assertEqual(CID, RUNNER.resolve_expected_cid(None, recovery))
        recovery["observed_fingerprint"] = "0" * 32
        with self.assertRaisesRegex(ValueError, "admitted exact-card"):
            RUNNER.resolve_expected_cid(None, recovery)

    def test_best_effort_cleanup_backs_out_of_live_detail(self) -> None:
        states = [
            {
                "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
                "survey_view": "detail", "survey_product_status": "running",
                "survey_product_backend_open": False,
                "survey_product_storage_mounted": False,
                "survey_product_source_active": True,
            },
            {
                "page": "survey", "runtime_owner": "survey", "lease_mask": 15,
                "survey_view": "list", "survey_product_status": "running",
                "survey_product_backend_open": False,
                "survey_product_storage_mounted": False,
                "survey_product_source_active": True,
            },
            {
                "page": "home", "runtime_owner": "none", "lease_mask": 0,
                "survey_product_backend_open": False,
                "survey_product_storage_mounted": False,
                "survey_product_source_active": False,
            },
        ]
        current = {"value": states[0]}

        def fake_query(*_: Any, **__: Any) -> dict[str, Any]:
            return current["value"]

        def fake_action(_: Any, name: str) -> dict[str, Any]:
            self.assertEqual("back", name)
            current["value"] = (
                states[1] if current["value"] is states[0] else states[2]
            )
            return current["value"]

        with patch.object(RUNNER, "query", side_effect=fake_query), patch.object(
                RUNNER, "action", side_effect=fake_action):
            cleanup = RUNNER.best_effort_cleanup(object(), timeout=0.5)
        self.assertTrue(cleanup["complete"])
        self.assertEqual(2, len(cleanup["actions"]))

    def test_best_effort_cleanup_ignores_stale_survey_cancelling_for_wifi(
            self) -> None:
        states = [
            {
                "page": "survey", "runtime_owner": "wifi", "lease_mask": 3,
                "survey_product_status": "cancelling",
                "survey_product_backend_open": False,
                "survey_product_storage_mounted": False,
                "survey_product_source_active": False,
            },
            {
                "page": "home", "runtime_owner": "none", "lease_mask": 0,
                "survey_product_status": "cancelling",
                "survey_product_backend_open": False,
                "survey_product_storage_mounted": False,
                "survey_product_source_active": False,
            },
        ]
        current = {"index": 0}

        def fake_query(*_: Any, **__: Any) -> dict[str, Any]:
            return states[current["index"]]

        def fake_action(_: Any, name: str) -> dict[str, Any]:
            self.assertEqual("back", name)
            current["index"] = 1
            return states[1]

        with patch.object(RUNNER, "query", side_effect=fake_query), patch.object(
                RUNNER, "action", side_effect=fake_action):
            cleanup = RUNNER.best_effort_cleanup(object(), timeout=0.5)
        self.assertTrue(cleanup["complete"])
        self.assertEqual(1, len(cleanup["actions"]))

    def test_return_home_after_commit_accepts_nested_result_stack(self) -> None:
        states = [
            {
                "page": "survey", "runtime_owner": "wifi", "lease_mask": 15,
                "survey_workflow_state": "result", "survey_view": "detail",
            },
            {
                "page": "survey", "runtime_owner": "wifi", "lease_mask": 15,
                "survey_workflow_state": "setup", "survey_view": "list",
            },
            {"page": "home", "runtime_owner": "none", "lease_mask": 0},
        ]
        current = {"index": 0}

        def fake_query(*_: Any, **__: Any) -> dict[str, Any]:
            return states[current["index"]]

        def fake_action(_: Any, name: str) -> dict[str, Any]:
            self.assertEqual("back", name)
            current["index"] += 1
            return states[current["index"]]

        trace: list[dict[str, Any]] = []
        with patch.object(RUNNER, "query", side_effect=fake_query), patch.object(
                RUNNER, "action", side_effect=fake_action):
            final = RUNNER.return_home_after_commit(object(), trace)
        self.assertEqual("home", final["page"])
        self.assertEqual(states[1:], trace)

    def test_wait_ui_state_times_out_with_last_state(self) -> None:
        with patch.object(RUNNER, "query", return_value={"page": "survey"}), \
                patch.object(RUNNER.time, "sleep", return_value=None):
            with self.assertRaisesRegex(TimeoutError, "last state"):
                RUNNER.wait_ui_state(
                    object(), lambda state: state.get("page") == "home",
                    0.001, "not home"
                )

    def test_focus_start_uses_public_plan_navigation(self) -> None:
        states = [
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "plan", "survey_setup_selection": 0,
            },
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "plan", "survey_setup_selection": 1,
            },
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "plan", "survey_setup_selection": 2,
            },
        ]
        calls: list[str] = []

        def fake_action(_: Any, name: str) -> dict[str, Any]:
            calls.append(name)
            return states[len(calls)]

        with patch.object(RUNNER, "query", return_value=states[0]), \
                patch.object(RUNNER, "action", side_effect=fake_action):
            focused = RUNNER.focus_survey_start(object())
        self.assertEqual(2, focused["survey_setup_selection"])
        self.assertEqual(["down", "down"], calls)

    def test_focus_start_rejects_sources_or_stuck_plan(self) -> None:
        stuck = {
            "page": "survey", "survey_workflow_state": "setup",
            "survey_setup_view": "sources", "survey_setup_selection": 0,
        }
        with patch.object(RUNNER, "query", return_value=stuck), \
                patch.object(RUNNER, "action", return_value=stuck):
            with self.assertRaisesRegex(RuntimeError, "public Survey Start"):
                RUNNER.focus_survey_start(object())

    def test_wifi_only_configuration_disables_ble_through_public_ui(self) -> None:
        states = [
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "sources", "survey_setup_selection": 0,
                "survey_source_wifi_state": "available",
                "survey_source_ble_state": "available",
                "survey_source_selected_mask": 3,
                "survey_source_selected_count": 2,
                "survey_source_can_start": True,
            },
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "sources", "survey_setup_selection": 1,
                "survey_source_wifi_state": "available",
                "survey_source_ble_state": "available",
                "survey_source_selected_mask": 3,
                "survey_source_selected_count": 2,
                "survey_source_can_start": True,
            },
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "sources", "survey_setup_selection": 1,
                "survey_source_wifi_state": "available",
                "survey_source_ble_state": "available",
                "survey_source_selected_mask": 1,
                "survey_source_selected_count": 1,
                "survey_source_can_start": True,
            },
            {
                "page": "survey", "survey_workflow_state": "setup",
                "survey_setup_view": "plan", "survey_setup_selection": 0,
                "survey_source_wifi_state": "available",
                "survey_source_ble_state": "available",
                "survey_source_selected_mask": 1,
                "survey_source_selected_count": 1,
                "survey_source_can_start": True,
            },
        ]
        initial = dict(states[0], survey_setup_view="plan")
        calls: list[str] = []

        def fake_action(_: Any, name: str) -> dict[str, Any]:
            calls.append(name)
            return states[len(calls) - 1]

        trace: list[dict[str, Any]] = []
        with patch.object(RUNNER, "action", side_effect=fake_action):
            configured = RUNNER.configure_wifi_only_sources(
                object(), initial, trace
            )
        self.assertEqual(["select", "down", "select", "back"], calls)
        self.assertEqual(states, trace)
        self.assertEqual(1, configured["survey_source_selected_mask"])
        self.assertEqual(1, configured["survey_source_selected_count"])

    def test_wifi_only_configuration_accepts_existing_exact_mask(self) -> None:
        configured = {
            "page": "survey", "survey_workflow_state": "setup",
            "survey_setup_view": "plan", "survey_setup_selection": 0,
            "survey_source_wifi_state": "available",
            "survey_source_ble_state": "unavailable",
            "survey_source_selected_mask": 1,
            "survey_source_selected_count": 1,
            "survey_source_can_start": True,
        }
        trace: list[dict[str, Any]] = []
        with patch.object(RUNNER, "action") as action_mock:
            actual = RUNNER.configure_wifi_only_sources(
                object(), configured, trace
            )
        self.assertIs(configured, actual)
        self.assertEqual([], trace)
        action_mock.assert_not_called()

    def test_wifi_only_configuration_rejects_ambiguous_source_mask(self) -> None:
        ambiguous = {
            "page": "survey", "survey_workflow_state": "setup",
            "survey_setup_view": "plan", "survey_setup_selection": 0,
            "survey_source_wifi_state": "available",
            "survey_source_ble_state": "available",
            "survey_source_selected_mask": 2,
            "survey_source_selected_count": 1,
            "survey_source_can_start": True,
        }
        with self.assertRaisesRegex(RuntimeError, "unexpected Survey source"):
            RUNNER.configure_wifi_only_sources(object(), ambiguous)

    def test_current_product_route_opens_wifi_visit(self) -> None:
        home = {
            "page": "home", "selection": 0, "selected_id": "wifi",
            "runtime_owner": "none", "lease_mask": 0,
        }
        states = [
            {
                "page": "survey", "wifi_product_view": "menu",
                "wifi_product_selection": 0, "runtime_owner": "wifi",
            },
            {
                "page": "survey", "wifi_product_view": "menu",
                "wifi_product_selection": 1, "runtime_owner": "wifi",
            },
            {
                "page": "survey", "wifi_product_view": "menu",
                "wifi_product_selection": 2, "runtime_owner": "wifi",
            },
            {
                "page": "survey", "wifi_product_view": "menu",
                "wifi_product_selection": 3, "runtime_owner": "wifi",
            },
            {
                "page": "survey", "wifi_product_view": "visit",
                "wifi_product_selection": 3, "runtime_owner": "wifi",
                "lease_mask": 15, "survey_simulated": False,
                "survey_persistent": True, "survey_product_selected": True,
                "survey_workflow_state": "setup",
                "survey_product_backend_open": False,
                "survey_product_storage_mounted": False,
                "survey_product_cleanup_complete": True,
                "survey_product_worker_ready": True,
                "survey_product_source_active": False,
            },
        ]
        for grouped in (False, True):
            with self.subTest(grouped=grouped):
                route = list(states)
                expected = ["right", "down", "down", "down", "right"]
                if grouped:
                    route.insert(4, dict(states[3], wifi_product_menu_section="observe"))
                    expected.append("right")
                trace: list[dict[str, Any]] = []
                with patch.object(RUNNER, "normalize_home", return_value=home), \
                        patch.object(RUNNER, "action", side_effect=route) as act:
                    setup = RUNNER.open_product_survey_visit(object(), trace)
                self.assertEqual(expected, [call.args[1] for call in act.call_args_list])
                self.assertEqual([], RUNNER.setup_failures(setup, "wifi"))
                self.assertEqual(route, trace)

    def test_current_product_route_rejects_non_wifi_home(self) -> None:
        with patch.object(
                RUNNER, "normalize_home",
                return_value={"page": "home", "selected_id": "ble"}):
            with self.assertRaisesRegex(RuntimeError, "Home Wi-Fi"):
                RUNNER.open_product_survey_visit(object())

    def test_capture_retries_one_transient_usb_timeout(self) -> None:
        class Device:
            resets = 0

            def reset_input_buffer(self) -> None:
                self.resets += 1

        device = Device()
        completed = {"frame_begin": {}, "frame_end": {}, "state": {}}
        with tempfile.TemporaryDirectory() as directory, patch.object(
                RUNNER, "_capture_once",
                side_effect=[TimeoutError("short frame"), completed]), patch.object(
                    RUNNER, "synchronize_capture_console") as synchronize:
            record = RUNNER.capture(device, Path(directory), "screen")
        self.assertEqual(2, record["transport_attempts"])
        self.assertEqual(1, record["transport_transient_retries"])
        self.assertEqual(["short frame"], record["transport_transient_errors"])
        self.assertEqual(1, device.resets)
        synchronize.assert_called_once_with(device)

    def test_capture_checks_precede_all_artifact_writes(self) -> None:
        class Device:
            def __init__(self) -> None:
                self.frame = bytearray(b"\x00\x01")

            def write(self, _value: bytes) -> None:
                pass

            def flush(self) -> None:
                pass

            def read(self, size: int) -> bytes:
                value = bytes(self.frame[:size])
                del self.frame[:size]
                return value

        capture_module = types.ModuleType("capture_1x_ui")
        records = iter((
            {"bytes": 2, "width": 1, "height": 1, "revision": 7},
            {"revision": 7},
        ) * 2)
        capture_module.read_json = lambda *_args, **_kwargs: next(records)
        capture_module.rgb565be_to_png = lambda *_args, **_kwargs: b"png"

        def reject_private_record(record: dict[str, Any]) -> dict[str, Any]:
            self.assertEqual("private-network", record["state"]["ssid"])
            raise RuntimeError("synthetic sanitizer crash")

        def reject_pixels(raw: bytes) -> None:
            self.assertEqual(raw, b"\x00\x01")
            raise RuntimeError("private pixels")

        with tempfile.TemporaryDirectory() as directory, patch.dict(
                sys.modules, {"capture_1x_ui": capture_module}), patch.object(
                    RUNNER, "query",
                    return_value={"revision": 7, "ssid": "private-network"}):
            output = Path(directory)
            with self.assertRaisesRegex(RuntimeError, "sanitizer crash"):
                RUNNER._capture_once(
                    Device(), output, "screen",
                    record_transform=reject_private_record)
            self.assertEqual(list(output.iterdir()), [])
            with self.assertRaisesRegex(RuntimeError, "private pixels"):
                RUNNER.capture(Device(), output, "screen", validate_pixels=reject_pixels)
            self.assertEqual(list(output.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
