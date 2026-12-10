#!/usr/bin/env python3
"""The store's titles and descriptions in other languages.

The owl files and their meta stay English. i18n/<lang>.json holds the translations, by kind and id:

  { "widgets": { "<author>/<name>": { "name": "...", "description": "...",
                                      "source": { "name": "<English name>", "description": "<English description>" } } },
    "apps": { ... }, "faces": { ... }, "panels": { ... } }

name and description are each optional; "source" holds the English text each was translated from.
languages.txt lists the languages the store publishes, and the launcher asks for exactly those.

  tools/i18n.py build [--out _site]   after `owl.jar index`: writes <out>/<lang>/index.json, apps.json,
                                      faces.json and panels.json, copies of the English ones with only name and
                                      description translated, and prints what's missing or stale
  tools/i18n.py check [--rev <rev>]   the rules review CI holds i18n/ and languages.txt to, on the
                                      working tree or, with --rev, on a commit read out of git
  tools/i18n.py todo [--lang <lang>]  after `owl.jar index`: what each language is missing or has stale,
                                      as JSON with the English text: {lang: {kind: {id: {field: English}}}}
  tools/i18n.py apply <file|->        writes translations in the same shape into i18n/<lang>.json, each
                                      field's source set to the catalog's English, ids kept sorted

A translation whose source no longer matches the English text (the English changed since) is stale:
the entry keeps its English text until someone translates it again.
"""
import argparse
import copy
import json
import os
import re
import subprocess
import sys

# kind: (catalog, its list's key, the file that makes a folder one)
KINDS = {
    "widgets": ("index.json", "widgets", "widget.owl"),
    "apps": ("apps.json", "apps", "app.owl"),
    "faces": ("faces.json", "faces", "face.owl"),
    "panels": ("panels.json", "panels", "panel.owl"),
}
FIELDS = ("name", "description")
LANG = re.compile(r"^[a-z]{2,3}(-[A-Za-z]{2,4})?$")
MAX_DESCRIPTION = 200


def parse_languages(text):
    return [l for l in (line.split("#", 1)[0].strip() for line in text.splitlines()) if l]


class Tree:
    """The repository's files, in the working tree or at a commit."""

    def __init__(self, rev=None):
        self.rev = rev
        if rev:
            out = subprocess.run(["git", "ls-tree", "-r", "--name-only", rev, "--", "widgets", "apps", "faces", "panels", "i18n", "languages.txt"],
                                 check=True, capture_output=True, text=True).stdout
            self.files = set(out.splitlines())
        else:
            self.files = set()
            for top in ("widgets", "apps", "faces", "panels", "i18n"):
                for d, _, names in os.walk(top):
                    self.files.update(os.path.join(d, n) for n in names)
            if os.path.isfile("languages.txt"):
                self.files.add("languages.txt")

    def read(self, path):
        if self.rev:
            return subprocess.run(["git", "cat-file", "blob", f"{self.rev}:{path}"],
                                  check=True, capture_output=True).stdout.decode("utf-8")
        with open(path, encoding="utf-8") as f:
            return f.read()

    def ids(self, kind):
        ids = set()
        for f in self.files:
            parts = f.split("/")
            if len(parts) == 4 and parts[0] == kind and parts[3] == KINDS[kind][2]:
                ids.add(parts[1] + "/" + parts[2])
        return ids


def check(rev):
    tree = Tree(rev)
    errors = []

    def error(path, msg):
        errors.append((path, msg))

    langs = []
    if "languages.txt" not in tree.files:
        error("languages.txt", "languages.txt is missing")
    else:
        langs = parse_languages(tree.read("languages.txt"))
        for lang in langs:
            if not LANG.match(lang):
                error("languages.txt", f"{lang!r} isn't a language code like de or pt-BR")
        for lang in sorted({l for l in langs if langs.count(l) > 1}):
            error("languages.txt", f"{lang} is listed twice")
    files = {f[len("i18n/"):-len(".json")] for f in tree.files
             if f.startswith("i18n/") and f.endswith(".json") and f.count("/") == 1}
    for f in sorted(tree.files):
        if f.startswith("i18n/") and not (f.endswith(".json") and f.count("/") == 1):
            error(f, "i18n/ holds only <language>.json files")
    for lang in langs:
        if lang not in files:
            error("languages.txt", f"{lang} is listed, but there's no i18n/{lang}.json")
    for lang in sorted(files - set(langs)):
        error(f"i18n/{lang}.json", f"{lang} isn't in languages.txt")

    ids = {kind: tree.ids(kind) for kind in KINDS}
    for lang in sorted(files):
        path = f"i18n/{lang}.json"
        try:
            data = json.loads(tree.read(path))
        except (ValueError, UnicodeDecodeError) as e:
            error(path, f"isn't valid JSON: {e}")
            continue
        if not isinstance(data, dict):
            error(path, "must be an object of kinds: widgets, apps, faces, panels")
            continue
        for kind, entries in data.items():
            if kind not in KINDS:
                error(path, f"unknown kind {kind!r}: only widgets, apps, faces and panels")
                continue
            if not isinstance(entries, dict):
                error(path, f"{kind} must be an object keyed by id")
                continue
            for id, t in entries.items():
                where = f"{kind} {id}"
                if id not in ids[kind]:
                    error(path, f"{where}: there's no {kind}/{id}/{KINDS[kind][2]}")
                if not isinstance(t, dict):
                    error(path, f"{where} must be an object")
                    continue
                for key in t:
                    if key not in FIELDS + ("source",):
                        error(path, f"{where}: unknown key {key!r}: only name, description and source")
                source = t.get("source")
                if not isinstance(source, dict):
                    error(path, f"{where} needs a source: the English text it was translated from")
                    source = {}
                for key in source:
                    if key not in FIELDS:
                        error(path, f"{where}: unknown key {key!r} in source: only name and description")
                for field in FIELDS:
                    if field not in t:
                        continue
                    if not isinstance(t[field], str) or not t[field].strip():
                        error(path, f"{where}: {field} must be a text")
                    if not isinstance(source.get(field), str):
                        error(path, f"{where}: source needs the English {field} it was translated from")
                if isinstance(t.get("description"), str) and len(t["description"]) > MAX_DESCRIPTION:
                    error(path, f"{where}: the description is {len(t['description'])} characters, over {MAX_DESCRIPTION}")
                if not any(field in t for field in FIELDS):
                    error(path, f"{where} translates neither name nor description")

    for path, msg in errors:
        print(f"::error file={path}::{msg}")
    if not errors:
        print(f"translations: {', '.join(langs) or 'no languages'} checked", file=sys.stderr)
    return 1 if errors else 0


def read_catalogs():
    catalogs = {}
    for kind, (name, key, _) in KINDS.items():
        with open(name, encoding="utf-8") as f:
            catalogs[kind] = json.load(f)
    return catalogs


def read_translations(lang):
    try:
        with open(f"i18n/{lang}.json", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def todo(only):
    langs = [l for l in parse_languages(open("languages.txt", encoding="utf-8").read()) if not only or l == only]
    catalogs = read_catalogs()
    out = {}
    for lang in langs:
        tr = read_translations(lang)
        for kind, (_, key, _) in KINDS.items():
            entries = tr.get(kind, {})
            for e in catalogs[kind][key]:
                t = entries.get(e["id"], {})
                for field in FIELDS:
                    if not e.get(field):
                        continue
                    if field not in t or t.get("source", {}).get(field) != e[field]:
                        out.setdefault(lang, {}).setdefault(kind, {}).setdefault(e["id"], {})[field] = e[field]
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()
    print(", ".join(f"{lang}: {sum(len(f) for k in v.values() for f in k.values())} to translate" for lang, v in out.items())
          or "nothing to translate", file=sys.stderr)
    return 0


def apply(path):
    new = json.load(sys.stdin if path == "-" else open(path, encoding="utf-8"))
    catalogs = read_catalogs()
    english = {kind: {e["id"]: e for e in catalogs[kind][key]} for kind, (_, key, _) in KINDS.items()}
    langs = parse_languages(open("languages.txt", encoding="utf-8").read())
    for lang, kinds in new.items():
        if lang not in langs:
            print(f"{lang} isn't in languages.txt", file=sys.stderr)
            return 1
        tr = read_translations(lang)
        for kind, entries in kinds.items():
            for id, fields in entries.items():
                e = english[kind].get(id)
                if e is None:
                    print(f"{lang}: {kind} {id} isn't in {KINDS[kind][0]}", file=sys.stderr)
                    return 1
                t = tr.setdefault(kind, {}).setdefault(id, {})
                for field, text in fields.items():
                    if field not in FIELDS:
                        print(f"{lang}: {kind} {id}: only name and description", file=sys.stderr)
                        return 1
                    t[field] = text
                    t.setdefault("source", {})[field] = e[field]
                t["source"] = {f: t["source"][f] for f in FIELDS if f in t["source"]}
                tr[kind][id] = {**{f: t[f] for f in FIELDS if f in t}, "source": t["source"]}
            tr[kind] = dict(sorted(tr[kind].items()))
        ordered = {kind: tr[kind] for kind in KINDS if kind in tr}
        with open(f"i18n/{lang}.json", "w", encoding="utf-8") as f:
            json.dump(ordered, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(f"{lang}: {sum(len(v) for v in kinds.values())} entries written", file=sys.stderr)
    return 0


def build(out):
    langs = parse_languages(open("languages.txt", encoding="utf-8").read())
    catalogs = read_catalogs()
    for lang in langs:
        try:
            with open(f"i18n/{lang}.json", encoding="utf-8") as f:
                tr = json.load(f)
        except FileNotFoundError:
            print(f"::warning::{lang} is in languages.txt, but there's no i18n/{lang}.json", file=sys.stderr)
            tr = {}
        counts = {"translated": 0, "missing": 0, "stale": 0}
        stale = []
        dest = os.path.join(out, lang)
        tmp = dest + ".tmp"
        os.makedirs(tmp, exist_ok=True)
        for kind, (name, key, _) in KINDS.items():
            catalog = copy.deepcopy(catalogs[kind])
            entries = tr.get(kind, {})
            known = set()
            for e in catalog[key]:
                known.add(e["id"])
                t = entries.get(e["id"], {})
                source = t.get("source", {})
                for field in FIELDS:
                    if field not in t:
                        counts["missing"] += 1
                    elif source.get(field) != e[field]:
                        counts["stale"] += 1
                        stale.append(f"{kind} {e['id']} {field}")
                    else:
                        e[field] = t[field]
                        counts["translated"] += 1
            for id in sorted(set(entries) - known):
                print(f"::warning file=i18n/{lang}.json::{kind} {id} isn't in {name}", file=sys.stderr)
            with open(os.path.join(tmp, name), "w", encoding="utf-8") as f:
                json.dump(catalog, f, ensure_ascii=False, separators=(",", ":"))
        if os.path.isdir(dest):
            for n in os.listdir(dest):
                os.remove(os.path.join(dest, n))
            os.rmdir(dest)
        os.rename(tmp, dest)
        print(f"{lang}: {counts['translated']} translated, {counts['missing']} missing, {counts['stale']} stale"
              + (f" ({', '.join(stale[:10])}{', ...' if len(stale) > 10 else ''})" if stale else ""))
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--out", default="_site")
    c = sub.add_parser("check")
    c.add_argument("--rev")
    t = sub.add_parser("todo")
    t.add_argument("--lang")
    ap = sub.add_parser("apply")
    ap.add_argument("file")
    a = p.parse_args()
    if a.cmd == "apply" and a.file != "-":
        a.file = os.path.abspath(a.file)
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    if a.cmd == "todo":
        return todo(a.lang)
    if a.cmd == "apply":
        return apply(a.file)
    return build(a.out) if a.cmd == "build" else check(a.rev)


if __name__ == "__main__":
    sys.exit(main())
