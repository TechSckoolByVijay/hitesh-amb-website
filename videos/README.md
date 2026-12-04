# Videos for the Gallery page

Put Instagram shorts / reels here (downloaded .mp4 files).

Before adding, compress each clip so the site stays fast (target 2–6 MB each):

    ffmpeg -i input.mp4 -vf "scale=720:-2" -c:v libx264 -crf 28 -preset slow -an -movflags +faststart name.mp4
    ffmpeg -i name.mp4 -ss 00:00:01 -frames:v 1 -q:v 4 name.jpg     # poster image

(-an removes sound; drop it if the clip needs audio.)
Then list each video in the gallery page's video section (ask Claude to add them).
