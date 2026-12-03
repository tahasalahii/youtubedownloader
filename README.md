<div align="center">

# 🎬 YOUTUBE DOWNLOADER BOT

**A fast, asynchronous, and Docker-ready Telegram bot to download high-quality YouTube videos & audio effortlessly.**

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Telegram Bot API](https://img.shields.io/badge/Telegram_Bot_API-Async-26A5E4?style=flat&logo=telegram&logoColor=white)](https://core.telegram.org/bots/api)
[![yt-dlp](https://img.shields.io/badge/Powered_by-yt--dlp-FF0000?style=flat&logo=youtube&logoColor=white)](https://github.com/yt-dlp/yt-dlp)
[![FFmpeg](https://img.shields.io/badge/Media-FFmpeg-007808?style=flat&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![Docker](https://img.shields.io/badge/Docker-Multi--Stage-2496ED?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)

[🚀 Live Bot](https://t.me/Youtubedldr_Bot) • [✨ Features](#-features) • [🏗️ Architecture](#%EF%B8%8F-how-it-works)

</div>

---

## 📖 Overview

**YOUTUBE DOWNLOADER BOT** is a lightweight, resilient YouTube media downloader built with Python and `python-telegram-bot`. Designed for speed and reliability, it lets users grab **1080p MP4 videos** or **320kbps MP3 audio** with embedded thumbnails and metadata—simply by pasting a link into the chat.

Unlike basic downloaders, YOUTUBE DOWNLOADER handles large files gracefully with automatic retry mechanisms, smart document fallback for heavy media, proxy & cookie support for restricted videos, and zero-friction link switching.

---

## ✨ Features

- 🔗 **Zero-Friction Link Handling:** Paste a new YouTube link at any time—no need to reset with `/start` between downloads.
- 🎞️ **Multi-Quality Video & Audio:**
  - **Video:** `1080p`, `720p`, `480p`, `360p`, and `Best` (merged with `FFmpeg` + `+faststart` for instant streaming).
  - **Audio:** High-bitrate `MP3` extraction (`320kbps`, `192kbps`, `128kbps`) with cover art thumbnail.
- 🧠 **Smart Large-File Delivery:** Automatically retries failed uploads and seamlessly switches to `Document` mode for heavy 1080p files to prevent upload timeouts.
- 🛡️ **Resilient Network Layer:** Built-in HTTP/SOCKS proxy support, `cookies.txt` integration for age/region-restricted content, and clean localized error handling.
- 🧹 **Auto-Cleanup Storage:** Automatically purges downloaded media and thumbnails from disk right after delivery to keep container storage clean.
- 🐳 **Production-Ready Docker Setup:** Multi-stage `Dockerfile` bundled with Python 3.13, `FFmpeg`, and `yt-dlp`.

---

## 🏗️ How It Works

```text
User Sends Link ──▶ URL Validation & Metadata Fetch (yt-dlp)
                         │
                         ▼
               Select Format (Video / Audio)
                         │
                         ▼
               Select Quality (1080p .. 320kbps)
                         │
                         ▼
         Download & Merge Streams (yt-dlp + FFmpeg)
                         │
                         ▼
   Smart Upload (Streaming Video / Auto-Document Fallback) ──▶ Auto Disk Cleanup
