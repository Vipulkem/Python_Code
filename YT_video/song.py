import yt_dlp

yt_dlp.YoutubeDL({'format': 'best',
                  'outtmpl' : '%(title)s.%(ext)s'}).download(['https://youtu.be/MO9ex-fUjyc?si=PKqmrumHgFVm49Ik'])