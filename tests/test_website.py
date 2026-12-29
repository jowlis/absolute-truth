"""Phase 3: the public website (read-only, escaped, verifiable) and the owner dashboard."""

import hashlib
import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

import dashboard
from core import integrity, killswitch
from knowledge.db import KnowledgeBase
from tests.helpers import load_config, mock_runner, temp_dir
from website import build, pages
from website import verify_chain


def built_site(extra_finding: dict | None = None):
    """Run three mock cycles (plus an optional extra finding) and build the site."""
    data = temp_dir()
    runner = mock_runner(data)
    for _ in range(3):
        runner.run_cycle()
    if extra_finding:
        runner.kb.add_finding(**extra_finding)
    out = temp_dir() / "docs"
    build.build(data, out, load_config())
    return data, out


class WebsiteTests(unittest.TestCase):
    def test_site_has_every_page_and_open_data(self):
        _, out = built_site()
        for name in ("index.html", "roadmap.html", "findings.html", "path.html", "rules.html",
                     "updates.html", "verify.html", "about.html", "corrections.html",
                     "cite.html", "style.css", "verify_chain.py",
                     "findings/F0001.html", "cycles/0001.html", "cycles/0001-transcript.html",
                     "data/cycles.json", "data/findings.json", ".nojekyll"):
            self.assertTrue((out / name).exists(), name)
        self.assertIn("Version: 3", (out / "rules.html").read_text(encoding="utf-8"))
        self.assertFalse((out / "proposals.html").exists())   # proposals are private

    def test_building_never_changes_the_data(self):
        data = temp_dir()
        runner = mock_runner(data)
        runner.run_cycle()
        before = hashlib.sha256((data / "knowledge.db").read_bytes()).hexdigest()
        build.build(data, temp_dir() / "docs", load_config())
        after = hashlib.sha256((data / "knowledge.db").read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_agent_text_is_escaped_and_only_web_links_are_clickable(self):
        evil = {"cycle": 1, "task_id": None, "statement": "<script>alert(1)</script>",
                "type": "verifiable", "confidence": 0.5, "refutation_condition": "<img src=x>",
                "evidence": "e", "status": "proposed",
                "sources": ["javascript:alert(1)", "https://example.org/paper"],
                "builds_on": [], "created_by": "a", "reviewed_by": None, "review_note": None}
        _, out = built_site(evil)
        fid = json.loads((out / "data" / "findings.json").read_text(encoding="utf-8"))[-1]["id"]
        page = (out / "findings" / f"{fid}.html").read_text(encoding="utf-8")
        self.assertNotIn("<script>alert", page)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", page)
        self.assertNotIn("<img src=x>", page)
        self.assertNotIn('href="javascript:', page)
        self.assertIn('href="https://example.org/paper"', page)
        self.assertNotIn("<script>alert", (out / "findings.html").read_text(encoding="utf-8"))

    def test_corrections_page_shows_the_recorded_reason_escaped(self):
        data = temp_dir()
        runner = mock_runner(data)
        runner.run_cycle()
        claim = {"cycle": 1, "task_id": None, "type": "verifiable", "confidence": 0.5,
                 "refutation_condition": "r", "evidence": "e", "status": "supported",
                 "sources": [], "builds_on": [], "created_by": "a", "reviewed_by": "b",
                 "review_note": None}
        old, new, wrong, kept = (runner.kb.add_finding(**claim, statement=text) for text in (
            "placeholder <b>old</b>", "placeholder new", "placeholder wrong", "placeholder kept"))
        runner.kb.set_status(old, "superseded", "reason <script>x</script>", 1, superseded_by=new)
        runner.kb.set_status(wrong, "refuted", "reason for refuting", 1)
        out = temp_dir() / "docs"
        build.build(data, out, load_config())
        page = (out / "corrections.html").read_text(encoding="utf-8")
        self.assertIn(f'id="{old}"', page)
        self.assertIn(f'id="{wrong}"', page)
        self.assertNotIn(f'id="{kept}"', page)
        self.assertIn(f'Replaced by <a href="findings/{new}.html">', page)
        self.assertIn("reason &lt;script&gt;x&lt;/script&gt;", page)
        self.assertIn("reason for refuting", page)
        self.assertNotIn("<script>x", page)
        self.assertNotIn("<b>old</b>", page)

    def test_cite_page_shows_the_licenses_and_is_linked_from_every_page(self):
        _, out = built_site()
        page = (out / "cite.html").read_text(encoding="utf-8")
        self.assertIn("https://creativecommons.org/licenses/by/4.0/", page)
        self.assertIn("MIT license", page)
        self.assertIn('href="cycles/0003.html"', page)          # the newest cycle is the example
        self.assertIn('href="cite.html"', (out / "index.html").read_text(encoding="utf-8"))
        self.assertIn('href="../cite.html"', (out / "cycles" / "0001.html").read_text(encoding="utf-8"))
        root = Path(build.ROOT)
        self.assertIn("MIT License", (root / "LICENSE").read_text(encoding="utf-8"))
        self.assertIn("Attribution 4.0", (root / "LICENSE-CC-BY-4.0.txt").read_text(encoding="utf-8"))

    def test_about_page_names_the_models_from_the_config(self):
        _, out = built_site()
        page = (out / "about.html").read_text(encoding="utf-8")
        config = load_config()
        for keys in config["teams"].values():
            for key in keys:
                self.assertIn(f'{config["models"][key]["label"]} ({config["models"][key]["lab"]})', page)
        self.assertIn('href="about.html"', (out / "index.html").read_text(encoding="utf-8"))
        self.assertNotIn("1%", page)        # donation details wait for phase 4

    def test_feed_lists_findings_and_cycles_and_escapes_agent_text(self):
        import xml.etree.ElementTree as ET
        evil = {"cycle": 1, "task_id": None, "statement": "<script>alert(1)</script> & more",
                "type": "verifiable", "confidence": 0.5, "refutation_condition": "r",
                "evidence": "e", "status": "proposed", "sources": [], "builds_on": [],
                "created_by": "a", "reviewed_by": None, "review_note": None}
        _, out = built_site(evil)
        text = (out / "feed.xml").read_text(encoding="utf-8")
        self.assertNotIn("<script>", text)
        root = ET.fromstring(text)                        # well-formed XML
        ns = {"a": "http://www.w3.org/2005/Atom"}
        links = [e.find("a:link", ns).get("href") for e in root.findall("a:entry", ns)]
        self.assertTrue(all(link.startswith("https://") for link in links))
        self.assertTrue(any("/findings/F0001.html" in link for link in links))
        self.assertTrue(any("/cycles/0001.html" in link for link in links))
        self.assertIn('href="feed.xml"', (out / "index.html").read_text(encoding="utf-8"))

    def test_published_chain_can_be_checked_by_anyone(self):
        _, out = built_site()
        cycles_file = out / "data" / "cycles.json"
        with mock.patch("builtins.print"):
            self.assertEqual(verify_chain.main(str(cycles_file)), 0)
        cycles = json.loads(cycles_file.read_text(encoding="utf-8"))
        self.assertEqual(verify_chain.chain_hash("x", cycles[0]["log"]),
                         integrity.chain_hash("x", cycles[0]["log"]))   # same rule as the core
        cycles[1]["log"]["outcome"] = "rewritten"
        cycles_file.write_text(json.dumps(cycles), encoding="utf-8")
        with mock.patch("builtins.print"):
            self.assertEqual(verify_chain.main(str(cycles_file)), 1)

    def test_builder_never_replaces_a_folder_it_did_not_make(self):
        out = temp_dir() / "docs"
        out.mkdir()
        (out / "important.txt").write_text("keep me", encoding="utf-8")
        with self.assertRaises(SystemExit):
            build.prepare_output(out)
        self.assertTrue((out / "important.txt").exists())

    def test_markdown_for_owner_documents_is_escaped(self):
        result = pages.markdown("# Title\n\n<b>raw</b> and **bold**\n- item")
        self.assertIn("&lt;b&gt;raw&lt;/b&gt;", result)
        self.assertIn("<strong>bold</strong>", result)
        self.assertIn("<li>item</li>", result)


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), dashboard.Handler)
        self.port = self.server.server_address[1]
        self.patch_port = mock.patch.object(dashboard, "PORT", self.port)
        self.patch_port.start()
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.stop_file = temp_dir() / "STOP"
        self.patch_stop = mock.patch.object(killswitch, "STOP_FILE", self.stop_file)
        self.patch_stop.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.patch_port.stop()
        self.patch_stop.stop()

    def post(self, data: dict, host: str | None = None):
        body = "&".join(f"{k}={v}" for k, v in data.items()).encode()
        request = urllib.request.Request(f"http://127.0.0.1:{self.port}/action", data=body,
                                         headers={"Host": host or f"127.0.0.1:{self.port}"})
        try:
            with urllib.request.urlopen(request) as response:
                return response.status, json.loads(response.read())
        except urllib.error.HTTPError as e:
            return e.code, None

    def test_actions_need_the_secret_token(self):
        self.assertEqual(self.post({"action": "stop"})[0], 403)
        self.assertEqual(self.post({"action": "stop", "token": "wrong"})[0], 403)
        self.assertFalse(self.stop_file.exists())

    def test_other_host_names_are_refused(self):
        status, _ = self.post({"action": "stop", "token": dashboard.TOKEN}, host="evil.example")
        self.assertEqual(status, 403)

    def test_stop_and_allow_buttons(self):
        status, reply = self.post({"action": "stop", "token": dashboard.TOKEN})
        self.assertEqual(status, 200)
        self.assertTrue(self.stop_file.exists())
        self.post({"action": "allow", "token": dashboard.TOKEN})
        self.assertFalse(self.stop_file.exists())

    # These tests must never touch the real core: approval is replaced by stand-ins.
    def test_approve_with_nothing_changed_does_nothing(self):
        with mock.patch.object(dashboard.integrity, "check_core", return_value=[]), \
                mock.patch.object(dashboard.integrity, "lock") as lock:
            _, reply = self.post({"action": "approve", "token": dashboard.TOKEN,
                                  "reason": "x", "confirm": "yes"})
        self.assertIn("Nothing to approve", reply["message"])
        lock.assert_not_called()

    def test_approve_needs_a_reason_and_yes(self):
        changed = ["changed without approval: core/limits.toml"]
        with mock.patch.object(dashboard.integrity, "check_core", return_value=changed), \
                mock.patch.object(dashboard.lock_core, "version_problem", return_value=None), \
                mock.patch.object(dashboard.integrity, "lock", return_value="abc") as lock:
            _, reply = self.post({"action": "approve", "token": dashboard.TOKEN,
                                  "reason": "raise a cap", "confirm": "no"})
            self.assertIn("Not approved", reply["message"])
            lock.assert_not_called()
            _, reply = self.post({"action": "approve", "token": dashboard.TOKEN,
                                  "reason": "raise a cap", "confirm": "yes"})
            lock.assert_called_once_with("raise a cap")
        self.assertIn("Approved", reply["message"])

    def test_site_files_only_from_the_site_folder(self):
        with mock.patch.object(dashboard, "site_dir", return_value=temp_dir()):
            request = urllib.request.Request(f"http://127.0.0.1:{self.port}/site/../.env",
                                             headers={"Host": f"127.0.0.1:{self.port}"})
            with self.assertRaises(urllib.error.HTTPError) as caught:
                urllib.request.urlopen(request)
            self.assertEqual(caught.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
