"""Check current requirement references without treating archive text as definitions."""
from collections import Counter
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
readme = root / "README.md"
spec = root / re.search(r'\((2027-SystemCore-Foundation-v[\d.]+\.md)\)', readme.read_text(encoding="utf-8"))[1]
if list(root.rglob("2027-SystemCore-Foundation-v*.md")) != [spec]:
    sys.exit(f"Keep only {spec.name} in the repository. Earlier releases belong in Git history.")
documents = [spec, readme, root / "AGENTS.md", *sorted((root / "docs").rglob("*.md"))]
definitions = Counter(re.findall(
    r"^(?:\*\*|### Release checkpoint • )([A-Z]+-\d{2})\b",
    spec.read_text(encoding="utf-8"), re.M))
errors = [f"Duplicate definition {key}" for key, count in definitions.items() if count > 1]
if not definitions:
    errors.append("No definitions found")
for path in documents:
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if path == spec and line.startswith("**Adopting "):
            line = line.replace("CFG-13 trial path (retired)", "")
        for prefix, numbers in re.findall(r"\b([A-Z]+-)(\d{2}(?:/\d{2})*)\b", line):
            for suffix in numbers.split("/"):
                key = prefix + suffix
                if key not in definitions:
                    errors.append(f"{path.name}:{number} unknown requirement {key}")
if errors:
    sys.exit("\n".join(errors))
print(f"Checked {len(definitions)} definitions across {len(documents)} active documents")
