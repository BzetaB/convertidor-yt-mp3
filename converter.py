import yt_dlp
from urllib.parse import urlparse, parse_qs

#Limpiar URL cuando el vídeo esté dentro de un mix de youtube
def clean_youtube_url(url: str) -> str:
    parsed = urlparse(url)
    query = parse_qs(parsed.query)

    if "v" in query:
        video_id = query["v"][0]
        return f"https://www.youtube.com/watch?v={video_id}"
    
    return url

#Convertidor
def download_mp3(url: str):
    ydl_opts =  {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s', 
        'noplaylist': True, #Solo convertirá un vídeo y no una playlist o mix.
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
    clean_link= clean_youtube_url(link)
    download_mp3(clean_link)
    print("Descarga completa en MP3!")