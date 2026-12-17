import re, os, glob, urllib.parse, sys

os.chdir(r"C:\Work\ICT-Lehre-Portfolio\public")
bad = set()
for p in glob.glob("**/*.html", recursive=True):
    s = open(p, encoding="utf-8").read()
    base = os.path.dirname(p)
    for tag in re.findall(r'<a [^>]*class="[^"]*internal[^"]*"[^>]*>', s):
        m = re.search(r'href="([^"#]*)', tag)
        if not m or not m.group(1):
            continue
        t = os.path.normpath(os.path.join(base, urllib.parse.unquote(m.group(1))))
        if not any(os.path.exists(x) for x in (t, t + ".html", os.path.join(t, "index.html"))):
            bad.add((p, m.group(1)))
sys.stdout.reconfigure(encoding="utf-8")
for b in sorted(bad):
    print("BROKEN", *b)
print("broken:", len(bad))
