"""Validate the bilingual series, citation records and local links. No network or third-party packages."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import hashlib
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


def check_series():
    catalog = json.loads(read(ROOT / "machine-readable/series.json"))
    seen = set()
    bib = read(ROOT / "citation.bib")
    home = read(ROOT / "README.md")
    for entry in catalog["articles"]:
        key = entry["id"]
        require(key not in seen and key in home, key)
        seen.add(key)
        paper = json.loads(read(ROOT / entry["record"]))
        for field in ("id", "title", "version", "documents", "keywords"):
            require(entry[field] == paper[field], field)
        require((ROOT / entry["verification"]).is_file(), key)
        require(paper["citation"] == [entry["cff"], "citation.bib"], key + " citation paths")
        cff = read(ROOT / entry["cff"])
        require(entry["title"]["EN"] in cff and entry["version"] in cff, key)
        require(bib.count("{" + entry["bibtex_key"] + ",") == 1, key)
        require(entry["cff"] in home and entry["bibtex_key"] in home, key + " citation links")
        require(catalog["repository"] + "/blob/main/" + entry["documents"]["EN"] in home, key)
        anchors = []
        for lang, path in entry["documents"].items():
            doc = read(ROOT / path)
            require(doc.startswith("# " + paper["title"][lang] + "\n"), path)
            require(key + " · " + entry["version"] in doc and path in home, path)
            ids = re.findall(r'<a id="([^"]+)"', doc)
            require(len(ids) == len(set(ids)), path)
            anchors.append(ids)
            for name, claim in paper["claims"].items():
                require(set(claim["sections"]) <= set(ids), name)
                require("| " + name + " | " + claim["claim"][lang] + " |" in doc, name)
                if "counterevidence" in claim:
                    require(claim["counterevidence"][lang] in doc, name)
        require(anchors[0] == anchors[1], key)
    require({"IEH-F01", "IEH-F02"} <= seen, seen)
    print("Catalog and citations:", sorted(seen))


# Rebuild the exact approved UTF-8, LF source from its GitHub presentation.
# These digests belong to IEH-F02 v0.1 at a6abbc6. Only an editorial revision
# should establish new baselines. Never derive them from the file under test.
APPROVED_F02 = {
    "ZH": "dc3c3906cc4be5294121c3942802b563a032323c43738b5ebec558d956405b62",
    "EN": "3b942ae38877669679e73bfde4b89b12f1212ad7fc640877fa170436e0f46377",
}
F02_MATH = re.compile(
    r'(?:(?:^<a id="eq-(?P<anchor>A?\d+)"></a>\n\n'
    r'\*\*\((?P<tag>A?\d+)\)\*\*\n\n)?'
    r'^```math\n(?P<block>.+?)\n```$)'
    r'|\$`(?P<inline>[^`$\n]+)`\$', re.M | re.S
)


def check_math_layout(doc, lang):
    """Check syntax and exact recovery. Browser layout needs a separate test."""
    tags, blocks, inline = [], [], []
    expected = [str(i) for i in range(1, 33)] + ["A" + str(i) for i in range(1, 41)]

    def restore(m):
        if m["inline"] is not None:
            inline.append(m["inline"])
            return "$" + m["inline"] + "$"
        body = m["block"]
        require("`" not in body and "$" not in body and r"\tag" not in body,
                f"{lang} nested delimiter or internal tag in block {len(blocks) + 1}")
        if m["tag"] == "A25":
            # Keep the comparison signs out of HTML-like angle-bracket pairs.
            require(body == (r"T_B\lt T_A\quad\Longleftrightarrow\quad"
                             r"\frac{g_B}{g_A}\gt \frac{\ln(C/x_B)}{\ln(C/x_A)}."),
                    f"{lang} A25: check both comparisons, equivalence and fractions")
            # Reverse only this presentation change for the original digest.
            body = body.replace(r"\lt ", "<", 1).replace(r"\gt ", ">", 1)
        blocks.append(body)
        if m["tag"]:
            require(m["anchor"] == m["tag"], f"{lang} anchor {m['anchor']}")
            tags.append(m["tag"])
            body += r"\tag{" + m["tag"] + "}"
        return "$$\n" + body + "\n$$"

    restored = F02_MATH.sub(restore, doc)
    require(tags == expected, lang + " equation numbers or anchor layout")
    require(len(blocks) == 80 and len(inline) == 331, lang + " GitHub math delimiters")
    require(doc.count("```math\n") == 80 and doc.count("$") == 662,
            lang + " unexpected math delimiter")
    digest = hashlib.sha256(restored.encode("utf-8")).hexdigest()
    require(digest == APPROVED_F02[lang], lang + " differs from approved F02 v0.1")
    print(f"{lang}: 331 inline, 80 fenced, 72 external labels. Approved source recovered.")
    return restored




def check_f02():
    rec = json.loads(read(ROOT / "machine-readable/IEH-F02.json"))
    require(rec["version"] == "v0.1" and len(rec["claims"]) == 25, "F02 version/count")
    signatures = []
    for lang, path in rec["documents"].items():
        doc = read(ROOT / path)
        doc = check_math_layout(doc, lang)
        require(doc.count("2026–2035") == 1 and doc.count("\n> ") == 4, "quotes/window")
        require(len(re.findall(r"^## \d+\.", doc, re.M)) == 10, "sections")
        require(len(re.findall(r"^### A\d\.", doc, re.M)) == 9, "appendices")
        require(len(re.findall(r"^\d+\. ", doc, re.M)) == 16, "bibliography")
        require(all(ref[lang] in doc for ref in rec["sources"].values()), lang)
        require(all(link in doc for link in rec["external_references"]), lang)
        require(len(rec["external_references"]) == rec["reference_count"] == 16, "sources")
        for number, ref in enumerate(rec["references"], 1):
            require(ref["number"] == number and rec["external_references"][number-1] == ref["url"], ref)
            line = next(x for x in doc.splitlines() if x.startswith(str(number) + ". "))
            require(ref["url"] in line, line)
        for item in rec["evidence_ids"]:
            require("| " + item + " |" in doc, item)
        for ref in rec["reference_exceptions"]:
            require(ref["url"] in doc and ref["publisher_reported_doi"] in doc, ref)
        blocks = re.findall(r"\$\$(.*?)\$\$", doc, re.S)
        lines = re.sub(r"\$\$.*?\$\$", "DISPLAY", doc, flags=re.S).splitlines()
        signatures.append((blocks, [(not x, x.count("|"), re.findall(r"\$[^$]+\$|\[\d+(?:, \d+)*\]|F02-[MCD]\d+", x)) for x in lines]))
    require(signatures[0] == signatures[1], "F02 alignment")
    print("F02: aligned paragraphs and equations, 25 entries, 16 sources.")


if __name__ == "__main__":
    check_pair()
    check_f02()
    check_series()
    check_links()
