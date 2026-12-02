"""Assemble the final cut of "Last Call" from the picked takes.

Edit the CUT list (file, in_s, out_s), then run: python assemble.py
Output: last_call_final.mp4 (1920x1080, 25 fps, AAC 48 kHz, loudness -16 LUFS).
"""
import subprocess, tempfile
from pathlib import Path

FF = str(Path.home() / "AppData/Local/Microsoft/WinGet/Links/ffmpeg.exe")
A = Path(__file__).parent / "assets"
OUT = Path(__file__).parent / "last_call_final_v2.mp4"
# slow 1.00 -> 1.12 push-in over 6 s at 25 fps
PUSH = "scale=w='trunc(1920*(1+0.12*t/6)/2)*2':h=-2:eval=frame,crop=1920:1080,"

CUT = [  # (clip, in_s, out_s or None = to end, extra video filter or "")
    ("scene01/s1_t2.mp4", 0, None, ""),           # retake: agent = A10 man
    ("scene02/s2_search_t1.mp4", 1.1, 7.12, ""),  # retake: gift box stays in the backpack (S1 continuity)
    ("scene02/s2_insert_t1.mp4", 0, None, "crop=1024:576:448:0,"),  # face only: no back straps (search shot has the backpack in front)     # close-up "NO, NO, NO!"
    ("scene03/s3_bridge_t1.mp4", 0, 1.55, ""),     # bridge: runs out, dives at the taxi; cut on action before the overlap at 2.1 s
    ("scene03/s3_base_v1.mp4", 0, 3.67, ""),       # cut before Longo's legs pass through the sidecar
    ("scene03/s3_backpack_t1.mp4", 0, 3.2, ""),    # insert: the backpack falls away to the city (Theo has none from S4 on)
    ("scene04/s4p1_t1.mp4", 0, 3.9, ""),          # Gemini: hand defect at 4-6 s
    ("scene04/s4p23_t1.mp4", 0, 4.5, ""),         # window shot only; street shot dropped (gibberish signs)
    ("scene05/s5_t1.mp4", 0, 4.0, ""),             # shots 1-2
    ("scene05/s5_t1.mp4", 5.0, 7.5, ""),           # skip the 4.0-5.0 flip shot (leg crosses Theo's head); stop before 7.7 s defects
    ("scene06/s6_t1.mp4", 0, 6.0, PUSH),           # near-still take: slow push-in
    ("scene07/s7_v9_t1.mp4", 3.4, None, ""),  # bounce shot only: shot 1 (cut at 3.36) is the only shot with the couple's clubs (S10 has a bouquet)
    ("scene08/s8_t1.mp4", 0, None, ""),
    # ("scene09/s9_t1.mp4", 0, None, ""),  # dropped: robe->swimsuit change behind tentacles reads as a pop in every take
    ("scene10/s10_t2.mp4", 0, 3.92, ""),          # shot 1: speck -> trio
    ("scene10/s10_catch_t1.mp4", 2.4, None, ""),  # new catch (no split screen, correct hands)
    ("scene10/s10_t2.mp4", 7.5, 12.88, "fade=t=in:st=0:d=0.5:color=white,"),  # white flash = time skip to open canopies      # shots 3: canopies / heart         # last shot replaced (glasses defect)
    ("scene10/s10_shot4_t2.mp4", 0, None, ""),
    # ("scene11/s11_t1.mp4", 0, 7.12, ""),  # dropped: forced-perspective passport reads as a scale error          # shot 1 only
    # ("scene11/s11_shot2_t1.mp4", 0, None, ""),  # dropped: curl crosses the glasses rim; painterly room flagged as style jump    # retake: no fingers through the passport
    ("scene12/s12_t3_audiofix3.mp4", 0, None, "crop=1100:619:130:80,"),  # whole take; tighter: no boarding pass / agent hand in frame;; the cage (parrot morph at 4.8 s) stays out of frame  # agent + Theo only; cage (wrong parrot design) cropped out
    # ("scene12/s12_parrot_t3.mp4", 0, None, ""),  # dropped: one-frame head/feather snap flagged as morph             # close-up: Pistachio wakes, crest springs up
]

tmp = Path(tempfile.mkdtemp())
parts = []
for i, (clip, a, b, vf) in enumerate(CUT):
    src = A / clip
    if not src.exists():
        print("skip (missing):", clip)
        continue
    p = tmp / f"p{i:02d}.mp4"
    cmd = [FF, "-v", "error", "-y", "-ss", str(a)] + (["-to", str(b)] if b else []) + [
        "-i", str(src), "-vf", vf + "scale=1920:1080,fps=25,format=yuv420p",
        "-af", "aresample=48000", "-shortest",
        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", str(p)]
    subprocess.run(cmd, check=True)
    parts.append(p); print("ok", clip, flush=True)

lst = tmp / "list.txt"
lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts))
joined = tmp / "joined.mp4"
subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)], check=True)
dur = float(subprocess.run([FF.replace("ffmpeg", "ffprobe"), "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(joined)], capture_output=True, text=True).stdout)
MUSIC = A / "music/score_v1.mp3"
# music bed at about -12 dB under the scene audio, ducked by the dialogue / effects, faded in and out
fc = (f"[0:a]asplit=2[d][sc];[1:a]atrim=0:{dur},volume=0.25,afade=t=in:d=1.5,afade=t=out:st={dur-3:.2f}:d=3[m];"
      "[m][sc]sidechaincompress=threshold=0.05:ratio=4:attack=30:release=500[md];"
      "[d][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]")
subprocess.run([FF, "-v", "error", "-y", "-i", str(joined), "-i", str(MUSIC), "-filter_complex", fc,
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(OUT)], check=True)
print("wrote", OUT, "from", len(parts), "parts")
