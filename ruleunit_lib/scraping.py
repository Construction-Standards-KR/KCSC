from selenium import webdriver
from bs4 import BeautifulSoup, NavigableString
import time
import pandas as pd
import re
from .constants import PARENTHESIZED_NUMERIC_SYMBOLS, CIRCLED_NUMERIC_SYMBOLS, LIST_ITEM_MARKER_PATTERN

NUMERIC_ITEM_MARKERS = CIRCLED_NUMERIC_SYMBOLS
KOREAN_ITEM_MARKERS = "㉠㉡㉢㉣㉤㉥㉦㉧㉨㉩㉪㉫㉬㉭㉮㉯㉰㉱㉲㉳㉴㉵㉶㉷㉸㉹㉺㉻㈎㈏㈐㈑㈒㈓㈔㈕㈖㈗㈘㈙㈚㈛"
ITEM_MARKER_PATTERN = f"({LIST_ITEM_MARKER_PATTERN})"
LEADING_ITEM_MARKER_PATTERN = rf"^\s*{ITEM_MARKER_PATTERN}"
INVISIBLE_CHARS_PATTERN = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060\ufeff]")


def normalize_extracted_text(value):
    if not isinstance(value, str):
        return ""

    return INVISIBLE_CHARS_PATTERN.sub("", value.replace("\xa0", " ")).strip()


def decode_css_escapes(value):
    def replace_match(match):
        return chr(int(match.group(1), 16))

    return re.sub(r"\\([0-9a-fA-F]{1,6})\s?", replace_match, value)


def normalize_sentence(value):
    if not isinstance(value, str):
        return ""

    return normalize_extracted_text(decode_css_escapes(value))


def clean_css_content(value):
    if not value:
        return ""

    value = normalize_extracted_text(str(value))
    if value in {"none", "normal", "initial", "inherit"}:
        return ""

    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        value = value[1:-1]

    return normalize_extracted_text(decode_css_escapes(value).replace("\\a", "\n"))


def extract_item_marker(value):
    if not isinstance(value, str):
        return ""

    value = clean_css_content(value)
    match = re.match(LEADING_ITEM_MARKER_PATTERN, value)
    return match.group(1) if match else ""


def starts_with_item_marker(value):
    return bool(extract_item_marker(value))


def prefix_item_marker(sentence, marker):
    marker = extract_item_marker(marker)
    if not marker:
        return normalize_extracted_text(sentence)

    sentence = normalize_extracted_text(sentence)
    if starts_with_item_marker(sentence):
        return sentence
    return f"{marker} {sentence}".strip()


def parse_paragraph(p_tag, marker=""):
    sentence_part = []
    for unit in p_tag.descendants:
        content = p_parse(unit)
        if content:
            sentence_part.append(content)

    sentence = normalize_extracted_text(" ".join(sentence_part))
    if starts_with_item_marker(sentence):
        return sentence

    direct_text_marker = extract_item_marker(p_tag.get_text(" ", strip=True))
    marker = direct_text_marker or extract_item_marker(marker)
    return prefix_item_marker(sentence, marker)


def p_parse(unit):
    if isinstance(unit, NavigableString):
        if unit.parent.name == 'a':
            return None
        return normalize_extracted_text(unit)

    if unit.name == 'span':
        return None

    elif unit.name == 'a':
        doccode = unit.get('data-doccode', '').strip()
        return f'<{doccode}>'

    elif unit.name == 'img':
        content = unit.get("data-script")
        if content:
            return f'<{content}>'
        else:
            src = unit.get("src", "")
            return f'<img src="{src}">'

    elif unit.name == 'key':
        content_code = unit.get("data-doccode")
        content_part = unit.get("data-docpart")
        if content_code:
            if content_part:
                return f'<key {content_code} {content_part}>'
            else:
                return f'<key {content_code}>'

    elif unit.name in ['svg']:
        return None

    else:
        return unit.get_text(strip=True)

def table_parse(table_tag):
    if table_tag.name != "table":
        return None

    table_clone = BeautifulSoup(str(table_tag), "html.parser").table
    attributes_to_remove = ['valign', 'align', 'width', 'height', 'style', 'border', 'cellpadding', 'cellspacing']

    for tag in table_clone.find_all(['td', 'th', 'tr', 'table']):
        for attr in attributes_to_remove:
            if attr in tag.attrs:
                del tag.attrs[attr]

    return str(table_clone)

def web_crawling(code, url):
    df = pd.DataFrame()
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    desktop_ua = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    options.add_argument(f"user-agent={desktop_ua}")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(url)
        time.sleep(5)

        data = []
        elements = driver.find_elements("css selector", "div.sc-cazNlz[depth]")
        for element in elements:
            depth = element.get_attribute("depth")
            child_payloads = driver.execute_script(
                """
                const root = arguments[0];
                const payloads = [];

                function cleanContent(value) {
                    if (!value || value === "none" || value === "normal") return "";
                    value = String(value).trim();
                    if ((value.startsWith('"') && value.endsWith('"')) || (value.startsWith("'") && value.endsWith("'"))) {
                        value = value.slice(1, -1);
                    }
                    return value.replace(/\\\\a/g, "\\n").trim();
                }

                function markerContent(node) {
                    const pseudos = ["::before", "::marker"];
                    for (const pseudo of pseudos) {
                        const value = cleanContent(window.getComputedStyle(node, pseudo).getPropertyValue("content"));
                        if (value) return value;
                    }
                    return "";
                }

                function parseInlineNode(node) {
                    if (node.nodeType === Node.TEXT_NODE) {
                        return node.textContent.trim();
                    }
                    if (node.nodeType !== Node.ELEMENT_NODE) {
                        return "";
                    }

                    const tagName = node.tagName.toLowerCase();
                    if (tagName === "a") {
                        const doccode = (node.getAttribute("data-doccode") || "").trim();
                        return doccode ? `<${doccode}>` : "";
                    }
                    if (tagName === "img") {
                        const script = node.getAttribute("data-script");
                        if (script) return `<${script}>`;
                        const src = node.getAttribute("src") || "";
                        return `<img src="${src}">`;
                    }
                    if (tagName === "key") {
                        const contentCode = node.getAttribute("data-doccode");
                        const contentPart = node.getAttribute("data-docpart");
                        if (contentCode && contentPart) return `<key ${contentCode} ${contentPart}>`;
                        if (contentCode) return `<key ${contentCode}>`;
                        return "";
                    }
                    if (tagName === "svg") {
                        return "";
                    }

                    const marker = markerContent(node);
                    const body = Array.from(node.childNodes)
                        .map(parseInlineNode)
                        .filter(Boolean)
                        .join(" ");
                    return [marker, body].filter(Boolean).join(" ");
                }

                for (const child of root.children) {
                    const tagName = child.tagName.toLowerCase();
                    if (tagName === "p") {
                        payloads.push({
                            tagName,
                            marker: markerContent(child) || markerContent(root),
                            content: Array.from(child.childNodes)
                                .map(parseInlineNode)
                                .filter(Boolean)
                                .join(" ")
                                .trim(),
                            html: child.outerHTML,
                        });
                    } else if (tagName === "table") {
                        payloads.push({ tagName, html: child.outerHTML, marker: "" });
                    } else if (tagName === "div") {
                        const table = child.querySelector("table");
                        if (table) {
                            payloads.push({ tagName: "table", html: table.outerHTML, marker: "" });
                        }
                    }
                }
                return payloads;
                """,
                element,
            )

            for payload in child_payloads:
                child = BeautifulSoup(payload.get("html", ""), "html.parser").find()
                if child is None:
                    continue

                if payload.get("tagName") == "p":
                    sentence = normalize_sentence(str(payload.get("content") or ""))
                    fallback_sentence = parse_paragraph(child, payload.get("marker", ""))
                    if (
                        fallback_sentence
                        and not starts_with_item_marker(sentence)
                        and starts_with_item_marker(fallback_sentence)
                    ):
                        sentence = fallback_sentence
                    if not starts_with_item_marker(sentence):
                        sentence = prefix_item_marker(sentence, payload.get("marker", ""))
                    if not sentence:
                        sentence = fallback_sentence
                    data.append({"depth": int(depth), "content": sentence})

                if payload.get("tagName") == "table":
                    sentence = table_parse(child)
                    data.append({"depth": int(depth), "content": sentence})

        if data:
            max_depth = max(item["depth"] for item in data)
            structured_data = []
            for item in data:
                row = ["" for _ in range(max_depth)]
                row[item["depth"] - 1] = item["content"]
                structured_data.append(row)

            columns = [f"Depth {i}" for i in range(1, max_depth + 1)]
            df = pd.DataFrame(structured_data, columns=columns)

    finally:
        driver.quit()

    return df
