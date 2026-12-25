"""Keep third-party scripts and inline handlers out of the published pages."""
from html.parser import HTMLParser
from pathlib import Path
import subprocess

SCRIPTS = {"js/random-quote.js", "js/lightbox-plus-jquery.min.js"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path

    def handle_starttag(self, tag, attrs):
        for name, _ in attrs:
            if name.startswith("on"):
                raise ValueError(f"{self.path} has an inline handler at line {self.getpos()[0]}")
        if tag == "base":
            raise ValueError(f"{self.path} changes the base URL")
        if tag == "script":
            src = dict(attrs).get("src")
            prefix = "../" * (len(self.path.parts) - 1)
            if src not in {prefix + script for script in SCRIPTS}:
                raise ValueError(f"{self.path} has an unexpected script at line {self.getpos()[0]}")


for filename in subprocess.check_output(["git", "ls-files", "-z", "*.html"], text=True).split("\0"):
    if filename:
        page = Path(filename)
        Page(page).feed(page.read_text(encoding="utf-8"))
