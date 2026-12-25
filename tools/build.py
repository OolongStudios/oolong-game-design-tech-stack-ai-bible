"""Checks every bible note and builds what the AI reads, in the _build folder next to the vault:
  Recipes/<recipe>.md  the recipe plus the full text of every note it uses
  bible.md             every note in one file
and copies bible.md to ai/bible.md in the vault, so it is in the repo too (readable on GitHub).
Commit ai/bible.md with your note changes; the publish workflow commits it if you forget.

Run from anywhere:  python tools/build.py
Exit code 1 if any note has an error (the output is still built from the valid notes).
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / (ROOT.name + "_build")   # outside the vault, never edited by hand
REPO_COPY = ROOT / "ai" / "bible.md"          # committed copy of bible.md, never edited by hand
TITLE = "AI Game Design Tech Stack Bible"

# folder, type, section title (bible.md lists types in this order)
TYPES = [
    ("Engines", "engine", "Engines"),
    ("Recipes", "recipe", "Recipes"),
    ("Techniques", "technique", "Techniques"),
    ("Languages", "language", "Languages"),
    ("File Formats", "file-format", "File Formats"),
    ("Pipelines", "pipeline", "Pipelines"),
    ("Tools", "tool", "Tools"),
    ("Game Examples", "game-example", "Game Examples"),
    ("References", "reference", "References"),
    ("Utilities", "utility", "Utilities"),
]
NOTE_FOLDERS = [f for f, _, _ in TYPES]
TYPE_ORDER = [t for _, t, _ in TYPES]
TYPE_TITLE = {t: title for _, t, title in TYPES}
NEEDS_SETTINGS = {"recipe", "utility"}
NEEDS_AI_VIEW = {"engine", "language", "file-format", "tool"}
NEEDS_AI_ACCESS = {"engine", "language", "file-format"}
NEEDS_LINK = {"engine", "technique", "language", "file-format", "pipeline", "tool", "game-example", "reference", "utility"}   # every note but recipes links its docs
LIST_PROPS = ("engines", "layer")   # required, values from Tags.md


def read_tags():
    """Allowed values per property, from the tables in Tags.md."""
    tags, current = {}, None
    for line in (ROOT / "Tags.md").read_text(encoding="utf8").splitlines():
        if m := re.match(r"^##\s+([\w-]+)", line):
            current = m.group(1).lower()
            tags[current] = set()
        elif current and (m := re.match(r"^\|\s*`([^`]+)`\s*\|", line)):
            tags[current].add(m.group(1))
    return tags


def parse_list(value):
    value = value.strip()
    if not value:
        return []
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    items = re.findall(r'"[^"]*"|[^,]+', value)
    return [i.strip().strip('"').strip() for i in items if i.strip().strip('"').strip()]


def parse_note(path):
    text = path.read_text(encoding="utf8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text.replace("\r\n", "\n"), re.S)
    if not m:
        return None, text
    props = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            props[key.strip()] = value.strip()
    return props, m.group(2)


def plain(text):
    """[[Note]] or [[Note|label]] -> plain text, for the AI."""
    return re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), text)


def main():
    tags = read_tags()
    notes, errors = [], []
    names = set()

    for folder in NOTE_FOLDERS:
        for path in sorted((ROOT / folder).glob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            props, body = parse_note(path)
            if props is None:
                errors.append(f"{rel}: no properties block (--- ... ---) at the top")
                continue
            note = {
                "name": props.get("title", "").strip() or path.stem,   # title: for names a file can't have (C#)
                "rel": rel,
                "type": props.get("type", "").strip(),
                "engines": parse_list(props.get("engines", "")),
                "layer": parse_list(props.get("layer", "")),
                "ai-access": props.get("ai-access", "").strip(),
                "aliases": parse_list(props.get("aliases", "")),
                "combos": parse_list(props.get("combos", "")),
                "body": body.strip(),
            }
            names.add(note["name"].lower())
            names.add(path.stem.lower())
            names.update(a.lower() for a in note["aliases"])

            if note["type"] not in tags.get("type", set()):
                errors.append(f"{rel}: type '{note['type']}' is not in Tags.md")
            expected = dict((f, t) for f, t, _ in TYPES).get(folder)
            if note["type"] and note["type"] != expected:
                errors.append(f"{rel}: type '{note['type']}' belongs in another folder (this folder is for '{expected}')")
            for prop in LIST_PROPS:
                if not note[prop]:
                    errors.append(f"{rel}: {prop} is empty")
                for value in note[prop]:
                    if value not in tags.get(prop, set()):
                        errors.append(f"{rel}: {prop} '{value}' is not in Tags.md")
            if note["ai-access"] and note["ai-access"] not in tags.get("ai-access", set()):
                errors.append(f"{rel}: ai-access '{note['ai-access']}' is not in Tags.md")
            if note["type"] in NEEDS_AI_ACCESS and not note["ai-access"]:
                errors.append(f"{rel}: {note['type']} notes need ai-access (text, mixed or binary)")
            lines = [l for l in note["body"].splitlines() if l.strip()]
            if not lines or lines[0].startswith("**"):
                errors.append(f"{rel}: first line must be the one-line definition")
            if note["type"] in NEEDS_LINK and not re.search(r"https?://", note["body"]):
                errors.append(f"{rel}: {note['type']} notes need a link to the official docs (https://...)")
            if "[[" in re.sub(r"`[^`\n]*`", "", plain(note["body"])):
                errors.append(f"{rel}: a [[link]] the build can't read (its label has a ] in it), so it would leak into bible.md")
            if note["type"] == "utility":
                tool = path.parent / path.stem
                if not tool.is_dir() or not any(f.is_file() for f in tool.rglob("*")):
                    errors.append(f"{rel}: needs a folder '{path.stem}' next to it with the tool's files")
            if note["type"] in NEEDS_SETTINGS and "**Settings:**" not in note["body"]:
                errors.append(f"{rel}: {note['type']} notes need a **Settings:** line")
            if note["type"] in NEEDS_AI_VIEW and "**AI view:**" not in note["body"]:
                errors.append(f"{rel}: {note['type']} notes need an **AI view:** line")
            if note["type"] == "engine" and not re.search(r"(?m)^## ", note["body"]):
                errors.append(f"{rel}: engine notes need ## sections listing the engine's features (see _Templates/Engine.md)")
            if note["type"] == "engine" and note["combos"]:
                errors.append(f"{rel}: engine notes link their pages in the ## sections, not in combos")
            notes.append(note)

    # Links to notes that don't exist yet: not errors, just a to-write list.
    missing = {}
    for note in notes:
        for link in re.findall(r"\[\[([^\]|]+)", note["body"] + " " + " ".join(note["combos"])):
            if re.search(r"\.(svg|png|jpe?g|gif|webp|pdf)$", link.strip(), re.I):
                continue  # an embedded picture, not a note
            if link.strip().lower() not in names:
                missing.setdefault(link.strip(), []).append(note["name"])

    # Build output, outside the vault: one file per recipe (with every note it uses), plus bible.md.
    out_dir = OUT
    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "Recipes").mkdir(parents=True)
    by_name = {}
    for n in notes:
        by_name[n["name"].lower()] = n
        by_name.setdefault(Path(n["rel"]).stem.lower(), n)
        for a in n["aliases"]:
            by_name.setdefault(a.lower(), n)

    header = [
        "Use these terms exactly as defined here, including their Settings.",
        "Each note says which engines it applies to and how readable it is for an AI (ai-access: text, mixed or binary).",
        "If you use a technology or technique that isn't defined here, say so.",
        "",
    ]

    def entry(n):
        aliases = [a for a in n["aliases"] if a.lower() != n["name"].lower()]
        aka = f" (aka {', '.join(aliases)})" if aliases else ""
        meta = f"*Engines: {', '.join(n['engines'])} · Layer: {', '.join(n['layer'])}"
        meta += f" · AI access: {n['ai-access']}*" if n["ai-access"] else "*"
        body = re.sub(r"(?m)^## ", "#### ", plain(n["body"]))   # a note's sections sit under its ### heading
        lines = [f"### {n['name']}{aka}", meta, body]
        if n["combos"]:
            lines.append(f"**Combos:** {', '.join(plain(c) for c in n['combos'])}")
        return lines + [""]

    def grouped(chosen):
        lines = []
        for t in TYPE_ORDER:
            group = sorted((n for n in chosen if n["type"] == t), key=lambda n: n["name"].lower())
            if group:
                lines += [f"## {TYPE_TITLE[t]}", ""]
                for n in group:
                    lines += entry(n)
        return lines

    def write(path, lines):
        path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf8", newline="\n")

    recipes = [n for n in notes if n["type"] == "recipe"]
    for r in recipes:
        used, unwritten = [], []
        for link in re.findall(r"\[\[([^\]|]+)", r["body"] + " " + " ".join(r["combos"])):
            hit = by_name.get(link.strip().lower())
            if hit is None:
                if link.strip() not in unwritten:
                    unwritten.append(link.strip())
            elif hit is not r and hit not in used:
                used.append(hit)
        lines = [f"# Recipe: {r['name']}", "", *header, "## Recipe", ""] + entry(r)
        lines += [l.replace("## ", "## Uses: ", 1) if l.startswith("## ") else l for l in grouped(used)]
        if unwritten:
            lines += ["## Not defined yet", "", "Use your best judgement for these, and say what you assumed: " + ", ".join(unwritten)]
        write(out_dir / "Recipes" / f"{r['name']}.md", lines)

    write(out_dir / "bible.md", [f"# {TITLE}", "", *header] + grouped(notes))
    REPO_COPY.parent.mkdir(exist_ok=True)
    shutil.copyfile(out_dir / "bible.md", REPO_COPY)

    print(f"{len(notes)} notes. Built {len(recipes)} recipe file(s) + bible.md in {OUT}, copied bible.md to {REPO_COPY}")
    if missing:
        print(f"\nNot written yet ({len(missing)}), linked from:")
        for link in sorted(missing, key=str.lower):
            print(f"  {link}  <-  {', '.join(sorted(set(missing[link])))}")
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for e in errors:
            print(f"  {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
