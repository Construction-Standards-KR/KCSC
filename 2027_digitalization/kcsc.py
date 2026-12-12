"""KCSC revision metadata and date-checked viewer capture."""

from dataclasses import dataclass
from datetime import date
import re
from urllib.parse import quote, unquote, urlsplit

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


ORIGIN = "https://www.kcsc.re.kr"
API = ORIGIN + "/api/standardCode/code-info"
VIEWER = "/standardCode/viewer/"
CODE = re.compile(r"(KCS|KDS)\s*(\d{2})\s*(\d{2})\s*(\d{2})", re.ASCII)


def standard_code(value):
    match = CODE.fullmatch(str(value).strip().upper())
    if not match:
        raise ValueError(f"Invalid standard code: {value!r}")
    return " ".join(match.groups())


@dataclass(frozen=True)
class Revision:
    code: str
    source_id: int
    revision_date: date
    name: str
    effective_date: date | None = None

    @property
    def key(self):
        return f"{self.revision_date}-{self.source_id}"

    @property
    def url(self):
        return ORIGIN + VIEWER + quote(self.code) + ":" + self.revision_date.isoformat()

    def metadata(self):
        return {
            "code": self.code,
            "source_id": self.source_id,
            "revision_date": self.revision_date.isoformat(),
            "effective_date": self.effective_date.isoformat() if self.effective_date else None,
            "source_url": self.url,
            "name": self.name,
        }


def parse_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError(f"Expected an ISO date, got {value!r}")
    return date.fromisoformat(value)


def parse_revisions(code, payload, from_date):
    code = standard_code(code)
    try:
        entries = payload["result"]["docInfo"]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"{code}: unexpected KCSC metadata response") from exc
    if not isinstance(entries, list) or not entries:
        raise ValueError(f"{code}: KCSC metadata has no revisions")

    revisions = {}
    dates = {}
    for entry in entries:
        if standard_code(entry["kcsc_cd"]) != code:
            raise ValueError(f"{code}: metadata returned a different standard")
        revision_date = parse_date(entry["rvsn_ymd"])
        if revision_date < from_date:
            continue
        source_id = int(entry["doc_info_seq"])
        if source_id <= 0:
            raise ValueError(f"{code}: invalid source ID")
        effective = entry.get("aplcn_bgng_ymd")
        revision = Revision(
            code, source_id, revision_date, entry.get("doc_nm") or code,
            parse_date(effective) if effective else None,
        )
        if source_id in revisions and revisions[source_id] != revision:
            raise ValueError(f"{code}: conflicting metadata for source ID {source_id}")
        old_id = dates.setdefault(revision_date, source_id)
        if old_id != source_id:
            raise ValueError(f"{code}: more than one revision on {revision_date}; date-only viewer is ambiguous")
        revisions[source_id] = revision
    return sorted(revisions.values(), key=lambda item: (item.revision_date, item.source_id))


def get_revisions(session, code, from_date):
    response = session.get(API, params={"docCode": code}, timeout=(8, 30))
    response.raise_for_status()
    return parse_revisions(code, response.json(), from_date)


def http_session():
    from requests import Session

    session = Session()
    retry = Retry(total=2, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504))
    session.mount(ORIGIN + "/", HTTPAdapter(max_retries=retry))
    session.headers["User-Agent"] = "Ruleunit KCSC revision archive/0.1"
    return session


CAPTURE = r"""
const selector = "div[depth][istitle]";
const revision = Array.from(document.querySelectorAll(".docInfoActive[data-ymd]"),
    n => [n.getAttribute("data-ymd"), n.getAttribute("data-doc-info-seq")]);
const roots = Array.from(document.querySelectorAll(selector));
const nodes = new Set();
const blocks = [];
for (const root of roots) {
    let part = 0;
    for (const node of root.querySelectorAll("p, table, img")) {
        if (node.closest(selector) !== root || nodes.has(node)) continue;
        const parent = node.parentElement.closest("p, table");
        if (parent && parent.closest(selector) === root) continue;
        nodes.add(node);
        const pseudo = [node, root].flatMap(el => ["::before", "::marker"]
            .map(p => getComputedStyle(el, p).getPropertyValue("content")));
        blocks.push([node, {
            id: root.id || null, part: ++part,
            depth: root.getAttribute("depth"), title: root.getAttribute("istitle"),
            tag: node.tagName.toLowerCase(), html: node.outerHTML, markers: pseudo
        }]);
    }
    if (!part && (root.innerText.trim() || root.querySelector("canvas, svg"))) {
        const own = root.cloneNode(true);
        own.querySelectorAll(selector).forEach(node => node.remove());
        if (own.textContent.trim() || own.querySelector("canvas, svg")) {
            blocks.push([root, {
                id: root.id || null, part: 1,
                depth: root.getAttribute("depth"), title: root.getAttribute("istitle"),
                tag: "unsupported", html: own.outerHTML, markers: []
            }]);
        }
    }
}
blocks.sort(([a], [b]) => (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING) ? -1 : 1);
return {revision, blocks: blocks.map(([, block]) => block)};
"""


def verify_viewer(revision, current_url, active):
    parsed = urlsplit(current_url)
    expected_path = VIEWER + revision.code + ":" + revision.revision_date.isoformat()
    if (parsed.scheme, parsed.netloc) != ("https", "www.kcsc.re.kr") or unquote(parsed.path) != expected_path:
        raise ValueError(f"{revision.code}: viewer did not stay on the requested revision")
    active_dates = {value for value, _ in active}
    if active_dates != {revision.revision_date.isoformat()}:
        raise ValueError(f"{revision.code}: wrong or missing active revision: {active_dates!r}")
    active_ids = {str(value) for _, value in active if value}
    if active_ids and active_ids != {str(revision.source_id)}:
        raise ValueError(f"{revision.code}: active viewer source ID mismatch")


def capture(driver, revision):
    from selenium.webdriver.support.ui import WebDriverWait

    driver.get(revision.url)
    date_str = revision.revision_date.isoformat()
    WebDriverWait(driver, 35).until(
        lambda d: d.find_elements("css selector", f".docInfoActive[data-ymd='{date_str}']")
        and d.find_elements("css selector", "div[depth][istitle] p, div[depth][istitle] table")
    )
    payload = driver.execute_script(CAPTURE)
    verify_viewer(revision, driver.current_url, payload["revision"])
    if not payload["blocks"]:
        raise ValueError(f"{revision.code}: viewer returned no content blocks")
    return payload["blocks"]


def chrome():
    from selenium import webdriver

    options = webdriver.ChromeOptions()
    for flag in ("--headless", "--no-sandbox", "--disable-dev-shm-usage"):
        options.add_argument(flag)
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(60)
    return driver
