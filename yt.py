import yt_dlp

url = 'https://www.youtube.com/watch?v=y8yOXZtHEC4&pp=ygUIZm9vZGllZWU%3D'

ydl_opts = {
    'format' : 'best',
    'outtmpl': '%(title)s.%(ext)s',
    'quiet' : False,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download = False)
    print("Available Formats:")
    for f in info['formats']:
        print(f"{f['format_id']}: {f['resolution']} - {f['ext']}")

    print(f"\nDownloading best quality: {info['title']}")
    ydl.download([url])