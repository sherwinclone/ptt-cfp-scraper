import re

from bs4 import BeautifulSoup

from ptt_cfp_scraper.models import Article, Comment


def parse_index_page(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    entries = []
    for ent in soup.select("div.r-ent"):
        title_div = ent.select_one("div.title")
        if not title_div:
            continue
        link = title_div.find("a")
        if not link:
            continue
        entries.append({"href": link["href"]})
    return entries


def parse_prev_page_url(html: str) -> str | None:
    soup = BeautifulSoup(html, "html.parser")
    paging = soup.select("div.btn-group-paging a.btn.wide")
    for btn in paging:
        if "上頁" in btn.text:
            if "disabled" in btn.get("class", []):
                return None
            return btn["href"]
    return None


def _extract_category(title: str) -> str | None:
    m = re.match(r"\[(.+?)\]", title)
    return m.group(1) if m else None


def _extract_meta(soup: BeautifulSoup, tag_text: str) -> str:
    for metaline in soup.select("div.article-metaline, div.article-metaline-right"):
        tag = metaline.select_one("span.article-meta-tag")
        if tag and tag.text.strip() == tag_text:
            val = metaline.select_one("span.article-meta-value")
            return val.text.strip() if val else ""
    return ""


def _extract_content(soup: BeautifulSoup) -> str:
    main = soup.select_one("div#main-content")
    if not main:
        return ""
    for el in main.select("div.article-metaline, div.article-metaline-right, div.push, span.f2"):
        el.decompose()
    text = main.get_text()
    lines = [line.rstrip() for line in text.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def _extract_comments(soup: BeautifulSoup) -> list[Comment]:
    comments = []
    for push in soup.select("div.push"):
        tag_el = push.select_one("span.push-tag")
        user_el = push.select_one("span.push-userid")
        content_el = push.select_one("span.push-content")
        date_el = push.select_one("span.push-ipdatetime")
        if not (tag_el and user_el and content_el):
            continue
        tag = tag_el.text.strip()
        content = content_el.text.strip()
        if content.startswith(":"):
            content = content[1:].strip()
        comments.append(Comment(
            tag=tag,
            author=user_el.text.strip(),
            content=content,
            date_str=date_el.text.strip() if date_el else None,
        ))
    return comments


def parse_article_page(html: str, article_id: str) -> Article:
    soup = BeautifulSoup(html, "html.parser")
    comments = _extract_comments(soup)
    soup_content = BeautifulSoup(html, "html.parser")
    author_raw = _extract_meta(soup, "作者")
    author = author_raw.split(" ")[0] if author_raw else ""
    title = _extract_meta(soup, "標題")
    date = _extract_meta(soup, "時間")
    board = _extract_meta(soup, "看板")
    content = _extract_content(soup_content)
    return Article(
        id=article_id,
        board=board or "CFP",
        title=title,
        category=_extract_category(title),
        author=author,
        date=date,
        content=content,
        url=f"https://www.ptt.cc/bbs/CFP/{article_id}.html",
        comments=comments,
    )
