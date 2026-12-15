"""Checks the static site: every local link and image resolves, images have alt text,
pages have a title, and the download page names the same version as the app build script.
Usage: python3 scripts/check_site.py   (exit 1 on problems)
"""
import html.parser, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = sorted(ROOT.glob("*.html"))


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.ids, self.problems, self.title = [], set(), [], False
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "title":
            self._in_title = True
        for key in ("href", "src"):
            if key in a and a[key]:
                self.refs.append((tag, a[key]))
        if tag == "img" and "alt" not in a:
            self.problems.append(f"<img src={a.get('src')}> has no alt")

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False


def main():
    problems, parsed = [], {}
    for p in PAGES:
        pg = Page()
        pg.feed(p.read_text())
        parsed[p.name] = pg
        if not pg.title:
            problems.append(f"{p.name}: no <title>")
        problems += [f"{p.name}: {x}" for x in pg.problems]
    for name, pg in parsed.items():
        for tag, ref in pg.refs:
            if re.match(r"^(https?:|mailto:)", ref):
                continue
            path, _, frag = ref.partition("#")
            target = name if path in ("", ) else ("index.html" if path in ("./", "/") else path)
            if not (ROOT / target).exists():
                problems.append(f"{name}: broken link {ref}")
            elif frag and target in parsed and frag not in parsed[target].ids:
                problems.append(f"{name}: missing anchor {ref}")
    dl = (ROOT / "download.html").read_text()
    script = ROOT.parent / "music-analysis-app" / "Scripts" / "build-app.sh"
    if script.exists():
        m = re.search(r"^version=([\d.]+)", script.read_text(), re.M)
        if m and f"NoteScope-{m.group(1)}-macOS.zip" not in dl:
            problems.append(f"download.html does not link NoteScope-{m.group(1)}-macOS.zip (app version {m.group(1)})")
    for p in problems:
        print("✗", p)
    print(f"{len(PAGES)} pages, {sum(len(pg.refs) for pg in parsed.values())} links/images, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
