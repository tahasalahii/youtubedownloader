# import yt_dlp
# from yt_dlp.utils import DownloadError

# PROXY_URL = "http://127.0.0.1:10808"
# COOKIE_PATH = r"C:\Users\Taha\Downloads\cookies.txt"
# FFMPEG_BIN_DIR = r"C:\Users\Taha\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"


# def procces_youtube(url, download_type):
#     print("URL: ", url)
#     print("TYPE: ", download_type)

#     ydl_opts = {
#         "noplaylist": True,
#         "proxy": PROXY_URL,
#         "cookiefile": COOKIE_PATH,
#         "ffmpeg_location": FFMPEG_BIN_DIR,
#         "remote_components": ["ejs:github"],
#         "js_runtimes": {"deno": {}},
#         "retries": 5,
#         "fragment_retries": 5,
#         "socket_timeout": 20,
#     }

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             info = ydl.extract_info(url, download=False)

#             thumbnail = info.get("thumbnail")
#             if not thumbnail and info.get("thumbnails"):
#                 thumbnail = info["thumbnails"][-1].get("url")

#         return {
#             "success": True,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "thumbnail": thumbnail,
#             "download_type": download_type,
#         }

#     except DownloadError as error:
#         return {"success": False, "error": str(error)}
#     except Exception as error:
#         return {"success": False, "error": f"Unexpected error: {error}"}


# from pathlib import Path
# import yt_dlp
# from yt_dlp.utils import DownloadError

# PROXY_URL = "http://127.0.0.1:10808"
# COOKIE_PATH = r"C:\Users\Taha\Downloads\cookies.txt"
# FFMPEG_BIN_DIR = r"C:\Users\Taha\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
# DOWNLOAD_DIR = Path("downloads")


# def _base_ydl_opts() -> dict:
#     return {
#         "noplaylist": True,
#         "proxy": PROXY_URL,
#         "cookiefile": COOKIE_PATH,
#         "ffmpeg_location": FFMPEG_BIN_DIR,
#         "remote_components": ["ejs:github"],
#         "js_runtimes": {"deno": {}},
#         "retries": 5,
#         "fragment_retries": 5,
#         "socket_timeout": 50,
#     }


# def _video_format_selector(quality: str) -> str:
#     mapping = {
#         "1080p": "bv*[height<=1080]+ba/b[height<=1080]/bv*+ba/b",
#         "720p": "bv*[height<=720]+ba/b[height<=720]/bv*+ba/b",
#         "480p": "bv*[height<=480]+ba/b[height<=480]/bv*+ba/b",
#         "360p": "bv*[height<=360]+ba/b[height<=360]/bv*+ba/b",
#         "Best": "bv*+ba/b",
#     }
#     return mapping.get(quality, "bv*+ba/b")


# def procces_youtube(url, download_type):
#     print("URL: ", url)
#     print("TYPE: ", download_type)

#     try:
#         with yt_dlp.YoutubeDL(_base_ydl_opts()) as ydl:
#             info = ydl.extract_info(url, download=False)

#         thumbnail = info.get("thumbnail")
#         if not thumbnail and info.get("thumbnails"):
#             thumbnail = info["thumbnails"][-1].get("url")

#         heights = {
#             f.get("height")
#             for f in (info.get("formats") or [])
#             if f.get("vcodec") != "none" and isinstance(f.get("height"), int)
#         }
#         preferred_order = [1080, 720, 480, 360]
#         available_qualities = [f"{h}p" for h in preferred_order if h in heights]
#         if not available_qualities:
#             available_qualities = ["720p", "480p", "360p"]
#         available_qualities.append("Best")

#         return {
#             "success": True,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "thumbnail": thumbnail,
#             "download_type": download_type,
#             "available_qualities": available_qualities,
#         }

#     except DownloadError as error:
#         return {"success": False, "error": str(error)}
#     except Exception as error:
#         return {"success": False, "error": f"Unexpected error: {error}"}


# def download_youtube_media(url: str, download_type: str, quality: str = "Best") -> dict:
#     DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
#     ydl_opts = _base_ydl_opts()
#     ydl_opts["outtmpl"] = str(DOWNLOAD_DIR / "%(title)s [%(id)s].%(ext)s")

#     if download_type == "audio":
#         bitrate = quality if quality in ("128", "192", "320") else "192"
#         ydl_opts["format"] = "ba/b"
#         ydl_opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": bitrate,
#             }
#         ]
#     else:
#         ydl_opts["format"] = _video_format_selector(quality)
#         ydl_opts["merge_output_format"] = "mp4"

#     try:
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             info = ydl.extract_info(url, download=True)
#             file_path = ydl.prepare_filename(info)

#             if download_type == "audio":
#                 mp3_path = str(Path(file_path).with_suffix(".mp3"))
#                 if Path(mp3_path).exists():
#                     file_path = mp3_path
#             else:
#                 mp4_path = str(Path(file_path).with_suffix(".mp4"))
#                 if Path(mp4_path).exists():
#                     file_path = mp4_path

#         return {
#             "success": True,
#             "file_path": file_path,
#             "title": info.get("title") or "Downloaded Media",
#         }

#     except DownloadError as error:
#         return {"success": False, "error": str(error)}
#     except Exception as error:
# #         return {"success": False, "error": f"Unexpected error: {error}"}


# import re
# import logging
# from pathlib import Path
# from typing import Any
# import yt_dlp

# DOWNLOAD_DIR = Path("downloads")
# # PROXY_URL = "http://127.0.0.1:10808"
# COOKIE_FILE = r"C:\Users\Taha\Downloads\cookies.txt"
# UNAVAILABLE_MSG = "The service is currently unavailable\nPlease try again later."

# VIDEO_QUALITIES = ["1080p", "720p", "480p", "360p", "Best"]
# AUDIO_QUALITIES = ["320", "192", "128"]


# _ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*m|\[[0-9;]*m")


# def _format_error_message(exc: Exception) -> str:
#     cleaned = _ANSI_ESCAPE_RE.sub("", str(exc)).strip()
#     logging.warning("yt-dlp error: %s", cleaned)
#     return UNAVAILABLE_MSG


# def _base_ydl_opts() -> dict[str, Any]:
#     DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
#     opts: dict[str, Any] = {
#         "quiet": True,
#         "no_warnings": True,
#         "noplaylist": True,
#         "cookiefile": COOKIE_FILE,
#         "retries": 5,
#         "fragment_retries": 5,
#         "socket_timeout": 30,
#         "outtmpl": str(DOWNLOAD_DIR / "%(title)s [%(id)s].%(ext)s"),
#     }
#     # if PROXY_URL:
#     #     opts["proxy"] = PROXY_URL
#     if COOKIE_FILE:
#         cookie_path = Path(COOKIE_FILE)
#         if cookie_path.exists():
#             opts["cookiefile"] = str(cookie_path)
#     return opts


# def _video_format_selector(quality: str) -> str:
#     mapping = {
#         "1080p": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b",
#         "720p": "bv*[height<=720][ext=mp4]+ba[ext=m4a]/bv*[height<=720]+ba/b",
#         "480p": "bv*[height<=480][ext=mp4]+ba[ext=m4a]/bv*[height<=480]+ba/b",
#         "360p": "bv*[height<=360][ext=mp4]+ba[ext=m4a]/bv*[height<=360]+ba/b",
#         "Best": "bv*+ba/b",
#     }
#     return mapping.get(quality, "bv*+ba/b")


# def procces_youtube(url: str, download_type: str = "video") -> dict[str, Any]:
#     opts = _base_ydl_opts()
#     opts["skip_download"] = True

#     try:
#         with yt_dlp.YoutubeDL(opts) as ydl:
#             info = ydl.extract_info(url, download=False)

#         if not info:
#             return {"success": False, "error": "Empty metadata returned by yt-dlp."}

#         if download_type == "audio":
#             available_qualities = AUDIO_QUALITIES
#         else:
#             heights = set()
#             for fmt in info.get("formats") or []:
#                 h = fmt.get("height")
#                 vcodec = fmt.get("vcodec")
#                 if h and vcodec and vcodec != "none":
#                     for target_h in (1080, 720, 480, 360):
#                         if h >= target_h:
#                             heights.add(f"{target_h}p")
#             ordered = [q for q in ["1080p", "720p", "480p", "360p"] if q in heights]
#             ordered.append("Best")
#             available_qualities = ordered

#         return {
#             "success": True,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "width": info.get("width"),
#             "height": info.get("height"),
#             "thumbnail": info.get("thumbnail"),
#             "download_type": download_type,
#             "available_qualities": available_qualities,
#         }
#     except Exception as e:
#         return {"success": False, "error": _format_error_message(e)}


# def download_youtube_media(
#     url: str, download_type: str = "video", quality: str = "Best"
# ) -> dict[str, Any]:
#     opts = _base_ydl_opts()
#     opts["writethumbnail"] = True

#     if download_type == "audio":
#         bitrate = quality if quality in AUDIO_QUALITIES else "320"
#         opts["format"] = "ba/b"
#         opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": bitrate,
#             },
#             {
#                 "key": "FFmpegThumbnailsConvertor",
#                 "format": "jpg",
#             },
#         ]
#     else:
#         opts["format"] = _video_format_selector(quality)
#         opts["merge_output_format"] = "mp4"
#         opts["postprocessor_args"] = {
#             "merger": ["-movflags", "+faststart"],
#         }
#         opts["postprocessors"] = [
#             {
#                 "key": "FFmpegThumbnailsConvertor",
#                 "format": "jpg",
#             }
#         ]

#     try:
#         with yt_dlp.YoutubeDL(opts) as ydl:
#             info = ydl.extract_info(url, download=True)
#             base_filename = Path(ydl.prepare_filename(info))

#         if download_type == "audio":
#             final_path = base_filename.with_suffix(".mp3")
#         else:
#             final_path = base_filename.with_suffix(".mp4")

#         if not final_path.exists():
#             candidates = sorted(
#                 DOWNLOAD_DIR.glob(f"*[{info.get('id')}]*"),
#                 key=lambda p: p.stat().st_mtime,
#                 reverse=True,
#             )
#             media_candidates = [
#                 p
#                 for p in candidates
#                 if p.suffix.lower() in (".mp4", ".mp3", ".m4a", ".webm")
#             ]
#             if media_candidates:
#                 final_path = media_candidates[0]

#         thumb_path: Path | None = None
#         possible_thumbs = [
#             base_filename.with_suffix(".jpg"),
#             base_filename.with_suffix(".webp"),
#             base_filename.with_suffix(".png"),
#         ]
#         for pt in possible_thumbs:
#             if pt.exists():
#                 thumb_path = pt
#                 break

#         if not thumb_path and info.get("id"):
#             for img_ext in (".jpg", ".jpeg", ".png", ".webp"):
#                 matches = list(DOWNLOAD_DIR.glob(f"*[{info['id']}]*{img_ext}"))
#                 if matches:
#                     thumb_path = matches[0]
#                     break

#         return {
#             "success": True,
#             "file_path": str(final_path),
#             "thumbnail_path": str(thumb_path) if thumb_path else None,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "width": info.get("width"),
#             "height": info.get("height"),
#         }
#     except Exception as e:
#         return {"success": False, "error": _format_error_message(e)}


# import logging
# import os
# import re
# from pathlib import Path
# from typing import Any
# import yt_dlp

# DOWNLOAD_DIR = Path(os.getenv("DOWNLOAD_DIR", "downloads"))
# UNAVAILABLE_MSG = "The service is currently unavailable\nPlease try again later."

# VIDEO_QUALITIES = ["1080p", "720p", "480p", "360p", "Best"]
# AUDIO_QUALITIES = ["320", "192", "128"]

# _ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*m|\[[0-9;]*m")
# _AUTH_ERROR_KEYWORDS = (
#     "sign in",
#     "confirm you’re not a bot",
#     "confirm you're not a bot",
#     "cookies",
#     "age-restricted",
#     "members-only",
#     "login required",
# )


# def _format_error_message(exc: Exception) -> str:
#     cleaned = _ANSI_ESCAPE_RE.sub("", str(exc)).strip()
#     logging.warning("yt-dlp error: %s", cleaned)
#     return UNAVAILABLE_MSG


# def _get_proxy_url() -> str | None:
#     proxy = (os.getenv("PROXY_URL") or "").strip()
#     return proxy or None


# def _get_cookies_file() -> str | None:
#     cookies_env = (os.getenv("COOKIES_PATH") or "").strip()
#     if not cookies_env:
#         return None
#     p = Path(cookies_env)
#     return str(p) if p.is_file() else None


# def _base_ydl_opts(use_cookies: bool = False) -> dict[str, Any]:
#     DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
#     opts: dict[str, Any] = {
#         "quiet": True,
#         "no_warnings": True,
#         "noplaylist": True,
#         "retries": 5,
#         "fragment_retries": 5,
#         "socket_timeout": 30,
#         "outtmpl": str(DOWNLOAD_DIR / "%(title)s [%(id)s].%(ext)s"),
#         "extractor_args": {
#             "youtube": {
#                 "player_client": ["web_safari", "mweb", "tv"],
#             }
#         },
#     }

#     proxy_url = _get_proxy_url()
#     if proxy_url:
#         opts["proxy"] = proxy_url

#     if use_cookies:
#         cookie_file = _get_cookies_file()
#         if cookie_file:
#             opts["cookiefile"] = cookie_file

#     return opts


# def _is_auth_error(exc: Exception) -> bool:
#     msg = _ANSI_ESCAPE_RE.sub("", str(exc)).lower()
#     return any(k in msg for k in _AUTH_ERROR_KEYWORDS)


# def _extract_with_fallback(build_opts_fn, url: str, download: bool) -> dict[str, Any]:
#     no_cookie_opts = build_opts_fn(use_cookies=False)
#     try:
#         with yt_dlp.YoutubeDL(no_cookie_opts) as ydl:
#             info = ydl.extract_info(url, download=download)
#             if not info:
#                 raise RuntimeError("Empty metadata returned by yt-dlp.")
#             return info
#     except Exception as first_exc:
#         if _is_auth_error(first_exc) and _get_cookies_file():
#             logging.info("Retrying yt-dlp with cookies after auth/bot challenge.")
#             cookie_opts = build_opts_fn(use_cookies=True)
#             with yt_dlp.YoutubeDL(cookie_opts) as ydl:
#                 info = ydl.extract_info(url, download=download)
#                 if not info:
#                     raise RuntimeError("Empty metadata returned by yt-dlp.")
#                 return info
#         raise


# def _video_format_selector(quality: str) -> str:
#     mapping = {
#         "1080p": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b",
#         "720p": "bv*[height<=720][ext=mp4]+ba[ext=m4a]/bv*[height<=720]+ba/b",
#         "480p": "bv*[height<=480][ext=mp4]+ba[ext=m4a]/bv*[height<=480]+ba/b",
#         "360p": "bv*[height<=360][ext=mp4]+ba[ext=m4a]/bv*[height<=360]+ba/b",
#         "Best": "bv*+ba/b",
#     }
#     return mapping.get(quality, "bv*+ba/b")


# def procces_youtube(url: str, download_type: str = "video") -> dict[str, Any]:
#     def build_opts(use_cookies: bool) -> dict[str, Any]:
#         opts = _base_ydl_opts(use_cookies=use_cookies)
#         opts["skip_download"] = True
#         return opts

#     try:
#         info = _extract_with_fallback(build_opts, url=url, download=False)

#         if download_type == "audio":
#             available_qualities = AUDIO_QUALITIES
#         else:
#             heights = set()
#             for fmt in info.get("formats") or []:
#                 h = fmt.get("height")
#                 vcodec = fmt.get("vcodec")
#                 if h and vcodec and vcodec != "none":
#                     for target_h in (1080, 720, 480, 360):
#                         if h >= target_h:
#                             heights.add(f"{target_h}p")
#             ordered = [q for q in ["1080p", "720p", "480p", "360p"] if q in heights]
#             ordered.append("Best")
#             available_qualities = ordered

#         return {
#             "success": True,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "width": info.get("width"),
#             "height": info.get("height"),
#             "thumbnail": info.get("thumbnail"),
#             "download_type": download_type,
#             "available_qualities": available_qualities,
#         }
#     except Exception as e:
#         return {"success": False, "error": _format_error_message(e)}


# def download_youtube_media(
#     url: str, download_type: str = "video", quality: str = "Best"
# ) -> dict[str, Any]:
#     def build_opts(use_cookies: bool) -> dict[str, Any]:
#         opts = _base_ydl_opts(use_cookies=use_cookies)
#         opts["writethumbnail"] = True

#         if download_type == "audio":
#             bitrate = quality if quality in AUDIO_QUALITIES else "320"
#             opts["format"] = "ba/b"
#             opts["postprocessors"] = [
#                 {
#                     "key": "FFmpegExtractAudio",
#                     "preferredcodec": "mp3",
#                     "preferredquality": bitrate,
#                 },
#                 {
#                     "key": "FFmpegThumbnailsConvertor",
#                     "format": "jpg",
#                 },
#             ]
#         else:
#             opts["format"] = _video_format_selector(quality)
#             opts["merge_output_format"] = "mp4"
#             opts["postprocessor_args"] = {
#                 "merger": ["-movflags", "+faststart"],
#             }
#             opts["postprocessors"] = [
#                 {
#                     "key": "FFmpegThumbnailsConvertor",
#                     "format": "jpg",
#                 }
#             ]
#         return opts

#     try:
#         info = _extract_with_fallback(build_opts, url=url, download=True)

#         with yt_dlp.YoutubeDL(_base_ydl_opts(use_cookies=False)) as ydl:
#             base_filename = Path(ydl.prepare_filename(info))

#         if download_type == "audio":
#             final_path = base_filename.with_suffix(".mp3")
#         else:
#             final_path = base_filename.with_suffix(".mp4")

#         if not final_path.exists():
#             candidates = sorted(
#                 DOWNLOAD_DIR.glob(f"*[{info.get('id')}]*"),
#                 key=lambda p: p.stat().st_mtime,
#                 reverse=True,
#             )
#             media_candidates = [
#                 p
#                 for p in candidates
#                 if p.suffix.lower() in (".mp4", ".mp3", ".m4a", ".webm")
#             ]
#             if media_candidates:
#                 final_path = media_candidates[0]

#         thumb_path: Path | None = None
#         possible_thumbs = [
#             base_filename.with_suffix(".jpg"),
#             base_filename.with_suffix(".webp"),
#             base_filename.with_suffix(".png"),
#         ]
#         for pt in possible_thumbs:
#             if pt.exists():
#                 thumb_path = pt
#                 break

#         if not thumb_path and info.get("id"):
#             for img_ext in (".jpg", ".jpeg", ".png", ".webp"):
#                 matches = list(DOWNLOAD_DIR.glob(f"*[{info['id']}]*{img_ext}"))
#                 if matches:
#                     thumb_path = matches[0]
#                     break

#         return {
#             "success": True,
#             "file_path": str(final_path),
#             "thumbnail_path": str(thumb_path) if thumb_path else None,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "width": info.get("width"),
#             "height": info.get("height"),
#         }
#     except Exception as e:
#         return {"success": False, "error": _format_error_message(e)}


# import logging
# import os
# import re
# from pathlib import Path
# from typing import Any
# import yt_dlp

# DOWNLOAD_DIR = Path(os.getenv("DOWNLOAD_DIR", "downloads"))
# UNAVAILABLE_MSG = "The service is currently unavailable\nPlease try again later."

# VIDEO_QUALITIES = ["1080p", "720p", "480p", "360p", "Best"]
# AUDIO_QUALITIES = ["320", "192", "128"]

# _ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*m|\[[0-9;]*m")
# _AUTH_ERROR_KEYWORDS = (
#     "sign in",
#     "confirm you’re not a bot",
#     "confirm you're not a bot",
#     "cookies",
#     "age-restricted",
#     "members-only",
#     "login required",
# )


# def _format_error_message(exc: Exception) -> str:
#     cleaned = _ANSI_ESCAPE_RE.sub("", str(exc)).strip()
#     logging.warning("yt-dlp error: %s", cleaned)
#     return UNAVAILABLE_MSG


# def _get_proxy_url() -> str | None:
#     proxy = (os.getenv("PROXY_URL") or "").strip()
#     return proxy or None


# def _get_cookies_file() -> str | None:
#     cookies_env = (os.getenv("COOKIES_PATH") or "").strip()
#     if not cookies_env:
#         logging.info("Cookies check: COOKIES_PATH is empty.")
#         return None
#     p = Path(cookies_env)
#     exists = p.is_file()
#     size = p.stat().st_size if exists else 0
#     logging.info("Cookies check: path=%s exists=%s size=%s", p, exists, size)
#     return str(p) if (exists and size > 0) else None


# def _base_ydl_opts(use_cookies: bool = False) -> dict[str, Any]:
#     DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
#     opts: dict[str, Any] = {
#         "quiet": True,
#         "no_warnings": True,
#         "noplaylist": True,
#         "retries": 5,
#         "fragment_retries": 5,
#         "socket_timeout": 30,
#         "outtmpl": str(DOWNLOAD_DIR / "%(title)s [%(id)s].%(ext)s"),
#         "extractor_args": {
#             "youtube": {
#                 "player_client": ["web_safari", "mweb", "tv"],
#             }
#         },
#     }

#     proxy_url = _get_proxy_url()
#     if proxy_url:
#         opts["proxy"] = proxy_url

#     if use_cookies:
#         cookie_file = _get_cookies_file()
#         if cookie_file:
#             opts["cookiefile"] = cookie_file

#     return opts


# def _is_auth_error(exc: Exception) -> bool:
#     msg = _ANSI_ESCAPE_RE.sub("", str(exc)).lower()
#     return any(k in msg for k in _AUTH_ERROR_KEYWORDS)


# def _extract_with_fallback(build_opts_fn, url: str, download: bool) -> dict[str, Any]:
#     no_cookie_opts = build_opts_fn(use_cookies=False)
#     try:
#         with yt_dlp.YoutubeDL(no_cookie_opts) as ydl:
#             info = ydl.extract_info(url, download=download)
#             if not info:
#                 raise RuntimeError("Empty metadata returned by yt-dlp.")
#             return info
#     except Exception as first_exc:
#         if _is_auth_error(first_exc) and _get_cookies_file():
#             logging.info("Retrying yt-dlp with cookies after auth/bot challenge.")
#             cookie_opts = build_opts_fn(use_cookies=True)
#             with yt_dlp.YoutubeDL(cookie_opts) as ydl:
#                 info = ydl.extract_info(url, download=download)
#                 if not info:
#                     raise RuntimeError("Empty metadata returned by yt-dlp.")
#                 return info
#         raise


# def _video_format_selector(quality: str) -> str:
#     mapping = {
#         "1080p": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b",
#         "720p": "bv*[height<=720][ext=mp4]+ba[ext=m4a]/bv*[height<=720]+ba/b",
#         "480p": "bv*[height<=480][ext=mp4]+ba[ext=m4a]/bv*[height<=480]+ba/b",
#         "360p": "bv*[height<=360][ext=mp4]+ba[ext=m4a]/bv*[height<=360]+ba/b",
#         "Best": "bv*+ba/b",
#     }
#     return mapping.get(quality, "bv*+ba/b")


# def procces_youtube(url: str, download_type: str = "video") -> dict[str, Any]:
#     def build_opts(use_cookies: bool) -> dict[str, Any]:
#         opts = _base_ydl_opts(use_cookies=use_cookies)
#         opts["skip_download"] = True
#         return opts

#     try:
#         info = _extract_with_fallback(build_opts, url=url, download=False)

#         if download_type == "audio":
#             available_qualities = AUDIO_QUALITIES
#         else:
#             heights = set()
#             for fmt in info.get("formats") or []:
#                 h = fmt.get("height")
#                 vcodec = fmt.get("vcodec")
#                 if h and vcodec and vcodec != "none":
#                     for target_h in (1080, 720, 480, 360):
#                         if h >= target_h:
#                             heights.add(f"{target_h}p")
#             ordered = [q for q in ["1080p", "720p", "480p", "360p"] if q in heights]
#             ordered.append("Best")
#             available_qualities = ordered

#         return {
#             "success": True,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "width": info.get("width"),
#             "height": info.get("height"),
#             "thumbnail": info.get("thumbnail"),
#             "download_type": download_type,
#             "available_qualities": available_qualities,
#         }
#     except Exception as e:
#         return {"success": False, "error": _format_error_message(e)}


# def download_youtube_media(
#     url: str, download_type: str = "video", quality: str = "Best"
# ) -> dict[str, Any]:
#     def build_opts(use_cookies: bool) -> dict[str, Any]:
#         opts = _base_ydl_opts(use_cookies=use_cookies)
#         opts["writethumbnail"] = True

#         if download_type == "audio":
#             bitrate = quality if quality in AUDIO_QUALITIES else "320"
#             opts["format"] = "ba/b"
#             opts["postprocessors"] = [
#                 {
#                     "key": "FFmpegExtractAudio",
#                     "preferredcodec": "mp3",
#                     "preferredquality": bitrate,
#                 },
#                 {
#                     "key": "FFmpegThumbnailsConvertor",
#                     "format": "jpg",
#                 },
#             ]
#         else:
#             opts["format"] = _video_format_selector(quality)
#             opts["merge_output_format"] = "mp4"
#             opts["postprocessor_args"] = {
#                 "merger": ["-movflags", "+faststart"],
#             }
#             opts["postprocessors"] = [
#                 {
#                     "key": "FFmpegThumbnailsConvertor",
#                     "format": "jpg",
#                 }
#             ]
#         return opts

#     try:
#         info = _extract_with_fallback(build_opts, url=url, download=True)

#         with yt_dlp.YoutubeDL(_base_ydl_opts(use_cookies=False)) as ydl:
#             base_filename = Path(ydl.prepare_filename(info))

#         if download_type == "audio":
#             final_path = base_filename.with_suffix(".mp3")
#         else:
#             final_path = base_filename.with_suffix(".mp4")

#         if not final_path.exists():
#             candidates = sorted(
#                 DOWNLOAD_DIR.glob(f"*[{info.get('id')}]*"),
#                 key=lambda p: p.stat().st_mtime,
#                 reverse=True,
#             )
#             media_candidates = [
#                 p
#                 for p in candidates
#                 if p.suffix.lower() in (".mp4", ".mp3", ".m4a", ".webm")
#             ]
#             if media_candidates:
#                 final_path = media_candidates[0]

#         thumb_path: Path | None = None
#         possible_thumbs = [
#             base_filename.with_suffix(".jpg"),
#             base_filename.with_suffix(".webp"),
#             base_filename.with_suffix(".png"),
#         ]
#         for pt in possible_thumbs:
#             if pt.exists():
#                 thumb_path = pt
#                 break

#         if not thumb_path and info.get("id"):
#             for img_ext in (".jpg", ".jpeg", ".png", ".webp"):
#                 matches = list(DOWNLOAD_DIR.glob(f"*[{info['id']}]*{img_ext}"))
#                 if matches:
#                     thumb_path = matches[0]
#                     break

#         return {
#             "success": True,
#             "file_path": str(final_path),
#             "thumbnail_path": str(thumb_path) if thumb_path else None,
#             "title": info.get("title"),
#             "duration": info.get("duration"),
#             "width": info.get("width"),
#             "height": info.get("height"),
#         }
#     except Exception as e:
#         return {"success": False, "error": _format_error_message(e)}


# import asyncio
# import os
# from pathlib import Path
# import tempfile
# from typing import Any
# import httpx
# import yt_dlp

# YT_WORKER_URL = os.getenv("YT_WORKER_URL", "").strip().rstrip("/")
# PROXY_URL = os.getenv("PROXY_URL", "").strip()
# COOKIES_PATH = os.getenv("COOKIES_PATH", "").strip()
# UNAVAILABLE_MSG = "The service is currently unavailable\nPlease try again later."


# def _base_ydl_opts() -> dict[str, Any]:
#     opts: dict[str, Any] = {
#         "quiet": True,
#         "no_warnings": True,
#         "noplaylist": True,
#     }
#     if PROXY_URL:
#         opts["proxy"] = PROXY_URL
#     if COOKIES_PATH and Path(COOKIES_PATH).is_file():
#         opts["cookiefile"] = COOKIES_PATH
#     return opts


# async def procces_youtube(url: str, *args: Any, **kwargs: Any) -> dict[str, Any]:
#     download_type = kwargs.get("download_type") or (
#         args[0] if len(args) > 0 and isinstance(args[0], str) else "video"
#     )
#     if YT_WORKER_URL:
#         return await _fetch_info_remote(url=url, download_type=download_type)
#     return await asyncio.to_thread(_extract_info_local, url)


# async def _fetch_info_remote(url: str, download_type: str = "video") -> dict[str, Any]:
#     async with httpx.AsyncClient(timeout=120.0) as client:
#         response = await client.post(
#             f"{YT_WORKER_URL}/info",
#             json={"url": url, "download_type": download_type},
#         )
#         response.raise_for_status()
#         return response.json()


# async def _download_media_remote(
#     url: str,
#     download_type: str = "video",
#     quality: str = "Best",
# ) -> Path:
#     tmp_dir = tempfile.mkdtemp(prefix="yt_bot_")
#     ext = ".mp3" if download_type == "audio" else ".mp4"
#     out_file = Path(tmp_dir) / f"media{ext}"

#     async with httpx.AsyncClient(timeout=600.0) as client:
#         async with client.stream(
#             "POST",
#             f"{YT_WORKER_URL}/download",
#             json={
#                 "url": url,
#                 "download_type": download_type,
#                 "quality": quality,
#             },
#         ) as response:
#             response.raise_for_status()
#             with open(out_file, "wb") as f:
#                 async for chunk in response.aiter_bytes(chunk_size=1024 * 256):
#                     f.write(chunk)

#     return out_file


# def _extract_info_local(url: str) -> dict[str, Any]:
#     opts = _base_ydl_opts()
#     opts["skip_download"] = True
#     with yt_dlp.YoutubeDL(opts) as ydl:
#         info = ydl.extract_info(url, download=False)
#     return {
#         "title": info.get("title"),
#         "duration": info.get("duration"),
#         "width": info.get("width"),
#         "height": info.get("height"),
#         "thumbnail": info.get("thumbnail"),
#     }


# def _download_local(
#     url: str, download_type: str = "video", quality: str = "Best"
# ) -> Path:
#     tmp_dir = tempfile.mkdtemp(prefix="yt_local_")
#     outtmpl = str(Path(tmp_dir) / "%(title)s [%(id)s].%(ext)s")

#     opts = _base_ydl_opts()
#     opts["outtmpl"] = outtmpl

#     if download_type == "audio":
#         bitrate = quality if quality in ("320", "192", "128") else "320"
#         opts["format"] = "ba/b"
#         opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": bitrate,
#             }
#         ]
#     else:
#         q_map = {
#             "1080p": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b",
#             "720p": "bv*[height<=720][ext=mp4]+ba[ext=m4a]/bv*[height<=720]+ba/b",
#             "480p": "bv*[height<=480][ext=mp4]+ba[ext=m4a]/bv*[height<=480]+ba/b",
#             "360p": "bv*[height<=360][ext=mp4]+ba[ext=m4a]/bv*[height<=360]+ba/b",
#             "Best": "bv*+ba/b",
#         }
#         opts["format"] = q_map.get(quality, "bv*+ba/b")
#         opts["merge_output_format"] = "mp4"

#     with yt_dlp.YoutubeDL(opts) as ydl:
#         info = ydl.extract_info(url, download=True)
#         base = Path(ydl.prepare_filename(info))

#     target = base.with_suffix(".mp3" if download_type == "audio" else ".mp4")
#     if not target.exists():
#         files = [p for p in Path(tmp_dir).iterdir() if p.is_file()]
#         if not files:
#             raise RuntimeError("No output file produced.")
#         target = files[0]

#     return target


# async def get_video_info(url: str, download_type: str = "video") -> dict[str, Any]:
#     if YT_WORKER_URL:
#         return await _fetch_info_remote(url=url, download_type=download_type)
#     return await asyncio.to_thread(_extract_info_local, url)


# async def download_youtube_media(
#     url: str,
#     download_type: str = "video",
#     quality: str = "Best",
# ) -> Path:
#     if YT_WORKER_URL:
#         return await _download_media_remote(
#             url=url,
#             download_type=download_type,
#             quality=quality,
#         )
#     return await asyncio.to_thread(_download_local, url, download_type, quality)

import asyncio
import os
from pathlib import Path
import tempfile
from typing import Any
import httpx
import yt_dlp

YT_WORKER_URL = os.getenv("YT_WORKER_URL", "").strip().rstrip("/")
PROXY_URL = os.getenv("PROXY_URL", "").strip()
COOKIES_PATH = os.getenv("COOKIES_PATH", "").strip()
UNAVAILABLE_MSG = "The service is currently unavailable\nPlease try again later."


def _get_worker_url() -> str:
    raw = (
        (os.getenv("YT_WORKER_URL") or YT_WORKER_URL or "")
        .strip()
        .strip('"')
        .strip("'")
        .rstrip("/")
    )
    if not raw:
        return ""
    if not raw.startswith(("http://", "https://")):
        raw = f"https://{raw}"
    return raw


def _base_ydl_opts() -> dict[str, Any]:
    opts: dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
    }
    if PROXY_URL:
        opts["proxy"] = PROXY_URL
    if COOKIES_PATH and Path(COOKIES_PATH).is_file():
        opts["cookiefile"] = COOKIES_PATH
    return opts


async def _fetch_info_remote(url: str, download_type: str = "video") -> dict[str, Any]:
    worker_url = _get_worker_url()
    if not worker_url:
        raise ValueError("YT_WORKER_URL is empty or not set in environment.")
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(
            f"{worker_url}/info",
            json={"url": url, "download_type": download_type},
        )
        response.raise_for_status()
        return response.json()


async def _download_media_remote(
    url: str,
    download_type: str = "video",
    quality: str = "Best",
) -> Path:
    worker_url = _get_worker_url()
    if not worker_url:
        raise ValueError("YT_WORKER_URL is empty or not set in environment.")

    tmp_dir = tempfile.mkdtemp(prefix="yt_bot_")
    ext = ".mp3" if download_type == "audio" else ".mp4"
    out_file = Path(tmp_dir) / f"media{ext}"

    async with httpx.AsyncClient(timeout=600.0) as client:
        async with client.stream(
            "POST",
            f"{worker_url}/download",
            json={
                "url": url,
                "download_type": download_type,
                "quality": quality,
            },
        ) as response:
            response.raise_for_status()
            with open(out_file, "wb") as f:
                async for chunk in response.aiter_bytes(chunk_size=1024 * 256):
                    f.write(chunk)

    return out_file


def _extract_info_local(url: str) -> dict[str, Any]:
    opts = _base_ydl_opts()
    opts["skip_download"] = True
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    return {
        "title": info.get("title"),
        "duration": info.get("duration"),
        "width": info.get("width"),
        "height": info.get("height"),
        "thumbnail": info.get("thumbnail"),
    }


def _download_local(
    url: str, download_type: str = "video", quality: str = "Best"
) -> Path:
    tmp_dir = tempfile.mkdtemp(prefix="yt_local_")
    outtmpl = str(Path(tmp_dir) / "%(title)s [%(id)s].%(ext)s")

    opts = _base_ydl_opts()
    opts["outtmpl"] = outtmpl

    if download_type == "audio":
        bitrate = quality if quality in ("320", "192", "128") else "320"
        opts["format"] = "ba/b"
        opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": bitrate,
            }
        ]
    else:
        q_map = {
            "1080p": "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/bv*[height<=1080]+ba/b",
            "720p": "bv*[height<=720][ext=mp4]+ba[ext=m4a]/bv*[height<=720]+ba/b",
            "480p": "bv*[height<=480][ext=mp4]+ba[ext=m4a]/bv*[height<=480]+ba/b",
            "360p": "bv*[height<=360][ext=mp4]+ba[ext=m4a]/bv*[height<=360]+ba/b",
            "Best": "bv*+ba/b",
        }
        opts["format"] = q_map.get(quality, "bv*+ba/b")
        opts["merge_output_format"] = "mp4"

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        base = Path(ydl.prepare_filename(info))

    target = base.with_suffix(".mp3" if download_type == "audio" else ".mp4")
    if not target.exists():
        files = [p for p in Path(tmp_dir).iterdir() if p.is_file()]
        if not files:
            raise RuntimeError("No output file produced.")
        target = files[0]

    return target


async def procces_youtube(url: str, *args: Any, **kwargs: Any) -> dict[str, Any]:
    download_type = kwargs.get("download_type") or (
        args[0] if len(args) > 0 and isinstance(args[0], str) else "video"
    )
    worker_url = _get_worker_url()
    try:
        if worker_url:
            data = await _fetch_info_remote(url=url, download_type=download_type)
        else:
            data = await asyncio.to_thread(_extract_info_local, url)

        if isinstance(data, dict) and "success" in data:
            return {
                "download_type": download_type,
                **data,
            }

        return {
            "success": True,
            "download_type": download_type,
            **(data if isinstance(data, dict) else {}),
        }
    except Exception as exc:
        return {
            "success": False,
            "error": str(exc) or UNAVAILABLE_MSG,
        }


async def download_youtube_media(
    url: str,
    download_type: str = "video",
    quality: str = "Best",
) -> dict[str, Any]:
    worker_url = _get_worker_url()
    try:
        if worker_url:
            file_path = await _download_media_remote(
                url=url,
                download_type=download_type,
                quality=quality,
            )
        else:
            file_path = await asyncio.to_thread(
                _download_local, url, download_type, quality
            )

        return {
            "success": True,
            "file_path": str(file_path),
        }
    except Exception as exc:
        return {
            "success": False,
            "error": str(exc) or UNAVAILABLE_MSG,
        }
