from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "plugins/chat-organizer/skills/chat-organizer/SKILL.md"


def main():
    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)
    instructions = SKILL.read_text(encoding="utf-8").split("---\n", 2)[2].strip()
    (destination / "gemini-gem-instructions.md").write_text(
        instructions + "\n", encoding="utf-8"
    )
    with ZipFile(destination / "chat-organizer.zip", "w", ZIP_DEFLATED) as package:
        package.write(SKILL, "chat-organizer/SKILL.md")


if __name__ == "__main__":
    main()
