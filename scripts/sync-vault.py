import os, re, shutil, filecmp, sys

V = r"C:\Work\ICT-Lehre-Obsidian"
C = r"C:\Work\ICT-Lehre-Portfolio\content"
SKIPDIRS = {".obsidian", "Vorlagen", "Random Notizen", ".trash"}
SKIPFILES = {"Start hier.md", "TBZ/Administratives/Modul 334 – Überblick.md"}
PRIVATE = "%%privat%%"  # Zeilen mit dieser Markierung kommen nie auf die Website
dry = "--dry" in sys.argv


def norm(p):
    return p.replace(os.sep, "/")


def public_text(txt):
    txt = "".join(l for l in txt.splitlines(keepends=True) if PRIVATE not in l)
    # "Start hier" gibt es nur im Vault, auf der Website ist die Startseite index
    return txt.replace("[[Start hier]]", "[[index|Startseite]]")


att = {}
for dp, dns, fns in os.walk(V):
    dns[:] = [d for d in dns if d not in SKIPDIRS]
    if "Anhänge" in norm(dp).split("/"):
        for f in fns:
            att[f] = os.path.join(dp, f)

out = []
for dp, dns, fns in os.walk(V):
    dns[:] = [d for d in dns if d not in SKIPDIRS and d != "Anhänge"]
    for f in fns:
        if not f.endswith(".md"):
            continue
        rel = norm(os.path.relpath(os.path.join(dp, f), V))
        if rel in SKIPFILES:
            continue
        src = os.path.join(V, rel)
        dst = os.path.join(C, rel)
        txt = public_text(open(src, encoding="utf-8").read())
        if f.startswith("Reflexion") and not re.search(r"^- \S", txt, re.M):
            continue  # leere Reflexion bleibt offline
        old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else None
        if old != txt:
            out.append(("neu " if old is None else "upd ") + rel)
            if not dry:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "w", encoding="utf-8", newline="") as fh:
                    fh.write(txt)
        for name in re.findall(r"\[\[([^\]|#]+)", txt):
            name = name.strip()
            if name in att:
                arel = os.path.relpath(att[name], V)
                adst = os.path.join(C, arel)
                if not (os.path.exists(adst) and filecmp.cmp(att[name], adst, shallow=False)):
                    out.append("att " + norm(arel))
                    if not dry:
                        os.makedirs(os.path.dirname(adst), exist_ok=True)
                        shutil.copy2(att[name], adst)

sys.stdout.reconfigure(encoding="utf-8")
print("\n".join(sorted(set(out))))
print(len(set(out)), "Dateien")
