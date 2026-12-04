from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "distill_rule.py"


def run_cli(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    command_env = os.environ.copy()
    if env:
        command_env.update(env)
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=ROOT,
        env=command_env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


class DistillRuleCliTests(unittest.TestCase):
    def test_init_is_non_destructive_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            first = run_cli("init", "--project-dir", tmp)
            self.assertEqual(first.returncode, 0, first.stderr)
            rules = Path(tmp) / ".design-workbench" / "rules.md"
            rules.write_text("custom project knowledge\n", encoding="utf-8")

            second = run_cli("init", "--project-dir", tmp)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(rules.read_text(encoding="utf-8"), "custom project knowledge\n")
            self.assertIn("Kept existing", second.stdout)

    def test_add_and_list_unicode_under_legacy_windows_encoding(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_cli("init", "--project-dir", tmp).returncode, 0)
            added = run_cli(
                "add",
                "--project-dir", tmp,
                "--priority", "P0",
                "--scope", "首页,弹窗",
                "--title", "价格必须清晰",
                "--cause", "用户难以扫描",
                "--do", "复用价格令牌",
                "--dont", "使用任意颜色",
                env={"PYTHONIOENCODING": "cp1252"},
            )
            self.assertEqual(added.returncode, 0, added.stderr)

            listed = run_cli(
                "list", "--project-dir", tmp,
                env={"PYTHONIOENCODING": "cp1252"},
            )
            self.assertEqual(listed.returncode, 0, listed.stderr)
            self.assertIn("UNIV-001", listed.stdout)
            self.assertIn("价格必须清晰", listed.stdout)

    def test_doctor_rejects_invalid_project_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_cli("init", "--project-dir", tmp).returncode, 0)
            config = Path(tmp) / ".design-workbench" / "project.config.json"
            config.write_text("{not valid json", encoding="utf-8")

            result = run_cli("doctor", "--project-dir", tmp)
            self.assertEqual(result.returncode, 1)
            self.assertIn("INVALID", result.stdout)
            self.assertIn("UNHEALTHY", result.stdout)

    def test_doctor_rejects_invalid_viewport_and_missing_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_cli("init", "--project-dir", tmp).returncode, 0)
            pack = Path(tmp) / ".design-workbench"
            config_path = pack / "project.config.json"
            config = json.loads(config_path.read_text(encoding="utf-8"))
            config["defaultViewport"]["width"] = 0
            config_path.write_text(json.dumps(config), encoding="utf-8")
            (pack / "tokens.json").unlink()

            result = run_cli("doctor", "--project-dir", tmp)
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing project file: tokens.json", result.stdout)
            self.assertIn("defaultViewport", result.stdout)

    def test_doctor_accepts_inferred_profile_for_sandbox_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_cli("init", "--project-dir", tmp).returncode, 0)
            config_path = Path(tmp) / ".design-workbench" / "project.config.json"
            config = json.loads(config_path.read_text(encoding="utf-8"))
            config["styleProfileStatus"] = "inferred"
            config["styleProfileConfirmed"] = False
            config_path.write_text(json.dumps(config), encoding="utf-8")

            result = run_cli("doctor", "--project-dir", tmp)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("Style status     : inferred", result.stdout)
            self.assertIn("safe for sandbox/HTML", result.stdout)
            self.assertIn("Overall      : HEALTHY", result.stdout)


if __name__ == "__main__":
    unittest.main()
