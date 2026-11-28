import json
import os
import re
import socket
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Optional

DEFAULT_SCHOLAR_ID = "ZdgtY0EAAAAJ"
SCHOLAR_DOMAINS = [
    "scholar.google.com",
    "scholar.google.cz",
    "scholar.google.com.hk",
    "scholar.google.co.uk",
]
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def _http_get(url: str, proxy: Optional[str] = None, timeout: int = 20) -> str:
    """Fetch HTML using curl_cffi browser impersonation if available, else urllib."""
    try:
        from curl_cffi import requests as cffi_requests

        proxies = {"http": proxy, "https": proxy} if proxy else None
        resp = cffi_requests.get(
            url,
            impersonate="chrome",
            headers={"Accept-Language": "en-US,en;q=0.9"},
            proxies=proxies,
            timeout=timeout,
        )
        if resp.status_code == 200 and resp.text:
            return resp.text
        raise RuntimeError(f"HTTP {resp.status_code}")
    except ImportError:
        handlers = [urllib.request.ProxyHandler({"http": proxy, "https": proxy})] if proxy else []
        opener = urllib.request.build_opener(*handlers)
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept-Language": "en-US,en;q=0.9",
            },
        )
        with opener.open(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="ignore")


def _parse_scholar_html(scholar_id: str, domain: str, proxy: Optional[str] = None) -> dict:
    """Scrape author profile and paginated publications directly from Google Scholar HTML."""
    from bs4 import BeautifulSoup

    publications = {}
    name = "Qihui Zhang"
    affiliation = ""
    citedby = 0
    citedby5y = 0
    hindex = 0
    hindex5y = 0
    i10index = 0
    i10index5y = 0
    interests = []

    for cstart in range(0, 500, 100):
        url = (
            f"https://{domain}/citations?user={urllib.parse.quote(scholar_id)}"
            f"&hl=en&cstart={cstart}&pagesize=100"
        )
        html = _http_get(url, proxy=proxy)
        if "gsc_rsb_std" not in html and cstart == 0:
            raise RuntimeError(f"Blocked or invalid profile HTML from {domain}")

        soup = BeautifulSoup(html, "html.parser")
        if cstart == 0:
            name_el = soup.select_one("#gsc_prf_in")
            if name_el:
                name = name_el.get_text(strip=True)
            aff_el = soup.select_one(".gsc_prf_il")
            if aff_el:
                affiliation = aff_el.get_text(strip=True)
            interests = [a.get_text(strip=True) for a in soup.select("#gsc_prf_int a")]
            stats = [
                int(td.get_text(strip=True))
                for td in soup.select("td.gsc_rsb_std")
                if td.get_text(strip=True).isdigit()
            ]
            if len(stats) >= 1:
                citedby = stats[0]
            if len(stats) >= 2:
                citedby5y = stats[1]
            if len(stats) >= 3:
                hindex = stats[2]
            if len(stats) >= 4:
                hindex5y = stats[3]
            if len(stats) >= 5:
                i10index = stats[4]
            if len(stats) >= 6:
                i10index5y = stats[5]

        rows = soup.select("tr.gsc_a_tr")
        page_added = 0
        for row in rows:
            title_el = row.select_one("a.gsc_a_at")
            if not title_el:
                continue
            title = title_el.get_text(strip=True)
            href = title_el.get("href", "")
            m = re.search(r"citation_for_view=([^&]+)", href)
            pub_id = urllib.parse.unquote(m.group(1)) if m else f"{scholar_id}:{title[:24]}"

            cit_el = row.select_one("a.gsc_a_ac")
            cit_str = cit_el.get_text(strip=True) if cit_el else ""
            num_cit = int(re.sub(r"\D", "", cit_str)) if re.sub(r"\D", "", cit_str) else 0

            year_el = row.select_one("span.gsc_a_h.gsc_a_hc") or row.select_one("td.gsc_a_y span")
            pub_year = year_el.get_text(strip=True) if year_el else ""

            gray_els = row.select("div.gs_gray")
            venue = gray_els[1].get_text(strip=True) if len(gray_els) > 1 else ""

            publications[pub_id] = {
                "container_type": "Publication",
                "source": "AUTHOR_PUBLICATION_ENTRY",
                "bib": {
                    "title": title,
                    "pub_year": pub_year,
                    "citation": venue,
                },
                "filled": False,
                "author_pub_id": pub_id,
                "num_citations": num_cit,
            }
            page_added += 1

        if page_added < 100:
            break
        time.sleep(1)

    if citedby <= 0:
        raise RuntimeError(f"Parsed zero citations from {domain}")

    return {
        "container_type": "Author",
        "filled": ["basics", "publications", "indices", "counts"],
        "scholar_id": scholar_id,
        "source": "AUTHOR_PROFILE_PAGE",
        "name": name,
        "affiliation": affiliation,
        "interests": interests,
        "citedby": citedby,
        "citedby5y": citedby5y,
        "hindex": hindex,
        "hindex5y": hindex5y,
        "i10index": i10index,
        "i10index5y": i10index5y,
        "publications": publications,
        "updated": datetime.now(timezone.utc).isoformat(),
    }


def fetch_via_direct_html(scholar_id: str) -> dict:
    last_err = None
    for domain in SCHOLAR_DOMAINS[:2]:
        try:
            print(f"[Tier 1] Trying direct HTML fetch from {domain}...", flush=True)
            data = _parse_scholar_html(scholar_id, domain)
            print(f"[Tier 1] Success via {domain}: citedby={data['citedby']}", flush=True)
            return data
        except Exception as e:
            print(f"[Tier 1] {domain} failed: {e}", flush=True)
            last_err = e
    raise RuntimeError(f"Direct HTML failed: {last_err}")


def _is_port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        return s.connect_ex((host, port)) == 0


def fetch_via_tor_socks(scholar_id: str) -> dict:
    if not _is_port_open("127.0.0.1", 9050):
        raise RuntimeError("Local Tor SOCKS5 proxy (127.0.0.1:9050) is not running")

    proxy = "socks5h://127.0.0.1:9050"
    last_err = None
    for attempt in range(1, 6):
        domain = SCHOLAR_DOMAINS[(attempt - 1) % len(SCHOLAR_DOMAINS)]
        try:
            print(f"[Tier 2: Tor #{attempt}] Trying {domain} via {proxy}...", flush=True)
            data = _parse_scholar_html(scholar_id, domain, proxy=proxy)
            print(f"[Tier 2: Tor #{attempt}] Success: citedby={data['citedby']}", flush=True)
            return data
        except Exception as e:
            print(f"[Tier 2: Tor #{attempt}] Failed: {e}", flush=True)
            last_err = e
            subprocess.run(["sudo", "-n", "service", "tor", "reload"], capture_output=True)
            time.sleep(2)
    raise RuntimeError(f"Tor attempts exhausted: {last_err}")


def fetch_via_free_proxy_html(scholar_id: str) -> dict:
    from fp.fp import FreeProxy

    last_err = None
    for attempt in range(1, 6):
        try:
            proxy = FreeProxy(https=True, timeout=1.5, rand=True).get()
            print(f"[Tier 3: FreeProxy #{attempt}] Trying via {proxy}...", flush=True)
            data = _parse_scholar_html(scholar_id, "scholar.google.com", proxy=proxy)
            print(f"[Tier 3: FreeProxy #{attempt}] Success: citedby={data['citedby']}", flush=True)
            return data
        except Exception as e:
            print(f"[Tier 3: FreeProxy #{attempt}] Failed: {e}", flush=True)
            last_err = e
    raise RuntimeError(f"FreeProxy HTML attempts exhausted: {last_err}")


def fetch_via_scholarly(scholar_id: str) -> dict:
    from scholarly import ProxyGenerator, scholarly

    print(f"[Tier 4: scholarly+FreeProxies] Fetching author {scholar_id}...", flush=True)
    pg = ProxyGenerator()
    pg.FreeProxies()
    scholarly.use_proxy(pg)

    author = scholarly.search_author_id(scholar_id)
    scholarly.fill(author, sections=["basics", "indices", "counts", "publications"])
    author["updated"] = datetime.now(timezone.utc).isoformat()
    author["publications"] = {v["author_pub_id"]: v for v in author["publications"]}
    if int(author.get("citedby", 0)) <= 0:
        raise RuntimeError("scholarly returned zero citations")
    print(f"[Tier 4] Success: citedby={author['citedby']}", flush=True)
    return author


def main() -> int:
    scholar_id = (os.environ.get("GOOGLE_SCHOLAR_ID") or "").strip() or DEFAULT_SCHOLAR_ID
    author = None

    strategies = [
        lambda: fetch_via_direct_html(scholar_id),
        lambda: fetch_via_tor_socks(scholar_id),
        lambda: fetch_via_free_proxy_html(scholar_id),
        lambda: fetch_via_scholarly(scholar_id),
    ]
    for fn in strategies:
        try:
            author = fn()
            if author and int(author.get("citedby", 0)) > 0:
                break
        except Exception as e:
            print(f"Strategy skipped/failed: {e}", flush=True)

    if not author or int(author.get("citedby", 0)) <= 0:
        print("ERROR: All Google Scholar strategies failed to retrieve valid citation data.", file=sys.stderr)
        return 1

    os.makedirs("results", exist_ok=True)
    with open("results/gs_data.json", "w", encoding="utf-8") as outfile:
        json.dump(author, outfile, ensure_ascii=False, indent=2)

    shieldio_data = {
        "schemaVersion": 1,
        "label": "citations",
        "message": f"{author['citedby']}",
    }
    with open("results/gs_data_shieldsio.json", "w", encoding="utf-8") as outfile:
        json.dump(shieldio_data, outfile, ensure_ascii=False)

    print(f"Wrote results/gs_data.json and results/gs_data_shieldsio.json (citations={author['citedby']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
