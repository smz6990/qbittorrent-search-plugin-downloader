import asyncio
import os
import random
import string
from pathlib import Path

import httpx
from bs4 import BeautifulSoup
from tqdm.asyncio import tqdm_asyncio


GITHUB_WIKI_URL = "https://github.com/qbittorrent/search-plugins/wiki/Unofficial-search-plugins"
CONCURRENCY_LIMIT = 10


def getting_endpoints() -> list[str]:
    """Scrape the wiki page for .py file links."""
    print("Getting endpoints...")
    response = httpx.get(GITHUB_WIKI_URL, timeout=30)
    soup = BeautifulSoup(response.text, "html.parser")
    results = []
    for td in soup.find_all("td"):
        a_tag = td.find("a", href=True)
        if a_tag and a_tag.get("href") and a_tag.get("href").endswith(".py"):
            results.append(a_tag.get("href"))
    print(f"Found {len(results)} endpoints.")
    return results


def save_search_engine_file(name: str, content: str, dir_path: Path):
    """Save file to disk with UTF-8 encoding and unique name if exists."""
    file_path = dir_path / name
    if file_path.exists():
        file_path = dir_path / f"{''.join(random.choices(string.ascii_letters, k=10))}_{name}"
    print(f"Saving {name} to {file_path}")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)


async def fetch_search_engine(url: str, path: Path, client: httpx.AsyncClient, sem: asyncio.Semaphore):
    """Fetch and save a Python file if valid."""
    async with sem:
        try:
            resp = await client.get(url, timeout=30)
            if resp.status_code == 200:
                text = resp.text

                # Detect HTML instead of Python
                if text.strip().startswith("<!DOCTYPE html>") or "<html" in text.lower():
                    print(f"⚠ Skipped {url} (HTML, not Python)")
                    return

                save_search_engine_file(url.rsplit("/", 1)[-1], text, path)
            else:
                print(f"❌ Failed {url} - Status {resp.status_code}")
        except Exception as e:
            print(f"❌ Error fetching {url}: {e}")


async def main():
    print("Starting...")
    path = Path(os.getcwd())
    engine_path = path / "engines"
    engine_path.mkdir(exist_ok=True)

    urls = getting_endpoints()

    sem = asyncio.Semaphore(CONCURRENCY_LIMIT)
    async with httpx.AsyncClient(follow_redirects=True) as client:
        await tqdm_asyncio.gather(
            *[fetch_search_engine(url, engine_path, client, sem) for url in urls],
            desc="Fetching search engines",
        )

    print("✅ Done!")


if __name__ == "__main__":
    asyncio.run(main())
