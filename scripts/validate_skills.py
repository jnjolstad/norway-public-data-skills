"""Frontmatter-validator for SKILL.md files.

Regler (kopiert, ikke avhengig av annet prosjekt):
- Filen ligger i skills/<navn>/SKILL.md.
- Frontmatter starter og slutter med linjen ---.
- name er obligatorisk, lowercase-bindestrek, og lik mappenavnet.
- description er obligatorisk, maks 1024 tegn, starter med en utløserfrase
  ("Bruk når" eller "Use when").
"""
import os
import re

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TRIGGER_RE = re.compile(r"^(Bruk når|Use when) \S")
MAX_DESC = 1024


def parse_frontmatter(text):
    """Returnerer (dict, feilliste). Enkel parser for key: value-linjer."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, ["mangler frontmatter (første linje må være ---)"]
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, ["frontmatter er ikke avsluttet med ---"]
    data = {}
    for raw in lines[1:end]:
        if not raw.strip():
            continue
        if ":" not in raw:
            return None, ["ugyldig frontmatter-linje: %r" % raw]
        key, value = raw.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    return data, []


def validate_skill_file(path, folder_name):
    """Returnerer liste med feil (tom liste = gyldig)."""
    errors = []
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        return ["kan ikke lese fil: %s" % exc]
    data, ferr = parse_frontmatter(text)
    if ferr:
        return ferr
    name = data.get("name", "")
    if not name:
        errors.append("name mangler")
    elif not NAME_RE.match(name):
        errors.append("name %r er ikke lowercase-bindestrek" % name)
    elif name != folder_name:
        errors.append("name %r må være lik mappenavnet %r" % (name, folder_name))
    desc = data.get("description", "")
    if not desc:
        errors.append("description mangler")
    else:
        if len(desc) > MAX_DESC:
            errors.append("description er %d tegn (maks %d)" % (len(desc), MAX_DESC))
        if not TRIGGER_RE.match(desc):
            errors.append("description må starte med utløserfrasen 'Bruk når' eller 'Use when'")
    return errors


def validate_skills_dir(skills_dir):
    """Validerer alle skills/<navn>/SKILL.md. Returnerer {sti: [feil]}."""
    report = {}
    for folder in sorted(os.listdir(skills_dir)):
        path = os.path.join(skills_dir, folder, "SKILL.md")
        if os.path.isfile(path):
            report[path] = validate_skill_file(path, folder)
    return report


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "skills"
    bad = 0
    for p, errs in validate_skills_dir(target).items():
        if errs:
            bad += 1
            print("FEIL", p, *errs, sep="\n  ")
        else:
            print("OK", p)
    sys.exit(1 if bad else 0)
