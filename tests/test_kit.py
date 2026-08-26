from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


KIT_ROOT = Path(__file__).resolve().parents[1]
VERIFY = KIT_ROOT / "template" / "scripts" / "agent" / "verify.py"
VALIDATE_GRAPH = KIT_ROOT / "template" / "scripts" / "agent" / "validate_knowledge_graph.py"


class KitTests(unittest.TestCase):
    def run_script(self, script: Path, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(script), *args],
            cwd=cwd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )

    def write_project_config(self, root: Path, command: list[str], *, integrity_required: bool = False) -> Path:
        governance = root / "governance"
        governance.mkdir()
        config = {
            "schemaVersion": 1,
            "project": "fixture",
            "root": ".",
            "integrity": {
                "failOnTrackedChangeDuringVerification": integrity_required,
                "reportOutputLimitBytes": 5000,
            },
            "gates": [
                {
                    "id": "check",
                    "description": "fixture check",
                    "command": command,
                    "required": True,
                    "timeoutSeconds": 30,
                }
            ],
            "profiles": {"quick": ["check"]},
        }
        path = governance / "project.json"
        path.write_text(json.dumps(config), encoding="utf-8")
        return path

    def test_unresolved_project_template_fails_closed(self) -> None:
        template = KIT_ROOT / "template" / "governance" / "project.template.json"
        result = self.run_script(VERIFY, "--config", str(template), "--list")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Unresolved template placeholders", result.stderr)

    def test_verifier_passes_and_writes_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self.write_project_config(root, [sys.executable, "-c", "print('ok')"])
            result = self.run_script(VERIFY, "--config", str(config), "--profile", "quick")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads((root / ".agent" / "reports" / "verification-quick.json").read_text(encoding="utf-8"))
            self.assertEqual(report["verdict"], "passed")

    def test_required_gate_failure_fails_profile(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self.write_project_config(root, [sys.executable, "-c", "raise SystemExit(7)"])
            result = self.run_script(VERIFY, "--config", str(config), "--profile", "quick")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Verdict: failed", result.stdout)

    def test_tracked_mutation_during_gate_fails_integrity(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            tracked = root / "tracked.txt"
            tracked.write_text("before\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "Fixture"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "fixture@example.invalid"], cwd=root, check=True)
            subprocess.run(["git", "add", "tracked.txt"], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "fixture"], cwd=root, check=True)
            config = self.write_project_config(
                root,
                [sys.executable, "-c", "from pathlib import Path; Path('tracked.txt').write_text('after\\n')"],
                integrity_required=True,
            )
            result = self.run_script(VERIFY, "--config", str(config), "--profile", "quick")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Repository state changed during verification", result.stdout)

    def test_required_integrity_without_git_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = self.write_project_config(
                root,
                [sys.executable, "-c", "print('ok')"],
                integrity_required=True,
            )
            result = self.run_script(VERIFY, "--config", str(config), "--profile", "quick")
            self.assertEqual(result.returncode, 1)
            self.assertIn("integrity could not be checked", result.stdout)

    def test_valid_and_invalid_graph_references(self) -> None:
        valid_graph = {
            "schemaVersion": 1,
            "project": "fixture",
            "nodes": [
                {
                    "id": "component:api",
                    "type": "component",
                    "name": "API",
                    "description": "Boundary",
                    "status": "active",
                    "confidence": "high",
                    "evidence": ["src/api.py"],
                },
                {
                    "id": "test:api-contract",
                    "type": "test",
                    "name": "API contract",
                    "description": "Verifies the API contract",
                    "status": "active",
                    "confidence": "high",
                    "evidence": ["tests/test_api.py"],
                },
            ],
            "edges": [
                {
                    "id": "edge:api-contract-verifies-api",
                    "from": "test:api-contract",
                    "type": "verifies",
                    "to": "component:api",
                    "status": "active",
                    "confidence": "high",
                    "evidence": ["tests/test_api.py"],
                }
            ],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "graph.json"
            path.write_text(json.dumps(valid_graph), encoding="utf-8")
            valid = self.run_script(VALIDATE_GRAPH, str(path))
            self.assertEqual(valid.returncode, 0, valid.stdout + valid.stderr)
            valid_graph["edges"][0]["to"] = "component:missing"
            path.write_text(json.dumps(valid_graph), encoding="utf-8")
            invalid = self.run_script(VALIDATE_GRAPH, str(path))
            self.assertEqual(invalid.returncode, 1)
            self.assertIn("references unknown node", invalid.stderr)


if __name__ == "__main__":
    unittest.main()
