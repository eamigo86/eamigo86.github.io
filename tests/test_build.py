"""Build the site in a temporary copy and check its output. Standard library only, no network.

    python3 -m unittest discover -s tests -v
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://eamigo86.github.io/"
# Identity of the upstream project this generator was imported from: must never reach the output.
FORBIDDEN = ["toniferr", "Ferreiro", "Couto", "TF-DWG", "Galicia", "Vigo", "antonio-ferreiro"]
# Files that may mention the upstream project (attribution) and this test's own list.
ALLOWED = ("NOTICE", "README.md", "odd/", "tests/")


def make_site(dest: Path) -> Path:
    """Copy the generator and its inputs; the build resolves paths relative to build.py."""
    shutil.copy(ROOT / "build.py", dest / "build.py")
    for d in ("src", "content", "data"):
        shutil.copytree(ROOT / d, dest / d)
    return dest


def run_build(site: Path, *args: str) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k != "GITHUB_TOKEN"}
    return subprocess.run([sys.executable, "build.py", *args], cwd=site, env=env,
                          capture_output=True, text=True, timeout=120)


def read_text_files(base: Path):
    for f in sorted(base.rglob("*")):
        if f.is_file():
            try:
                yield f, f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue  # fonts, images


def tracked_text_files():
    """Text files git tracks or would track, as (relative path, text). Empty outside a git checkout."""
    listing = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                             cwd=ROOT, capture_output=True, text=True)
    for rel in listing.stdout.split() if listing.returncode == 0 else []:
        f = ROOT / rel
        if not f.is_file():
            continue
        try:
            yield rel, f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # fonts, images


class BuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.site = make_site(Path(cls._tmp.name))
        cls.result = run_build(cls.site)
        cls.dist = cls.site / "dist"
        cls.profile = json.loads((ROOT / "content/profile.json").read_text(encoding="utf-8"))

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def page(self, rel: str) -> str:
        self.assertEqual(self.result.returncode, 0, self.result.stderr)
        return (self.dist / rel).read_text(encoding="utf-8")

    def jsonld(self) -> dict:
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', self.page("index.html"), re.S)
        return json.loads(m.group(1))

    def test_languages(self):
        self.assertIn('<html lang="en"', self.page("index.html"))
        self.assertIn('<html lang="es"', self.page("es/index.html"))
        self.assertFalse((self.dist / "gl").exists())
        self.assertFalse((self.dist / "en").exists())

    def test_urls(self):
        en, es = self.page("index.html"), self.page("es/index.html")
        self.assertIn(f'<link rel="canonical" href="{SITE}">', en)
        self.assertIn(f'<link rel="canonical" href="{SITE}es/">', es)
        for html in (en, es):
            self.assertIn(f'hreflang="en" href="{SITE}"', html)
            self.assertIn(f'hreflang="es" href="{SITE}es/"', html)
            self.assertIn(f'hreflang="x-default" href="{SITE}"', html)
            self.assertNotIn('hreflang="gl"', html)
        self.assertIn(f'property="og:url" content="{SITE}"', en)
        self.assertIn('property="og:locale" content="en_US"', en)
        self.assertIn('property="og:locale" content="es_ES"', es)
        sitemap = self.page("sitemap.xml")
        self.assertIn(f"<loc>{SITE}</loc>", sitemap)
        self.assertIn(f"<loc>{SITE}es/</loc>", sitemap)
        self.assertNotIn("/gl/", sitemap)

    def test_json_ld(self):
        ld = self.jsonld()
        self.assertEqual(ld["name"], "Ernesto Pérez Amigo")
        self.assertEqual(ld["jobTitle"], "Senior Backend Developer")
        self.assertEqual(ld["address"]["addressRegion"], "Florida")
        self.assertEqual(ld["address"]["addressCountry"], "US")
        self.assertEqual(ld["alumniOf"], "Universidad de las Ciencias Informáticas")
        self.assertNotIn("worksFor", ld)

    def test_no_upstream_identity(self):
        leaks = []
        for f, text in read_text_files(self.dist):
            leaks += [f"{f.relative_to(self.dist)}: {w}" for w in FORBIDDEN if w.lower() in text.lower()]
        for rel, text in tracked_text_files():
            if not rel.startswith(ALLOWED):
                leaks += [f"{rel}: {w}" for w in FORBIDDEN if w.lower() in text.lower()]
        self.assertEqual(leaks, [])

    def test_email_is_never_written_joined(self):
        """The address lives split in profile.json only, so scrapers of the repo do not get it."""
        email = self.profile["email"]
        joined = f'{email["user"]}@{email["domain"]}'
        self.assertEqual([rel for rel, text in tracked_text_files() if joined in text], [])

    def test_email_is_obfuscated(self):
        email = self.profile["email"]
        joined = f'{email["user"]}@{email["domain"]}'
        for rel in ("index.html", "es/index.html", "404.html"):
            html = self.page(rel)
            self.assertNotIn(joined, html)
            self.assertNotIn("mailto:", html)
            self.assertIn(f'data-u="{email["user"]}"', html)

    def test_revision_is_the_release_tag_when_given(self):
        # Without --rev the revision is the build year and month.
        self.assertIn(f"REV {date.today():%y.%m}<", self.page("index.html"))
        with tempfile.TemporaryDirectory() as tmp:
            site = make_site(Path(tmp))
            self.assertEqual(run_build(site, "--rev", "v2026.11.02").returncode, 0)
            html = (site / "dist/index.html").read_text(encoding="utf-8")
            self.assertIn("<dd>2026.11.02</dd>", html)
            self.assertIn("REV 26.11.02<", html)

    def test_theme_follows_the_system_and_falls_back_to_dark(self):
        script = (self.dist / "assets/js/theme.js").read_text(encoding="utf-8")
        self.assertIn("(prefers-color-scheme: light)", script)
        for rel in ("index.html", "es/index.html"):
            html = self.page(rel)
            # No theme is pinned in the markup: without JavaScript the dark base stylesheet applies.
            self.assertNotRegex(html, r"<html[^>]*data-theme=")
            self.assertIn('<meta name="theme-color" media="(prefers-color-scheme: light)" content="#f3f0e7">', html)
            self.assertIn('<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0a1a2f">', html)

    def test_contact_profiles_open_in_a_new_tab(self):
        for rel in ("index.html", "es/index.html"):
            html = self.page(rel)
            for url in (self.profile["links"]["linkedin"], self.profile["links"]["github"]):
                self.assertIn(f'<a class="contact-item" href="{url}" target="_blank" rel="noopener">', html)

    def test_headline_names_no_employer(self):
        for rel in ("index.html", "es/index.html"):
            html = self.page(rel)
            hero = re.search(r'<section class="hero".*?</section>', html, re.S).group(0)
            head = html.split("<body", 1)[0]
            for text in (hero, head):
                for employer in ("International Security Networks", "ISN"):
                    self.assertNotIn(employer, text)

    def test_missing_translation_fails_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = make_site(Path(tmp))
            path = site / "content/career.json"
            career = json.loads(path.read_text(encoding="utf-8"))
            career["entries"][0]["role"] = {"en": "Only English"}
            path.write_text(json.dumps(career), encoding="utf-8")
            result = run_build(site)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing 'es' translation", result.stderr)

    def test_single_star_is_singular(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = make_site(Path(tmp))
            projects = (json.loads(f.read_text(encoding="utf-8"))
                        for f in sorted((site / "content/projects").glob("*.json")))
            repo_name = next(p["repo"] for p in projects if p.get("featured") and p.get("repo"))
            path = site / "data/github.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            for repo in data["repos"]:
                if repo["full_name"] == repo_name:
                    repo["stars"] = 1
            path.write_text(json.dumps(data), encoding="utf-8")
            self.assertEqual(run_build(site).returncode, 0)
            self.assertIn("<strong>1</strong> star</span>",
                          (site / "dist/index.html").read_text(encoding="utf-8"))
            self.assertIn("<strong>1</strong> estrella</span>",
                          (site / "dist/es/index.html").read_text(encoding="utf-8"))

    def test_release_build_succeeds(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = make_site(Path(tmp))
            result = run_build(site, "--release")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((site / "dist/es/index.html").is_file())


if __name__ == "__main__":
    unittest.main()
