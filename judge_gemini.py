"""Independent Gemini check of one video take (quality, consistency, physics).

Usage: python judge_gemini.py VIDEO "SCENE INTENT" [REF_IMAGE ...] [--fps 6] [--model M]
Writes VIDEO stem + "_gemini.json" next to the video and prints it.
"""
import argparse, json, os, sys, time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(Path.home() / ".claude/skills/yt-transcript-summary/scripts/.env")

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("intent")
ap.add_argument("refs", nargs="*")
ap.add_argument("--fps", type=float, default=6)
ap.add_argument("--model", default="gemini-3.1-pro-preview")
a = ap.parse_args()

PROMPT = """You are an independent QA reviewer for a stylized 3D animated short film ("Last Call").
Watch the clip frame by frame. The attached images (if any) are the locked character / prop
designs. Scene intent: {intent}

Report ONLY what you actually see. Do not praise. Look for:
- identity: a character's face, hair, glasses, clothes, colours or body proportions change, or a
  character does not match the reference image
- clipping: bodies, limbs, props or vehicles pass through each other or through scenery
- anatomy: extra / missing / fused fingers, limbs or heads; melting faces
- physics: floating without support, wrong gravity, wrong scale, objects popping in or out,
  impossible motion, wrong screen direction
- morphing: objects change shape or count; text gibberish that is readable on screen
- style: shots that leave the stylized-3D look (photoreal people, 2D drawing)
- story: does the clip show the intent? Is it entertaining (clear gag, readable acting)?

Return JSON only:
{{"defects":[{{"start_s":0.0,"end_s":0.0,"type":"identity|clipping|anatomy|physics|morphing|style|story",
"severity":"minor|major|critical","what":"..."}}],
"entertainment_1_10":0, "intent_met":true,
"clean_ranges":[[start_s,end_s]],
"verdict":"use|use_with_trim|retake", "trim":"which seconds to keep, or empty", "summary":"..."}}
'major' = a viewer notices it at normal speed. 'critical' = breaks the shot.
clean_ranges = time ranges with no major/critical defect.
"""

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
f = client.files.upload(file=a.video)
while f.state.name == "PROCESSING":
    time.sleep(3)
    f = client.files.get(name=f.name)
if f.state.name != "ACTIVE":
    sys.exit(f"upload failed: {f.state.name}")

parts = [types.Part(file_data=types.FileData(file_uri=f.uri, mime_type=f.mime_type),
                    video_metadata=types.VideoMetadata(fps=a.fps))]
for r in a.refs:
    parts.append(types.Part.from_bytes(data=Path(r).read_bytes(), mime_type="image/png"))
parts.append(types.Part.from_text(text=PROMPT.format(intent=a.intent)))

resp = client.models.generate_content(
    model=a.model, contents=[types.Content(role="user", parts=parts)],
    config=types.GenerateContentConfig(response_mime_type="application/json", temperature=0.2))
out = Path(a.video).with_name(Path(a.video).stem + "_gemini.json")
out.write_text(resp.text, encoding="utf-8")
print(resp.text)
client.files.delete(name=f.name)
