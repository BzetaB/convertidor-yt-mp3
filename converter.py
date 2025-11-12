import yt_dlp
from urllib.parse import urlparse, parse_qs

#Detectar si el url esta dentro de un mix de youtube
def detect_youtube_url_mix(url:str) -> str:
    parsed = urlparse(url)
    query = parse_qs(parsed.query)
    
    is_mix = False

    if "list" in query:
        list_value = query["list"][0]
        if list_value.startswith(("RD","OL", "PL", "UU", "LL")):
            is_mix = True
    if "start_radio" in query:
        is_mix = True
    
    return is_mix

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
        #'noplaylist': True, #Solo convertirá un vídeo y no una playlist o mix.
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',  
        }],

        # Evitar problemas con YouTube TV client
        'extractor_args': {'youtube': {'player_client': ['android']}},
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


if __name__ == '__main__':
    link = input("Ingresa el link de YouTube: ")
    is_mix = detect_youtube_url_mix(link)
    if is_mix:
        print("Se detectó que el enlace pertenece a un MIX, lista automática, album o playlist de YouTube.")
        question = input("Deseas descargar el mix completo? [S]í - [N]o: ").strip().upper()

        while question not in ('S', 'N'):
            print("Solo S o N")
            question = input("¿Deseas descargar el mix completo? [S]í / [N]o: ").strip().upper()

        if question == 'S':
            download_mp3(link)
            print("Mix completo descargado en MP3")
        else:
            clean_link = clean_youtube_url(link)
            download_mp3(clean_link)
            print("Solo el video individual fue descargado en MP3")
    else:
        clean_link = clean_youtube_url(link)
        download_mp3(clean_link)
        print("Descarga completa en MP3!")