#!/usr/bin/env python3
"""Exercise the Claude eval preflight through its public CLI."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
WRAPPER = ROOT / "scripts" / "eval-claude"
PRIVATE_ENDPOINT = "http://proxy.invalid:8080/private"
FAKE_CLAUDE = r'''
import json
import os
import sys
from pathlib import Path
import time

log = os.environ.get("FAKE_CLAUDE_LOG")
if log:
    with Path(log).open("a") as stream:
        stream.write(
            json.dumps({
                "args": sys.argv[1:],
                "api_key": os.environ.get("ANTHROPIC_API_KEY"),
                "auth_token": os.environ.get("ANTHROPIC_AUTH_TOKEN"),
                "oauth_token": os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"),
                "base_url": os.environ.get("ANTHROPIC_BASE_URL"),
            })
            + "\n"
        )
if sys.argv[1:4] == ["auth", "status", "--json"]:
    print(json.dumps({"apiKeySource": os.environ.get("FAKE_CLAUDE_SOURCE")}))
    raise SystemExit(0)
scenario = os.environ.get("FAKE_CLAUDE_SCENARIO", "success")
if scenario == "success":
    print("OK")
elif scenario == "tool-schema":
    print("API Error 400: tools.40.custom.input_schema.type: Field required", file=sys.stderr)
    print("Request endpoint: " + os.environ["FAKE_ENDPOINT"], file=sys.stderr)
    print("Credential: " + os.environ["FAKE_SECRET"], file=sys.stderr)
    raise SystemExit(1)
elif scenario == "expired":
    print("OAuth session expired and could not be refreshed", file=sys.stderr)
    raise SystemExit(1)
elif scenario == "invalid-key":
    print("Invalid API key", file=sys.stderr)
    raise SystemExit(1)
elif scenario == "invalid-bearer":
    print("Failed to authenticate. API Error: 401 Invalid bearer token", file=sys.stderr)
    print("Credential: " + os.environ["FAKE_SECRET"], file=sys.stderr)
    raise SystemExit(1)
elif scenario == "timeout":
    print("Provider output: " + os.environ["FAKE_SECRET"], file=sys.stderr)
    time.sleep(30)
elif scenario == "configuration":
    print("Unsupported provider configuration", file=sys.stderr)
    print("Credential: " + os.environ["FAKE_SECRET"], file=sys.stderr)
    raise SystemExit(1)
elif scenario == "rejected-key-tool-schema":
    print("API Error 401: invalid x-api-key", file=sys.stderr)
    print("API Error 400: tools.1.custom.input_schema.type: Field required", file=sys.stderr)
    print("Credential: " + os.environ["FAKE_SECRET"], file=sys.stderr)
    raise SystemExit(1)
'''


class PreflightTest(unittest.TestCase):
    def run_wrapper(
        self,
        scenario: str,
        *arguments: str,
        source: str | None = None,
        api_key: str | None = None,
        environment_overrides: dict[str, str] | None = None,
        auth_token: str | None = None,
    ) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            executable_dir = home / "bin"
            executable_dir.mkdir()
            executable = executable_dir / "claude"
            executable.write_text(f"#!{sys.executable}\n" + FAKE_CLAUDE)
            executable.chmod(0o755)
            environment = os.environ.copy()
            environment.update(
                HOME=str(home),
                PATH=str(executable_dir) + os.pathsep + os.environ.get("PATH", "/usr/bin:/bin"),
                FAKE_CLAUDE_SCENARIO=scenario,
                FAKE_ENDPOINT=PRIVATE_ENDPOINT,
                FAKE_SECRET="synthetic-test-credential",
                FAKE_CLAUDE_LOG=str(home / "claude.json"),
            )
            if source:
                environment["FAKE_CLAUDE_SOURCE"] = source
            if api_key:
                environment["ANTHROPIC_API_KEY"] = api_key
            else:
                environment.pop("ANTHROPIC_API_KEY", None)
            if auth_token:
                environment["ANTHROPIC_AUTH_TOKEN"] = auth_token
            else:
                environment.pop("ANTHROPIC_AUTH_TOKEN", None)
            environment.update(environment_overrides or {})
            return subprocess.run(
                [str(WRAPPER), *arguments],
                capture_output=True,
                text=True,
                env=environment,
                timeout=30,
                check=False,
            )

    def test_tool_schema_error_is_not_reported_as_oauth_expiry(self) -> None:
        result = self.run_wrapper("tool-schema", "--keyless-oauth", "--project-settings", "--check")
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("tool schema", output)
        self.assertIn("--project-settings", output)
        self.assertNotIn("OAuth could not", output)
        self.assertNotIn("claude auth login", output)
        self.assertNotIn(PRIVATE_ENDPOINT, output)
        self.assertNotIn("synthetic-test-credential", output)

    def claude_calls(
        self,
        scenario: str,
        *arguments: str,
        localrc_credentials: bool = False,
        localrc_endpoint: bool = False,
    ) -> list[dict]:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            bin_dir = home / "bin"
            bin_dir.mkdir()
            claude = bin_dir / "claude"
            claude.write_text(f"#!{sys.executable}\n" + FAKE_CLAUDE)
            claude.chmod(0o755)
            log = home / "claude.json"
            localrc_lines = []
            if localrc_credentials:
                localrc_lines.extend(
                    [
                        "export ANTHROPIC_API_KEY='synthetic-local-key'",
                        "export ANTHROPIC_AUTH_TOKEN='synthetic-local-bearer'",
                        "export CLAUDE_CODE_OAUTH_TOKEN='synthetic-local-oauth'",
                    ]
                )
            if localrc_endpoint:
                localrc_lines.append("export ANTHROPIC_BASE_URL='https://synthetic-proxy.invalid'")
            if localrc_lines:
                (home / ".localrc").write_text("\n".join(localrc_lines) + "\n")
            environment = os.environ.copy()
            environment.update(
                HOME=str(home),
                PATH=str(bin_dir) + os.pathsep + os.environ.get("PATH", "/usr/bin:/bin"),
                ANTHROPIC_API_KEY="",
                ANTHROPIC_AUTH_TOKEN="",
                CLAUDE_CODE_OAUTH_TOKEN="",
                FAKE_CLAUDE_SCENARIO=scenario,
                FAKE_CLAUDE_LOG=str(log),
            )
            result = subprocess.run(
                [str(WRAPPER), *arguments],
                capture_output=True,
                text=True,
                env=environment,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("preflight passed", result.stdout + result.stderr)
            return [json.loads(line) for line in log.read_text().splitlines()]

    def test_keyless_success_and_legacy_oauth_alias(self) -> None:
        for flag in ("--keyless-oauth", "--oauth"):
            with self.subTest(flag=flag):
                calls = self.claude_calls("success", flag, "--check")
                self.assertTrue(all(call["api_key"] is None for call in calls))
                self.assertTrue(all(call["auth_token"] is None for call in calls))

    def test_keyless_oauth_does_not_reintroduce_credentials_from_localrc(self) -> None:
        for flag in ("--keyless-oauth", "--oauth"):
            with self.subTest(flag=flag):
                calls = self.claude_calls(
                    "success",
                    flag,
                    "--check",
                    localrc_credentials=True,
                )
                for call in calls:
                    self.assertIsNone(call["api_key"])
                    self.assertIsNone(call["auth_token"])
                    self.assertIsNone(call["oauth_token"])

    def test_keyless_oauth_preserves_non_credential_endpoint_configuration(self) -> None:
        calls = self.claude_calls(
            "success",
            "--keyless-oauth",
            "--check",
            localrc_credentials=True,
            localrc_endpoint=True,
        )
        for call in calls:
            self.assertIsNone(call["api_key"])
            self.assertIsNone(call["auth_token"])
            self.assertIsNone(call["oauth_token"])
            self.assertEqual(call["base_url"], "https://synthetic-proxy.invalid")

    def test_isolated_retry_reaches_preflight(self) -> None:
        calls = self.claude_calls("success", "--keyless-oauth", "--project-settings", "--check")
        probe = next(call for call in calls if "-p" in call["args"])
        self.assertIn("project", probe["args"])
        self.assertIn("--strict-mcp-config", probe["args"])
        self.assertIn('{"mcpServers":{}}', probe["args"])
        self.assertNotIn("--dangerously-skip-permissions", probe["args"])

    def test_keyless_eval_forwards_prompt_and_preserves_low_effort(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            bin_dir = home / "bin"
            bin_dir.mkdir()
            claude = bin_dir / "claude"
            claude.write_text(f"#!{sys.executable}\n" + FAKE_CLAUDE)
            claude.chmod(0o755)
            log = home / "claude.json"
            environment = os.environ.copy()
            environment.update(
                PATH=str(bin_dir) + os.pathsep + os.environ.get("PATH", "/usr/bin:/bin"),
                FAKE_CLAUDE_SCENARIO="success",
                FAKE_CLAUDE_LOG=str(log),
            )
            result = subprocess.run(
                [str(ROOT / "scripts" / "eval-claude-isolated"), "synthetic-workspace", "Return exactly: synthetic prompt"],
                capture_output=True,
                text=True,
                env=environment,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            call = json.loads(log.read_text())
            self.assertNotIn("synthetic-workspace", call["args"])
            self.assertEqual(call["args"][-2:], ["-p", "Return exactly: synthetic prompt"])
            effort = call["args"].index("--effort")
            self.assertEqual(call["args"][effort + 1], "low")

    def test_project_settings_builds_isolated_harness_without_changing_source(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            temporary_path = Path(temporary)
            home = temporary_path / "home"
            home.mkdir()
            skill = temporary_path / "skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text("synthetic fixture\n")
            (skill / ".skillet.yaml").write_text("harness:\n  command: local-harness {workspace} {prompt}\n")
            bin_dir = temporary_path / "bin"
            bin_dir.mkdir()
            claude = bin_dir / "claude"
            claude.write_text(f"#!{sys.executable}\n" + FAKE_CLAUDE)
            claude.chmod(0o755)
            log = temporary_path / "claude.json"
            npx_log = temporary_path / "npx.json"
            npx = bin_dir / "npx"
            npx.write_text(
                f'''#!{sys.executable}
import json
import os
from pathlib import Path
import sys
root = Path(sys.argv[sys.argv.index("eval") + 1])
config_file = next(parent / ".skillet.yaml" for parent in root.parents if (parent / ".skillet.yaml").is_file())
config = config_file.read_text()
assert "harness:" in config and "command:" in config and "skill_dir:" in config
assert (root / "SKILL.md").is_file()
assert not (root / ".skillet.yaml").exists()
Path(os.environ["FAKE_NPX_LOG"]).write_text(json.dumps({{"args": sys.argv[1:], "config": config}}))
raise SystemExit(0)
'''
            )
            npx.chmod(0o755)
            environment = os.environ.copy()
            environment.update(
                HOME=str(home),
                PATH=str(bin_dir) + os.pathsep + os.environ.get("PATH", "/usr/bin:/bin"),
                FAKE_CLAUDE_SCENARIO="success",
                FAKE_CLAUDE_LOG=str(log),
                FAKE_NPX_LOG=str(npx_log),
            )
            environment.pop("ANTHROPIC_API_KEY", None)
            result = subprocess.run(
                [
                    str(WRAPPER),
                    "--keyless-oauth",
                    "--project-settings",
                    "--skill",
                    str(skill),
                    "--",
                    "--case",
                    "selected-case",
                    "--out",
                    str(temporary_path / "results"),
                ],
                capture_output=True,
                text=True,
                env=environment,
                timeout=30,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            recorded = json.loads(npx_log.read_text())
            self.assertNotIn("--", recorded["args"])
            self.assertEqual(recorded["args"][-4:], ["--case", "selected-case", "--out", str(temporary_path / "results")])
            self.assertIn("claude-project-settings", recorded["config"])
            self.assertEqual(
                (skill / ".skillet.yaml").read_text(),
                "harness:\n  command: local-harness {workspace} {prompt}\n",
            )

    def test_known_key_rejection_takes_precedence_over_schema_symptom(self) -> None:
        result = self.run_wrapper(
            "rejected-key-tool-schema", "--check", source="ANTHROPIC_API_KEY", api_key="synthetic-test-credential"
        )
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("keyless OAuth", output)
        self.assertNotIn("tool schema", output)
        self.assertNotIn("synthetic-test-credential", output)

    def test_timeout_is_not_reported_as_oauth_expiry(self) -> None:
        started = time.monotonic()
        result = self.run_wrapper(
            "timeout",
            "--keyless-oauth",
            "--check",
            environment_overrides={"EVAL_CLAUDE_TIMEOUT_SECONDS": "1"},
        )
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("timed out", output)
        self.assertIn("Authentication expiry is not established", output)
        self.assertIn("--project-settings", output)
        self.assertNotIn("claude auth login", output)
        self.assertNotIn("synthetic-test-credential", output)
        self.assertLess(time.monotonic() - started, 10)

    def test_non_authentication_failure_is_not_mislabeled_as_oauth(self) -> None:
        result = self.run_wrapper("configuration", "--keyless-oauth", "--check")
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("non-authentication", output)
        self.assertIn("--project-settings", output)
        self.assertNotIn("OAuth could not", output)
        self.assertNotIn("synthetic-test-credential", output)

    def test_active_key_with_configuration_failure_is_not_mislabeled(self) -> None:
        result = self.run_wrapper(
            "configuration", "--check", source="ANTHROPIC_API_KEY", api_key="synthetic-test-credential"
        )
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("non-authentication", output)
        self.assertNotIn("timed out", output)
        self.assertNotIn("OAuth could not", output)
        self.assertNotIn("synthetic-test-credential", output)

    def test_rejected_bearer_token_does_not_recommend_oauth_login(self) -> None:
        result = self.run_wrapper(
            "invalid-bearer",
            "--check",
            auth_token="synthetic-test-bearer",
        )
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ANTHROPIC_AUTH_TOKEN", output)
        self.assertIn("keyless OAuth", output)
        self.assertNotIn("claude auth login", output)
        self.assertNotIn("synthetic-test-credential", output)

    def test_expired_oauth_retains_login_remedy(self) -> None:
        result = self.run_wrapper("expired", "--keyless-oauth", "--check")
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("claude auth login", output)
        self.assertNotIn("--project-settings", output)

    def test_rejected_key_retains_key_remedy_and_redacts_diagnostics(self) -> None:
        result = self.run_wrapper(
            "invalid-key", "--check", source="ANTHROPIC_API_KEY", api_key="synthetic-test-credential"
        )
        output = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ANTHROPIC_API_KEY", output)
        self.assertIn("keyless OAuth", output)
        self.assertNotIn("OAuth could not", output)
        self.assertNotIn("synthetic-test-credential", output)
        self.assertNotIn(PRIVATE_ENDPOINT, output)


if __name__ == "__main__":
    unittest.main()
