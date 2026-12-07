"""Hub guard-rails, run by CI. Standard library only. Exit code 0 = all checks passed."""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

def check(cond, good, bad):
    print(("PASS " + good) if cond else ("FAIL " + bad))
    if not cond:
        errors.append(bad)

def read(name):
    return open(os.path.join(ROOT, name), encoding="utf-8").read()

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs, self.robots = [], False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "meta" and a.get("name") == "robots" and "noindex" in (a.get("content") or ""):
            self.robots = True

cname = read("CNAME").strip()
check(cname == "dashboard.kalpaantar.com", "CNAME is dashboard.kalpaantar.com", f"CNAME must be dashboard.kalpaantar.com (found {cname!r})")

robots = read("robots.txt")
check("Disallow: /" in robots, "robots.txt blocks crawlers", "robots.txt must contain 'Disallow: /'")

check(os.path.exists(os.path.join(ROOT, ".nojekyll")), ".nojekyll present", ".nojekyll is missing")

for page in ("index.html", "404.html"):
    p = Links()
    p.feed(read(page))
    check(p.robots, f"{page} has noindex", f"{page} must have <meta name=\"robots\" content=\"noindex, nofollow\">")
    if page == "index.html":
        cards = [h for h in p.hrefs if h != "/"]
        bad = [h for h in cards if not re.fullmatch(r"/[a-z0-9][a-z0-9-]*/", h)]
        check(cards and not bad, f"{len(cards)} dashboard link(s), all relative like /name/",
              f"card links must look like /repository-name/ (bad: {bad or 'no cards'})")

email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
found = [f"{n}: {m.group(0)}" for n in ("index.html", "404.html", "README.md") for m in email.finditer(read(n))]
check(not found, "no email addresses on pages or README", f"email addresses found: {found}")

print("\nALL CHECKS PASSED" if not errors else f"\n{len(errors)} CHECK(S) FAILED")
sys.exit(1 if errors else 0)
