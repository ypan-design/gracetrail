# GracesTrail_SetsKit: the daily set of 3 (trail video, phenomenon carousel, real-clip explainer)
Unzip into a session container (not the Composio kernel). The scripts expect these paths:
- /home/claude/w     this kit, plus mettle.py, mettle_big.py, GracesTrail_Logo_512.png (Drive ids in Global_Mettle_runbook.md) and three.min.js 0.128 (npm pack three@0.128.0, build/three.min.js)
- /home/claude/sa    git clone --depth 1 -b social-assets https://github.com/ypan-design/gracetrail (gt_social.py, fonts, photos in social/sets, credits in social/sets/M.json)
- /home/claude/site  the same repo, branch main (the live pages). Copy sa/social/fonts to site/_f locally only; never commit it. Run python3 -m http.server 8123 in it.
pip install cairocffi opencv-python-headless playwright pillow numpy imageio-ffmpeg. export GT_FONTS=/home/claude/sa/social/fonts
Clips: rebuild long ones from parts: cat sa/social/sets/lava.p* > clips/lava.mp4 (same for sb, inv2); fz* and au* are whole files.

1. Explainer with real footage: add a spec to specs.py (BIG look; writes spec_<Name>.json) and a row to EDU in cfg.py
   (hook lines, which line is hot, credit, 3 short sentences, clips = (file, from s, to s, crop centre x at start, at end, zoom); 'track' as the x follows the bright subject).
   python3 run.py s e <row> = contact sheet, look at it. python3 run.py c e <row> = cover only. python3 run.py r e <row> = render.
2. Trail video: python3 turn.py <slug> <trail letter> 60 cap (labelled map still + 60 turning frames), then a row in TR in cfg.py
   (stats copied from the live page panel, 3 or 4 photos with credits). python3 run.py s t <row>, then r t <row>.
3. Phenomenon carousel: a spec in phenom_specs.py, then python3 phenom_specs.py <code>. 7 slides, 1080x1350.
Captions: posts.py writes posts.json. mkdoc.py and mkvid.py show how a Global_Social row is built.
A render takes 1 to 2 minutes; run it in the foreground, one at a time. Every video comes out 1080x1920, with its own music, under 3.8 MB.
