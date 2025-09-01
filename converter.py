import yt_dlp

def download_mp3(url: str):
    ydl_opts =  {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s', 
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == '__main__':
    link = input("Ingresa el link de YouTube: ")
    download_mp3(link)
    print("Descarga completa en MP3!")