import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "plugins/chat-filing-advisor/skills/chat-filing-advisor/SKILL.md"
CHATGPT_WEB = ROOT / "packaging/chatgpt-web.md"
GEMINI = ROOT / "packaging/gemini-notebooks.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / "plugins/chat-filing-advisor"


def main():
    destination = ROOT / "dist"
    shutil.rmtree(destination, ignore_errors=True)  # no stale artifacts
    destination.mkdir()
    text = SKILL.read_text(encoding="utf-8")
    parts = text.split("---\n", 2)
    if len(parts) != 3 or "name: chat-filing-advisor" not in parts[1] or "description:" not in parts[1]:
        raise SystemExit("SKILL.md needs front matter with name and description")
    instructions = parts[2].strip()
    (destination / "chat-filing-advisor-gemini.md").write_text(
        GEMINI.read_text(encoding="utf-8").strip() + "\n\n" + instructions + "\n",
        encoding="utf-8",
    )
    (destination / "chat-filing-advisor-chatgpt.md").write_text(
        CHATGPT_WEB.read_text(encoding="utf-8").strip() + "\n\n" + instructions + "\n",
        encoding="utf-8",
    )
    with ZipFile(destination / "chat-filing-advisor.zip", "w", ZIP_DEFLATED) as package:
        package.write(SKILL, "chat-filing-advisor/SKILL.md")
        package.write(LICENSE, "chat-filing-advisor/LICENSE")
    # OpenAI submission zip: manifest at the zip root, every referenced file included.
    with ZipFile(destination / "chat-filing-advisor-openai.zip", "w", ZIP_DEFLATED) as package:
        package.write(PLUGIN / ".codex-plugin/plugin.json", ".codex-plugin/plugin.json")
        package.write(SKILL, "skills/chat-filing-advisor/SKILL.md")
        package.write(PLUGIN / "assets/icon.png", "assets/icon.png")
        package.write(LICENSE, "LICENSE")
    print("Built:", *sorted(p.name for p in destination.iterdir()))


if __name__ == "__main__":
    main()
