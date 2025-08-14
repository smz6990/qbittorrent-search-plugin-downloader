# qBittorrent Search Plugin Downloader

This project is a **qBittorrent search engine plugin fetcher** written in Python.  
It automatically downloads **all available search engine plugins** listed on the  
[qBittorrent Unofficial Search Plugins wiki](https://github.com/qbittorrent/search-plugins/wiki/Unofficial-search-plugins)  
and saves them in a local `engines` directory.

You can then install these plugins in qBittorrent using the  
[official installation steps](https://github.com/qbittorrent/search-plugins/wiki/Install-search-plugins#steps-to-install-search-plugins-qbittorrent-version-3110-or-more-recent).

---

## ✨ Features

- Asynchronous **HTTP fetching** with [`httpx`](https://www.python-httpx.org/)
- **Concurrency control** to avoid GitHub rate limits
- **HTML detection** (skips GitHub error pages instead of saving them as `.py`)
- Saves files with **UTF-8 encoding** and unique names if duplicates exist
- Displays a **progress bar** while downloading

---

## 📦 Requirements

- Python **3.12+**
- [`uv`](https://github.com/astral-sh/uv) for dependency management  
  (or use `pip` if you prefer)

---

## 🚀 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/qbittorrent-search-plugin-downloader.git
   cd qbittorrent-search-plugin-downloader
   ```

2. **Install dependencies** (using uv)

   ```bash
   uv pip install -r requirements.txt
   ```

   or with pip:

   ```bash
   pip install -r requirements.txt
   ```

---

## 🛠 Usage

Run the script:

```bash
uv run main.py
```

or


```bash
python main.py
```

The script will:

1. Scrape the list of `.py` plugin files from the wiki.
2. Download them asynchronously into the `engines/` folder.
3. Skip any files that are not valid Python plugins.

---

## 📥 Installing the Plugins in qBittorrent

Once the `engines` folder is populated:

1. Open qBittorrent.
2. Go to **View → Search Engine** (enable it if not visible).
3. Click on **Search plugins...** in the search tab.
4. Select **Install a new one → Local file**.
5. Choose each `.py` plugin from the `engines` folder.

Full instructions here:  
🔗 [qBittorrent plugin installation guide](https://github.com/qbittorrent/search-plugins/wiki/Install-search-plugins#steps-to-install-search-plugins-qbittorrent-version-3110-or-more-recent)

---

## 📄 License

MIT License — feel free to use, modify, and share.

---

## 💡 Notes

- The script limits concurrent downloads to **10** at a time to avoid GitHub rate limits.
- If a plugin already exists, it will be saved with a **random prefix** to avoid overwriting.
- Make sure your internet connection is stable when running the script.
