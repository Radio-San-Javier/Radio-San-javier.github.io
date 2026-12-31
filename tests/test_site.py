"""Pruebas del sitio generado; no descargan ni reproducen audio."""

import json
import os
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


OUTPUT = Path(os.environ.get("SITE_OUTPUT", "public"))
ROOT = Path(__file__).resolve().parents[1]


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.elements = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class SiteTests(unittest.TestCase):
    def test_home_and_navigation(self):
        home = Document(OUTPUT / "index.html")
        ids = {attrs.get("id") for _, attrs in home.elements}
        self.assertTrue({"live-player-audio", "hoy-tira", "grilla-tabla", "search-button",
                         "search-button-mobile", "mobile-menu-toggle"} <= ids)
        links = {attrs.get("href") for tag, attrs in home.elements if tag == "a"}
        self.assertTrue({"/radio-player.html", "/programas/", "/acerca_de_la_radio/"} <= links)
        for tag, attrs in home.elements:
            if tag == "script":
                url = attrs.get("src", "")
                if url.startswith("/") and not url.startswith("//"):
                    self.assertTrue((OUTPUT / unquote(urlsplit(url).path).lstrip("/")).is_file(), url)

    def test_contact_links(self):
        links = {attrs.get("href") for tag, attrs in Document(OUTPUT / "index.html").elements if tag == "a"}
        self.assertIn("mailto:comunicacionradiosj@gmail.com", links)
        self.assertIn("https://wa.me/5493544537626", links)
        self.assertNotIn("mailto:hello@your_domain.com", links)
        self.assertNotIn("https://link-to-some-website.com/", links)

    def test_players_preserve_stream_and_do_not_autoplay(self):
        radio = json.loads((ROOT / "data/radio.json").read_text(encoding="utf-8"))
        for page in ("index.html", "radio-player.html"):
            with self.subTest(page=page):
                elements = Document(OUTPUT / page).elements
                sources = [attrs.get("src") for tag, attrs in elements if tag == "source"]
                self.assertIn(radio["streamUrl"], sources)
                audio = [attrs for tag, attrs in elements if tag == "audio"]
                self.assertTrue(audio)
                self.assertTrue(all(a.get("preload") == "none" and "autoplay" not in a for a in audio))

    def test_search_index_and_targets(self):
        entries = json.loads((OUTPUT / "index.json").read_text(encoding="utf-8"))
        self.assertTrue(entries)
        self.assertIn("Acha y Machete #104", {entry["title"] for entry in entries})
        for entry in entries:
            url = entry["permalink"]
            path = OUTPUT / unquote(urlsplit(url).path).lstrip("/")
            if url.endswith("/"):
                path /= "index.html"
            self.assertTrue(path.is_file(), url)

    def test_demo_pages_are_not_published(self):
        entries = json.loads((OUTPUT / "index.json").read_text(encoding="utf-8"))
        indexed = {entry["permalink"] for entry in entries}
        paths = ["posts/test-4", "posts/sarsaa", "posts/prueba-desde-decap",
                 "posts/otra-noticia", "programas/es_lo_que_hay/nota-de-ejemplo"]
        for path in paths:
            with self.subTest(path=path):
                self.assertFalse((OUTPUT / path / "index.html").exists())
                self.assertNotIn("/" + path + "/", indexed)

    def test_program_descriptions(self):
        descriptions = {
            "es_lo_que_hay": "Lunes a viernes de 10 a 12 hs.",
            "el_amor_loco": "Lunes de 17 a 18 hs.",
            "jugosas": "Lunes de 20 a 21 hs.",
            "recreo": "Miércoles de 16 a 17 hs.",
            "imaginario": "Jueves de 19 a 21 hs.",
        }
        for program, description in descriptions.items():
            with self.subTest(program=program):
                elements = Document(OUTPUT / "programas" / program / "index.html").elements
                values = [attrs.get("content") for tag, attrs in elements
                          if tag == "meta" and attrs.get("name") == "description"]
                self.assertIn(description, values)

    def test_podcast_feeds(self):
        for program in ("acha_y_machete", "el_horcon_de_mis_mayores"):
            with self.subTest(program=program):
                channel = ET.parse(OUTPUT / "programas" / program / "index.xml").getroot().find("channel")
                self.assertIsNotNone(channel)
                self.assertTrue(channel.findtext("language").startswith("es"))
                self.assertEqual(channel.findtext("itunes:owner/itunes:email", namespaces={
                    "itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd"
                }), "comunicacionradiosj@gmail.com")
                items = channel.findall("item")
                self.assertTrue(items)
                for item in items:
                    enclosure = item.find("enclosure")
                    self.assertIsNotNone(enclosure)
                    self.assertEqual(enclosure.attrib["type"], "audio/mpeg")
                    self.assertGreater(int(enclosure.attrib["length"]), 0)

    def test_cms_version_is_pinned(self):
        scripts = [attrs.get("src") for tag, attrs in Document(OUTPUT / "admin/index.html").elements
                   if tag == "script"]
        self.assertIn("https://unpkg.com/decap-cms@3.20.0/dist/decap-cms.js", scripts)


if __name__ == "__main__":
    unittest.main()
