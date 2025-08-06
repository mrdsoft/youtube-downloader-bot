from pytube import YouTube
import sys

def download_video(url):
    yt = YouTube(url)
    stream = yt.streams.get_highest_resolution()
    stream.download(filename='video.mp4')
    print("✅ دانلود انجام شد!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        download_video(sys.argv[1])
    else:
        print("❌ لطفاً لینک ویدیو را وارد کنید.")
