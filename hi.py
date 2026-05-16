from pytube import YouTube

url = input("Enter YouTube video URL: ")
path = input("Enter destination folder path: ")

try:
    yt = YouTube(url)

    print("Downloading:", yt.title)

    stream = yt.streams.get_highest_resolution()
    stream.download(path)

    print("Download completed!")

except Exception as e:
    print("Error:", e)