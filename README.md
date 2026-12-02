# Last Call — an AI-animation test run

> [!IMPORTANT]
> **This is a first trial run. Do not expect a polished film.** It was the first attempt to run the full
> workflow end to end, with a small budget of 1,023 credits. Most shots got only 1 or 2 paid takes. The first full cost plan assumed
> 4 takes per scene, and the budget was too small for that plan. The film has known continuity errors (listed under [Results](#results)).
> It also has rough cuts where shots were trimmed to remove defects, and 2 scenes are missing.
> The purpose was to test the process, the tools and the cost, not to make a finished short.

**Watch the film:** <https://az9713.github.io/ai-animation-test-run/> (click the picture to play it).

[![Last Call — click to watch](media/poster.jpg)](https://az9713.github.io/ai-animation-test-run/)

"Last Call" is an 87-second animated short with a stylized 3D look. Theo, 15, gets to the airport for his
grandmother's 80th birthday. Then he finds that his passport is at home across town. A taxi chase, a fall
from the sky, a rooftop chase by circus acrobats, a ride on a giant octopus parade balloon and a parachute
rescue get him home and back. At check-in, the agent asks for his parrot's passport.

The film is a test of one question: can AI agents make a short animated film from start to finish, under a
hard credit budget, with no hallucinated artifacts? Examples of such artifacts are a character that changes
between shots and objects that pass through each other.

## The reference workflow

The project adapts the Higgsfield **"Passport Rush"** production workflow to a new story and a new cast:

- Blog: [Making Passport Rush: The Complete Workflow and Prompt Library](https://higgsfield.ai/@higgsfield.studio/blogs/making-passport-rush-the-complete-workflow-and-prompt-library) (Higgsfield).
- Video: <https://www.youtube.com/watch?v=qqX2U9uk4Pg>.

"Last Call" keeps the reference workflow's structure, gags, shot plans and prompt locks (tyre lock, weapon
lock, scale lock, blow-off lock). It changes the cast, the props that identify the cast, and the dialogue. It
adds one new lock, the orientation lock for the balloon. The workflow has 4 stages:
1. Make the character and prop design sheets as images.
2. Block the hard shots as rough 3D previs (here: headless Blender).
3. Generate each scene as video, with the design sheets as image references.
4. Edit, add sound and music, and grade.

The full adaptation is in the [prompt library](https://az9713.github.io/ai-animation-test-run/last-call-prompt-library.html).

## Who did what

| Agent | Role | Input | Output |
|---|---|---|---|
| **Claude** (Claude Code, Opus) | Director and editor. It wrote the story adaptation and all prompts. It called Higgsfield, checked frames, picked takes, wrote the cut list and built the film with ffmpeg. It ran Gemini and Codex and decided which of their findings were real. | The user's goal and budget, the reference workflow, the reviewers' reports | Prompts, `assemble.py`, the final MP4, all HTML pages |
| **Higgsfield** (MCP server) | The generator. SOUL and Seedream made the design sheets and stills. MAGI-2 (`magi_2`, 1080p, 2.5 credits per second) made every video shot. ElevenLabs Music (on Higgsfield) made the score. | Prompts and up to 10 reference images per shot | Images, MP4 takes, the MP3 score |
| **Gemini** (`gemini-3.1-pro-preview`, through `judge_gemini.py`) | Video judge. It watches a whole clip or the whole film at 6 fps, with the design sheets as references. It reports defects with times, an entertainment score and a verdict. | MP4 file, scene intent, reference PNGs | `*_gemini.json` |
| **Codex** (Codex CLI, `codex exec -s read-only`) | Adversarial still-frame reviewer. It reads contact sheets of the film (25 frames per sheet), with the design sheets. It checks each claim from Gemini and then searches for other defects. | Contact-sheet PNGs, design refs, a prompt on stdin | A text report with a verdict (`qa_receipts/codex_*.txt`) |

## How they communicate

The agents do not talk to each other directly. Claude is the hub. All data moves as files on disk or as
MCP tool calls.

```mermaid
flowchart LR
  U[User: goal + credit budget] --> C[Claude Code]
  C -- "MCP: estimate_video_cost, generate_video, jobs_wait" --> H[Higgsfield]
  H -- "job result URLs" --> C
  C -- "download MP4 / PNG to assets/" --> D[(Project folder)]
  D -- "ffmpeg: trims, contact sheets" --> C
  C -- "python judge_gemini.py clip.mp4 ..." --> G[Gemini API]
  G -- "clip_gemini.json" --> D
  C -- "codex exec -i sheet.png ... < prompt.txt" --> X[Codex CLI]
  X -- "report text" --> D
  C -- "edit cut list, python assemble.py" --> F[last_call.mp4]
```

The loop for each shot:
1. Claude writes a prompt and attaches the design sheets as references.
2. Claude gets a cost quote from Higgsfield, then submits the job and waits for it.
3. Claude downloads the take. Then it makes a contact sheet with ffmpeg and looks at the frames.
4. Gemini judges the take. Later, Codex reviews contact sheets of the whole film.
5. Claude checks every reported defect against the frames. Some reports are false positives; for example, Gemini timed some defects after the end of the film. For each real defect, Claude chooses the lowest-cost fix: first a trim or a crop, which costs 0 credits; then a short insert or a retake of one shot, which costs credits.
6. Claude edits the cut list in `assemble.py` and builds the film again. Then the review starts again.

The Codex CLI ran on a ChatGPT subscription login, not on the API.

## Models and cost

All paid generation ran on Higgsfield, which bills in credits.

| Use | Model (Higgsfield ID) | Price |
|---|---|---|
| Character, prop and location design sheets (66 images) | SOUL 2.0 (`soul_v2`), 2k | 0.12 credits per image |
| Image edits and stills (text fixes, composites, reference stills) | Seedream 5.0 Pro (`seedream_v5_pro`) | 2.5 credits per edit |
| Every video shot, with dialogue and sound effects generated in the same pass | MAGI-2 (`magi_2`), 1080p, 25 fps | 2.5 credits per second |
| Music score (130 s instrumental) | ElevenLabs Music v2.5 (`elevenlabs_music_v2_5`) | 18.9 credits |
| 1 re-voiced dialogue line | `seed_audio` voice clone | 0.5–0.6 credits per line |

Seedance 2.5 was in the reference workflow, but this project did not use it. MAGI-2 cost less per second at 1080p (2.5 against 16 credits).

**Higgsfield credits spent:**

| Phase | Credits |
|---|---|
| Design images before the pilot | 23.64 |
| MAGI-2 pilot (8 test shots) and a landing fix | 300 |
| Production under the 700-credit cap (images, all scenes, retakes, music, voice) | 699.82 |
| **Total** | **1,023.46** |

The total is about **$54–57** at Higgsfield's top-up prices: $210.53 per 4,000 credits, or $55.56 per 1,000 credits.
This is an estimate, because the price paid per credit on the subscription plan was not recorded.
Refused MAGI-2 jobs (14 Scene 7 jobs blocked as `nsfw`) were refunded and cost 0.
The footage that is in the final film cost about 315 credits; the rest went to tests, failed takes and retakes.
The [development journey](DEVELOPMENT-JOURNEY.md#82-credit-ledger) has the line-by-line ledger.

**Other tools (not billed in credits):**
- Gemini `gemini-3.1-pro-preview` (Google AI API): 43 single-take reviews and 19 full-film reviews. These calls stopped when the project's monthly API spending cap was reached. The amount spent is not recorded.
- Codex CLI: it ran on a ChatGPT subscription login, so there was no per-call API charge.
- Claude Code (Opus) orchestrated the work. Its cost is not included here.
- Free local tools: Blender 5.3 (headless previs), ffmpeg (edit, contact sheets, loudness), faster-whisper (checks that each dialogue line can be heard).

## Results

- **Film:** 87.1 s, 1920×1080, 25 fps, 18 parts. Loudness is −17.3 LUFS integrated (the target was −16). Scenes 9 and 11 and a parrot close-up were cut, because every take had a visible pop, morph or scale error (see the comments in `assemble.py`).
- **Budget:** the final production ran under a 700-credit cap. 699.82 credits were spent, and 0.18 were left. Refunded failures (MAGI-2 `nsfw` blocks on Scene 7) cost 0.
- **QA:** Gemini made 19 full-film runs. Its verdicts are not deterministic: two runs on the same file gave "use, 0 defects" and "retake, 4 defects". Codex made 3 clean passes, and all 3 gave the verdict CLEAN. Codex also made 4 adversarial passes. Each of them found 1 new prop change across a cut, and 2 of these were fixed. See the [QA review summary](https://az9713.github.io/ai-animation-test-run/qa_review_summary.html).
- **Known defects that are not fixed (no credits left):**
  - The red troupe hold juggling clubs in Scene 5 (46–47 s), but they have empty hands in Scene 7 (54.8 s).
  - Theo's backpack is on his back in Scene 1, but on his front when the Scene 2 search starts.

## Pages

| Page | What it shows |
|---|---|
| [Film](https://az9713.github.io/ai-animation-test-run/) | The final film. Click the poster to play it. |
| [QA review summary](https://az9713.github.io/ai-animation-test-run/qa_review_summary.html) | 2 tabs: Gemini runs and Codex passes, with findings and fixes. |
| [Prompt library](https://az9713.github.io/ai-animation-test-run/last-call-prompt-library.html) | Story, cast, workflow rules, asset prompts, previs specs, scene prompts, budget. |
| [Take review](https://az9713.github.io/ai-animation-test-run/review.html) | Generated design sheets and takes, with the picks. The media on this page is compressed: video at 720p, images as JPEG. |

## Repository contents

| Path | Content |
|---|---|
| `media/last_call.mp4` | The final film, compressed for the web (H.264 CRF 27, 24 MB; the master file is 83 MB). |
| `media/poster.jpg` | A frame at 66 s, used as the poster. |
| `assemble.py` | The cut list and the build: trims, crops, push-in, ducked music, loudness normalization. |
| `judge_gemini.py` | The Gemini judge script. |
| `qa_receipts/` | The raw Gemini JSON results and the Codex reports. |
| `assets/` | Only the media that `review.html` shows, compressed. |
| `DEVELOPMENT-JOURNEY.md` | The full build record: decisions, failures, costs, verification. |

To build the film again, you need the full-size takes in `assets/`. They are not in this repository, because they total about 1.4 GB. You also need ffmpeg. Then run `python assemble.py`.

## Development journey

[DEVELOPMENT-JOURNEY.md](DEVELOPMENT-JOURNEY.md) records the whole project. It includes each failure with its error text, the false positives from the reviewers, the budget ledger, and the work that is not finished.
