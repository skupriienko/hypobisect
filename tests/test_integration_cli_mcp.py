"""Integration tests for CLI and MCP 2026-07-28 server."""

from __future__ import annotations

import json
from pathlib import Path

from quantum_hypothesis_state_bisector.cli import main as cli_main
from quantum_hypothesis_state_bisector.mcp_server import (
    MAX_PAYLOAD_BYTES,
    MCP_PROTOCOL_VERSION,
    handle_raw_line,
)


def test_cli_subcommands(tmp_path: Path) -> None:
    hyps = tmp_path / "hyps.json"
    hyps.write_text(
        json.dumps(
            [
                {"name": "cache_stale", "prior": 0.5, "likelihood": 0.8},
                {"name": "dns_fail", "prior": 0.5, "likelihood": 0.2},
            ]
        ),
        encoding="utf-8",
    )
    assert cli_main(["superpose", str(hyps)]) == 0

    trace = tmp_path / "trace.json"
    trace.write_text(json.dumps([True, True, False, False]), encoding="utf-8")
    assert cli_main(["bisect", str(trace)]) == 0

    py_file = tmp_path / "simple.py"
    py_file.write_text("def id_fn(x: int) -> int:\n    return x\n", encoding="utf-8")
    assert cli_main(["contour", str(py_file)]) == 0


def test_mcp_initialize_and_tools_list() -> None:
    init_resp = handle_raw_line(
        json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    )
    assert init_resp is not None
    assert init_resp["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION

    list_resp = handle_raw_line(
        json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    )
    assert list_resp is not None
    names = {t["name"] for t in list_resp["result"]["tools"]}
    assert {
        "evaluate_hypothesis_superposition",
        "bisect_invariant_divergence",
        "scan_contour_complexity",
        "check_license_status",
    }.issubset(names)


def test_mcp_tools_call_and_4mib_guard() -> None:
    call_resp = handle_raw_line(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "bisect_invariant_divergence",
                    "arguments": {"steps": [True, True, True, False, False]},
                },
            }
        )
    )
    assert call_resp is not None
    assert call_resp["result"]["isError"] is False
    payload = json.loads(call_resp["result"]["content"][0]["text"])
    assert payload["divergence_index"] == 3

    err_resp = handle_raw_line("x" * (MAX_PAYLOAD_BYTES + 64))
    assert err_resp is not None
    assert err_resp["error"]["code"] == -32600


def test_mcp_unknown_tool_returns_error() -> None:
    resp = handle_raw_line(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "nonexistent", "arguments": {}},
            }
        )
    )
    assert resp is not None
    assert resp["error"]["code"] == -32602
