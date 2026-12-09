"""Build smoke test: artifacts exist, are consistent, and carry the license."""

import json
import subprocess
import sys
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(ROOT / "build.py")], check=True, capture_output=True)
        cls.dist = ROOT / "dist"

    def test_zip_layout(self):
        with ZipFile(self.dist / "chat-filing-advisor.zip") as z:
            self.assertEqual(sorted(z.namelist()), ["chat-filing-advisor/LICENSE", "chat-filing-advisor/SKILL.md"])
            self.assertTrue(z.read("chat-filing-advisor/SKILL.md").decode().startswith("---\nname: chat-filing-advisor\n"))

    def test_instructions_share_skill_body(self):
        body = (ROOT / "plugins/chat-filing-advisor/skills/chat-filing-advisor/SKILL.md").read_text().split("---\n", 2)[2].strip()
        self.assertTrue((self.dist / "chat-filing-advisor-gemini.md").read_text().strip().endswith(body))
        self.assertIn("notebook", (self.dist / "chat-filing-advisor-gemini.md").read_text())
        self.assertTrue((self.dist / "chat-filing-advisor-chatgpt.md").read_text().strip().endswith(body))

    def test_ranking_and_ignore_present_everywhere(self):
        for name in ("chat-filing-advisor-gemini.md", "chat-filing-advisor-chatgpt.md"):
            text = (self.dist / name).read_text()
            self.assertIn("Rank", text)
            self.assertIn("ignore this chat", text.lower())
            self.assertIn("Estimated cost", text)

    def test_manifests_and_license(self):
        plugin = json.loads((ROOT / "plugins/chat-filing-advisor/.codex-plugin/plugin.json").read_text())
        self.assertEqual(plugin["license"], "MIT")
        market = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        src = ROOT / market["plugins"][0]["source"]["path"]
        self.assertTrue((src / ".codex-plugin/plugin.json").exists())
        self.assertIn("MIT License", (ROOT / "LICENSE").read_text())


class ClaudePluginTests(unittest.TestCase):
    def test_claude_manifests(self):
        plugin_dir = ROOT / "plugins/chat-filing-advisor"
        plugin = json.loads((plugin_dir / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(plugin["name"], "chat-filing-advisor")
        self.assertEqual(plugin["license"], "MIT")
        self.assertTrue((plugin_dir / ".claude-plugin/icon.png").exists())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entry = market["plugins"][0]
        self.assertEqual(entry["name"], plugin["name"])
        self.assertTrue((ROOT / entry["source"] / "skills/chat-filing-advisor/SKILL.md").exists())


class OpenAIPackageTests(unittest.TestCase):
    def test_openai_zip_and_manifest(self):
        subprocess.run([sys.executable, str(ROOT / "build.py")], check=True, capture_output=True)
        with ZipFile(ROOT / "dist/chat-filing-advisor-openai.zip") as z:
            names = set(z.namelist())
            self.assertEqual(names, {".codex-plugin/plugin.json", "skills/chat-filing-advisor/SKILL.md", "assets/icon.png", "LICENSE"})
            manifest = json.loads(z.read(".codex-plugin/plugin.json"))
        ui = manifest["interface"]
        self.assertLessEqual(len(ui["shortDescription"]), 30)
        self.assertLessEqual(len(ui["displayName"]), 30)
        for key in ("logo", "composerIcon"):
            self.assertIn(ui[key].removeprefix("./"), names)
        self.assertTrue(ui["privacyPolicyURL"].startswith("https://"))
        self.assertGreaterEqual(len(manifest["keywords"]), 1)
        self.assertLessEqual(len(manifest["keywords"]), 25)
