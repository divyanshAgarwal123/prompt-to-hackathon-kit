"""Check that the skill ZIPs match the source files distributed to students."""

from pathlib import Path
import sys
from zipfile import BadZipFile, ZipFile


root = Path(__file__).resolve().parents[1]
skills = {path.parent.name: path for path in (root / "skills").glob("*/SKILL.md")}
downloads = {path.stem: path for path in (root / "downloads").glob("*.zip")}
errors = []

if not skills:
    errors.append("No skill source files found.")

for name in sorted(skills.keys() - downloads.keys()):
    errors.append(f"Missing archive: downloads/{name}.zip")
for name in sorted(downloads.keys() - skills.keys()):
    errors.append(f"Archive has no matching source: downloads/{name}.zip")

for name in sorted(skills.keys() & downloads.keys()):
    member = f"{name}/SKILL.md"
    try:
        with ZipFile(downloads[name]) as archive:
            files = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
            if files != [member]:
                errors.append(f"{name}.zip must contain exactly {member}.")
            elif archive.read(member) != skills[name].read_bytes():
                errors.append(f"{name}.zip contains an out-of-date SKILL.md.")
    except (BadZipFile, OSError, RuntimeError) as error:
        errors.append(f"Could not read {name}.zip: {error}")

if errors:
    sys.exit("\n".join(errors))

print(f"Verified {len(skills)} skill downloads.")
