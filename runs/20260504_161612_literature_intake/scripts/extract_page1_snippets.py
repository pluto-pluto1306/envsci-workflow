"""Extract first-page snippets from each lit_text/*.md to help build catalog.md"""
from pathlib import Path
import json

LIT = Path(r"C:\Users\pluto\envsci_workflow\runs\20260504_161612_literature_intake\handoff\lit")

results = []
for md in sorted(LIT.glob("*.md")):
    if md.name.startswith("_"):
        continue
    text = md.read_text(encoding="utf-8")
    # find first occurrence of "## [page 1]" and grab the next ~1200 chars
    idx = text.find("## [page 1]")
    snippet = text[idx:idx+1500] if idx >= 0 else text[:1500]
    # find frontmatter source_filename
    sf = ""
    for line in text.splitlines():
        if line.startswith("source_filename:"):
            sf = line.split(":", 1)[1].strip().strip('"')
            break
        if line.startswith("---") and sf:
            break
    results.append({
        "short_id": md.stem,
        "source_filename": sf,
        "page1_snippet": snippet
    })

# write summary as JSON for easy human reading
out = LIT / "_page1_snippets.json"
out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"wrote {len(results)} snippets -> {out}")
