"""Validate catalog metadata, approved LF texts, bilingual math and historical locators."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def require(ok, label):
    if not ok:
        raise ValueError(label)


def anchors(text):
    return re.findall(r'<a id="([^"]+)"', text)


def check_links():
    count = 0
    files = list(ROOT.glob("*.md"))
    for folder in ("docs", "formalization", "history"):
        files.extend((ROOT / folder).rglob("*.md"))
    for file in files:
        for href in re.findall(r"\]\(([^)]+)\)", read(file)):
            u = urlsplit(href)
            if u.scheme:
                continue
            dest = (file.parent / unquote(u.path)).resolve() if u.path else file
            require(dest.is_relative_to(ROOT) and dest.is_file(), href)
            if u.fragment:
                require(unquote(u.fragment) in anchors(read(dest)), href)
            count += 1
    print("Local links:", count)


def structure(doc):
    displays = re.findall(r'\$\$\n(.*?)\n\$\$|^\x60{3}math\n(.*?)\n\x60{3}', doc, re.S | re.M)
    inline = re.findall(r'\$[^$\n]+\$', doc)
    tables = [len(t.splitlines()) for t in re.findall(r'(?:^\|.*\|\n)+', doc, re.M)]
    return anchors(doc), displays, inline, tables, len(doc.strip().split('\n\n'))


def check_text(rec, lang):
    path = rec["documents"][lang]
    doc = read(path)
    ids = anchors(doc)
    require(len(ids) == len(set(ids)), path + " duplicate anchor")
    title = doc.split("\n\n")[:2]
    require(title[0][2:] + ("" if lang == "ZH" else ": ") + title[1][3:] == rec["title"][lang], path)
    require(rec["id"] in doc and rec["version"] in doc and rec["orcid"] in doc, path)
    for key, item in rec["claims"].items():
        require(key.startswith(rec["id"][4:] + "-") and item["sections"] and
                set(item["sections"]) <= set(ids), key)
        row = next((s for s in doc.splitlines() if s.startswith("|") and
                    re.search(r"\b" + key + r"\b", s) and item["claim"][lang] in s), "")
        require(row, key + " claim")
        for field in ("counterevidence", "scope"):
            if field in item:
                require(item[field][lang] in row, key + " " + field)
        if key in rec["display_order"]:
            require(row.split("|")[1].strip() == str(rec["display_order"][key]), key + " order")
            require(re.search(r' · '+key+r'\*\*.*?\(#'+re.escape(item["sections"][-1])+r'\)', doc), key + " proof")
        if "(historical)" in row.lower() or "（历史）" in row:
            require("historical" in item["status"]["EN"].lower(), key + " history")
        if key.startswith("F01-"):
            require(item["status"][lang] in row, key + " status")
    index = set(re.findall(r"(?m)^\| *(?:\d+ *\| *)?\[?(F\d+-[MCD]\d+)\b", doc))
    require(index == set(rec["claims"]), path + " missing claim")
    labels = dict(re.findall(r'<a id="(F01-E[^"]+)"></a>\s*\$\$[^$]*?\\tag\{([^}]+)', doc))
    labels.update(re.findall(r'<a id="(eq-[^"]+)"></a>\s*\*\*\(([^)]+)\)', doc))
    require(labels == rec["equation_map"], path + " equation mapping")
    for label, key in re.findall(r'\[([^\]]+)\]\(#(eq-[^)]+)\)', doc):
        num = re.search(r'[（(](A?\d+(?:\.\d+)?)[）)]', label)
        if num:
            require(num[1] == labels[key], label + " points to " + key)
    reserved = set(rec.get("reserved_anchors", []))
    require(not reserved.intersection(labels) and reserved <= set(ids), "reused historical locator")
    require(set(rec["legacy_anchors"][lang]) <= set(ids), path + " legacy")
    for name, source in rec["sources"].items():
        if name not in rec["source_role"]["related_only"]:
            require(source[lang] in doc, name + " missing source")
    for url in rec["external_references"]:
        require(url in doc, url)
    refs = rec.get("references", [])
    if refs:
        require(len(refs) == rec["reference_count"] == len(rec["external_references"]), "references")
        for i, ref in enumerate(refs, 1):
            require(ref["number"] == i and rec["external_references"][i-1] == ref["url"]
                    and any(l.startswith(str(i)+". ") and ref["url"] in l
                            for l in doc.splitlines()), ref)
    for ref in rec.get("reference_exceptions", []):
        require(ref["publisher_reported_doi"] in doc and ref["url"] in doc, ref)
    for item in rec.get("evidence_ids", []):
        require("| " + item + " |" in doc, item)
    require(hashlib.sha256(doc.encode()).hexdigest() == rec["sha256_lf"][lang], path + " changed")
    return structure(doc)


def check_series(catalog):
    seen = set()
    bib, home, root = map(read, ("citation.bib", "README.md", "CITATION.cff"))
    for value in (catalog["orcid"], catalog["archive"]["doi"], catalog["archive"]["version"]):
        require(value in root, value)
    require(catalog["author"] == "Jacob Sha" and catalog["orcid"] == "https://orcid.org/0009-0002-0142-2048", "author")
    for entry in catalog["articles"]:
        key = entry["id"]
        require(key not in seen and key in home, key)
        seen.add(key)
        rec = json.loads(read(entry["record"]))
        for field in ("id", "title", "version", "documents", "keywords", "aliases"):
            require(entry.get(field) == rec.get(field), field)
        for field in ("author", "orcid"):
            require(rec[field] == catalog[field], field)
        require((ROOT / entry["verification"]).is_file(), key)
        require(rec["citation"] == [entry["cff"], "citation.bib"], "citation")
        cff = read(entry["cff"])
        chunk = bib.split("{" + entry["bibtex_key"] + ",")
        require(len(chunk) == 2 and entry["bibtex_key"] in home, key + " BibTeX")
        for value in (entry["title"]["EN"], entry["version"], rec["orcid"], entry["documents"]["EN"]):
            require(value in cff and value in chunk[1].split("\n}")[0], value)
        for lang, path in entry["documents"].items():
            require(path in home and entry["title"][lang] in home and path.endswith("-"+lang+".md"), path)
        old = entry.get("aliases")
        if old:
            for lang, path in old["documents"].items():
                url = rec["history"][old["version"]][lang]
                require(url in home and url.endswith("/"+path) and re.search('/blob/[0-9a-f]{40}/',url), url)
                if path != entry["documents"][lang]:
                    guide = Path("history") / key / Path(path).name
                    text = read(guide)
                    for anchor in rec["legacy_anchors"][lang]:
                        require(anchors(text).count(anchor) == 1 and
                                f"({url}#{anchor})" in text, f"{guide}#{anchor}")
            for version, item in old.get("earlier", {}).items():
                url = rec["history"][version]
                path = item["document"]
                archive = Path("history") / key / Path(path).name
                require(re.search(r"/blob/[0-9a-f]{40}/", url) and url.endswith("/"+path)
                        and url in read(archive.parent / "README.md")
                        and "# "+item["title"] in read(archive).splitlines(), path)
            require(old["bibtex_key"] in bib and rec["history"][old["version"]]["EN"] in bib, key)
        validate_lookup(entry, rec)
        left, right = [check_text(rec, lang) for lang in ("ZH", "EN")]
        for field, x, y in zip(("anchors","display","inline","tables","blocks"), left, right):
            require(x == y, (key, field, str(x)[:50], str(y)[:50]))
        print(key, entry["version"], len(rec["claims"]), "records,", len(left[1]), "displays,", left[-1], "blocks")
    require({"IEH-F01", "IEH-F02"} <= seen, seen)


def validate_lookup(entry, rec):
    ids = set(rec["claims"])
    links = rec["context_links"]
    require(set(links) == ids, "missing context")
    require(set(rec["display_order"]) <= ids, "unknown display order")
    for key, row in links.items():
        historical = "historical" in rec["claims"][key]["status"]["EN"].lower()
        require(row["role"] == ("historical_only" if historical else "related_only"), key)
        require(historical == (not row["theory"] and not row["predictions"]), key)
        require(all(re.fullmatch(r'(C\d+-[A-Z-]+|IEH)\.[a-z]+', code)
                    for code in row["theory"]), key)
        require(all(re.fullmatch(r'PA-\d{2,}', p) for p in row["predictions"]), key)
    for lang, path in entry["documents"].items():
        doc = read(path)
        require(all(k in doc for k in entry["keywords"][lang]), "keyword mismatch")
        for term in rec["search_terms"]:
            require(term[lang].strip() and term["sections"] and
                    set(term["sections"]) <= set(anchors(doc)) and
                    set(term["related_ids"]) <= ids, "invalid topic")
        for draft in rec.get("review_drafts", []):
            original = doc.replace(entry["id"]+" "+entry["version"], entry["id"]+" "+draft["version"], 1)
            require(hashlib.sha256(original.encode()).hexdigest() == draft["sha256_lf"][lang],
                    "approved text drift: "+path)


def find(cat, query):
    q = query.strip().casefold()
    if not q:
        return
    for entry in cat["articles"]:
        rec = json.loads(read(entry["record"]))
        old = rec.get("aliases", {})
        result = {k:rec[k] for k in ("id","version","title","author","orcid","documents")}
        result.update(citation=entry["cff"], theory=cat["theory_basis"],
                      series_status=cat["archive"]["status"], peer_reviewed=rec["peer_reviewed"],
                      relation_scope="Context only. No empirical validation implied.")
        names = [old.get("bibtex_key", ""), *old.get("title", {}).values()]
        for path in old.get("documents", {}).values():
            if path not in rec["documents"].values():
                names.extend((path, Path(path).name))
        versions = {name.casefold(): old["version"] for name in names if name}
        for version, item in old.get("earlier", {}).items():
            path = item["document"]
            for name in (item["title"], path, Path(path).name):
                versions[name.casefold()] = version
        draft = next((x for x in rec.get("review_drafts",[]) if q == x["bibtex_key"].casefold()), None)
        if q in versions:
            result["historical_version"] = versions[q]
            result["historical"] = rec["history"][versions[q]]
        elif draft:
            result["unpublished_draft"] = draft
        elif q.upper() in rec["claims"]:
            key = q.upper()
            result["identifier"] = key
            result["record"] = dict(rec["claims"][key])
            if key in rec["display_order"]:
                result["record"]["display_order"] = rec["display_order"][key]
            result["context"] = rec["context_links"][key]
        elif re.match(r'^(?:pa-|c\d\d-|ieh\.)',q):
            keys = [k for k,v in rec["context_links"].items()
                    if any(q == code.casefold() or q == code.split(".")[0].casefold()
                           for code in v["theory"]+v["predictions"])]
            if not keys:
                continue
            result["related_ids"] = keys
        else:
            labels = [rec["id"],*rec["title"].values(),entry["bibtex_key"],
                      *rec["documents"].values(),rec["author"],rec["orcid"]]
            labels += [s for group in rec["keywords"].values() for s in group]
            topics = [t for t in rec["search_terms"] if any(q in t[l].casefold() for l in ("ZH","EN"))]
            keys = [k for k, row in rec["claims"].items()
                    if any(q in s.casefold() for s in row["claim"].values())]
            if re.match(r'^(?:ieh-)?f\d',q):
                if q not in (rec["id"].casefold(),rec["id"][4:].casefold(),
                             *[Path(p).name.casefold() for p in rec["documents"].values()]):
                    continue
            elif not topics and not keys and not any(q in s.casefold() for s in labels):
                continue
            result.update(keywords=rec["keywords"], matching_topics=topics,
                          matching_claims={k:rec["claims"][k] for k in keys})
        yield result


def check_directory(cat):
    directory = read("formalization/README.md")
    expected = {"formalization/README.md"}
    for paper in cat["articles"]:
        require(set(paper["documents"]) == {"ZH", "EN"}, paper["id"])
        expected.update(paper["documents"].values())
    actual = {file.relative_to(ROOT).as_posix() for file in (ROOT / "formalization").iterdir()}
    require(actual == expected and len(expected) == 1 + 2 * len(cat["articles"]),
            f"Current papers only: {actual ^ expected}")
    for paper in cat["articles"]:
        require(directory.count("## "+paper["id"]+" · "+paper["version"]+"\n") == 1,
                "Directory version "+paper["id"])
        for lang, path in paper["documents"].items():
            link = "["+lang+" · "+paper["title"][lang]+"]("+Path(path).name+")"
            require(directory.count(link) == 1, "Directory title/path "+path)


def cross_repo(cat, parent):
    """Read sibling snapshots only. Separate forward validation from pending backlinks."""
    machine = parent / 'Information-Existence-Hypothesis' / 'machine-readable'
    predictions = parent / 'IEH-predictions'
    def rows(name):
        return {v["id"]:v for v in json.loads(read(machine / (name+".json")))}
    theory, pa = rows("claims"), rows("predictions")
    papers, index = rows("formalizations"), rows("formalization-claims")
    pending = []
    for x in cat["articles"]:
        rec = json.loads(read(x["record"]))
        for key, ctx in rec["context_links"].items():
            for code in ctx["theory"]:
                require(code in theory, key+" missing "+code)
                for lang in ("zh","en"):
                    path, line = theory[code]["basis"][lang].split("#L")
                    require(code in read(machine.parent/path).splitlines()[int(line)-1], code+" matrix")
            for code in ctx["predictions"]:
                require(code in pa, key+" missing "+code)
                data = json.loads(read(predictions/"metadata"/(code+".json")))
                require(data["id"] == code and data["version"] == pa[code]["version"], code+" metadata")
                for lang, path in pa[code]["files"].items():
                    require(path == data["languages"][lang]["file"] and code in read(predictions/path), path)
        cached = papers.get(x["id"], {})
        if (any(cached.get(field) != rec[field] for field in
                ("search_terms", "context_links", "display_order", "history", "aliases"))
                or cached.get("version") != x["version"] or set(cached.get("entries",[])) != set(rec["claims"])
                or any(cached.get("basis",{}).get(l.lower()) != p for l,p in x["documents"].items())
                or any(index.get(k,{}).get("sections") != v["sections"] for k,v in rec["claims"].items())):
            pending.append(x["id"])
    print("Forward context verified. Pending theory catalog refresh:", pending)
    return pending


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--find", help="Exact claim ID, title, keyword, filename or citation key")
    parser.add_argument("--cross-repo", nargs="?", type=Path, const=ROOT.parent,
                        help="Read sibling repositories. Report stale reverse links separately.")
    args = parser.parse_args()
    catalog = json.loads(read("machine-readable/series.json"))
    if args.find is None:
        check_series(catalog)
        check_directory(catalog)
        check_links()
        if args.cross_repo:
            cross_repo(catalog, args.cross_repo.resolve())
    else:
        results = list(find(catalog, args.find))
        print(json.dumps(results, ensure_ascii=False, indent=2))
        raise SystemExit(0 if results else 1)
