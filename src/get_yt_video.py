import yt_dlp


def get_yt_video_link(query, limit=3):
    opts = {"quiet": True, "skip_download": True, "extract_flat": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"ytsearch{limit}:{query}", download=False)

    entries = [e for e in info.get("entries", []) if e and e.get("id")][:limit]
    video_titles = [e.get("title", "") for e in entries]
    video_links = [f"https://www.youtube.com/watch?v={e['id']}" for e in entries]
    return video_titles, video_links