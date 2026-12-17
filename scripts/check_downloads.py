"""Check or rebuild the skill ZIPs distributed to students."""

import argparse
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from zipfile import BadZipFile, ZipFile, ZipInfo


def rebuild_archive(destination, source):
    entry = ZipInfo(f"{source.parent.name}/SKILL.md")
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    with NamedTemporaryFile(dir=destination.parent, delete=False) as output:
        temporary = Path(output.name)
    try:
        with ZipFile(temporary, "w") as archive:
            archive.writestr(entry, source.read_bytes())
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--rebuild", action="store_true", help="Write one ZIP for each skill source.")
args = parser.parse_args()


root = Path(__file__).resolve().parents[1]
skills = {path.parent.name: path for path in (root / "skills").glob("*/SKILL.md")}
download_dir = root / "downloads"
errors = []

if not skills:
    errors.append("No skill source files found.")

if args.rebuild and skills:
    download_dir.mkdir(exist_ok=True)
    for name, source in sorted(skills.items()):
        rebuild_archive(download_dir / f"{name}.zip", source)

downloads = {path.stem: path for path in download_dir.glob("*.zip")}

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
