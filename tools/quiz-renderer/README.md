# Quiz reel and carousel renderer

Builds the v2 hook-first quiz reels (1080x1920, 30 fps) and carousels (1080x1350).

1. Edit `content.py` (questions, answers, explanations, captions, dates), then `python3 content.py`.
2. Reels: `node render.js out video` (or `stills` to check frames). Music comes from `../../music`.
3. Carousels: `node render_carousels.js out/carousels`.
4. Review page: `python3 build_review.py`.

Needs Playwright with Chromium, ffmpeg, and the Inter / Inter Display and Noto Color Emoji fonts.
