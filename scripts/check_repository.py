"""Check the F01 bilingual manuscript and local links. No network or third-party packages."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return path.read_text(encoding="utf-8-sig")


def require(ok, label):
    if not ok:
        raise ValueError(label)


def check_pair():
    rec = json.loads(read(ROOT / "machine-readable/models.json"))
    require((rec["id"], rec["version"]) == ("IEH-F01", "v0.4"), "version")
    require(len(rec["claims"]) == 11, "claim count")
    require(len(set(rec["external_references"])) == 8, "reference count")
    pair = []
    for lang in ("ZH", "EN"):
        file = ROOT / rec["documents"][lang]
        doc = read(file)
        require(doc.startswith("# " + rec["title"][lang] + "\n"), file)
        require(file.name.endswith("-" + lang + ".md"), file)
        require("IEH-F01 · v0.4" in doc and "2027–2035" in doc, file)
        require("Active / Unverified" in doc and "2032" in doc, file)
        require(len(re.findall(r"^> ", doc, re.M)) == 8, "quotes")
        ids = re.findall(r'<a id="([^"]+)"', doc)
        require(len(ids) == len(set(ids)) == 20, "anchors")
        blocks = re.findall(r"~~~text\n(.*?)~~~", doc.replace(chr(96)*3, "~~~"), re.S)
        numbers = re.findall(r"\((\d+)\)$", "".join(blocks), re.M)
        require(len(blocks) == 29 and list(map(int, numbers)) == list(range(1, 20)), "math")
        tables = re.findall(r"(?:^\|.*\|\n)+", doc, re.M)
        require(len(tables) == 9, "tables")
        pair.append((ids, blocks, [t.count("\n") for t in tables]))
        for key, item in rec["claims"].items():
            require(set(item["sections"]) <= set(ids), key)
            row = f'| {key} | {item["claim"][lang]} | {item["status"][lang]} |'
            require(doc.count(row) == 1, key)
        for link in rec["external_references"]:
            require(link in doc, link)
        for ref in rec["sources"].values():
            require(ref[lang] in doc + read(ROOT / "README.md"), ref[lang])
    require(pair[0] == pair[1], "language mismatch")
    for name in rec["citation"]:
        data = read(ROOT / name).replace("\n", " ")
        require(rec["title"]["EN"] in data and rec["version"] in data, name)
    print("F01: 2 texts, 20 anchors each, 29 identical math blocks, 19 equations, 9 tables, 11 claims.")


def check_links():
    count = 0
    for folder in (ROOT, ROOT / "docs", ROOT / "formalization"):
        for file in folder.glob("*.md"):
            for href in re.findall(r"\]\(([^)]+)\)", read(file)):
                u = urlsplit(href)
                if u.scheme:
                    continue
                dest = (file.parent / unquote(u.path)).resolve() if u.path else file
                require(dest.is_relative_to(ROOT) and dest.is_file(), href)
                if u.fragment:
                    require(f'id="{unquote(u.fragment)}"' in read(dest), href)
                count += 1
    print(f"Local links and explicit anchors: {count} passed.")


if __name__ == "__main__":
    check_pair()
    check_links()
