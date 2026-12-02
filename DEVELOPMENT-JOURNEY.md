# Development Journey — "Last Call", an 87-second AI-animated short made by Claude Code with Higgsfield, Gemini and Codex

**Dates:** 2026-11-30 18:11 to 2026-12-02 (local time, UTC−8), 9 Claude Code sessions.
**Deliverable:** `last_call_final_v2.mp4` — 87.101 s, 1920×1080, 25 fps, H.264 video, AAC audio, 18 parts, built by `python assemble.py`.
**Repository:** https://github.com/az9713/ai-animation-test-run
**First brief (session 1, verbatim):** "Read all the sources in cwd. the goal is to adapt the workflow to a similar story with a slightly different cast."
**Final brief (session 9, `/goal`, verbatim):** "complete the animation without user's further intervention. go with your own recommendations. strictly follow the budget constraint. spin another agent (Codex or Gemini) to verify each step for quality, consistency and laws of physics. success is defined by delivering an ai animation that is entertaining and free of any hallucinated artifacts such as charater inconsistency and objects clipping into each other, for example."
**Reference workflow:** Higgsfield's blog post "Making Passport Rush: The Complete Workflow and Prompt Library" (https://higgsfield.ai/@higgsfield.studio/blogs/making-passport-rush-the-complete-workflow-and-prompt-library) and its video breakdown (https://www.youtube.com/watch?v=qqX2U9uk4Pg). "Last Call" is an adaptation of that workflow with a new cast.

### How this document was made

A Claude subagent wrote this document at the end of session 9. It did not take part in the work. Every section is therefore a reconstruction. The evidence is:

- the 9 session transcripts (JSONL files, 1.6 MB to 54 MB);
- 8 terminal exports of sessions 1–8 (there is no export of session 9);
- `HANDOFF.md`, the running resume file;
- `assemble.py`, `judge_gemini.py`, `qa_receipts/`, `qa_review_summary.html` and `last-call-prompt-library.html`.

Times are local (UTC−8). The transcripts store UTC, so each time here was converted. Paths are project-relative or start with `~`. Where a verbatim error string contained a local user path, this document quotes the error text and removes the path.

---

## 1. The brief — adapt a published AI-film workflow, then finish the film inside a fixed budget

### 1.1 What the user asked, and how it grew

The project folder held three sources. They were a saved copy of the Higgsfield "Passport Rush" blog post, a saved guide "The ONLY Guide to Motion Graphics With Fable 5.2 + Higgsfield", and `transcript.txt`. The head of `transcript.txt` names the two source URLs above.

The first prompt asked only for an adaptation of the workflow to "a similar story with a slightly different cast". Claude asked three questions. The user picked the option marked "(Recommended)" each time:

| Question | Answer (verbatim) |
|---|---|
| Who is the new cast? | "You propose a full swap (Recommended)" |
| What to produce? | "Prompt library doc only (Recommended)" |
| How much of the story? | "All 12 scenes (Recommended)" |

So the first deliverable was a document, not a film. It cost 0 credits. The scope then grew one user message at a time:

1. "give a cost quote. the overall cost estimate from first image to the final video."
2. "i have higgsfield subscription. explore if we can use magi-2 model"
3. "OK. use MAGI-2+Seedance edit. If we can only MAGI-2, do so and skip Seedance totally, if possible."
4. "can we use blender to create the scences with block figures without lighting, textures, before we use the video models like MAGI-2."
5. "Build the previs and the key frames."
6. Sessions 2–8: image generation, a video pilot, then production, one approved phase at a time.
7. "approve 700 plan. we must finish the project within this budget."
8. Session 9: the `/goal` above, which asked Claude to finish without the user.

The terminal exports record 10 answers to multiple-choice questions across sessions 1–8. In all 10, the user picked the option that Claude had marked "(Recommended)".

### 1.2 The story

The logline, from section 1 of `last-call-prompt-library.html`: "Theo, 15, gets to the airport for his grandmother's 80th birthday and finds that his passport is at home across town." Then come a taxi chase, a fall into a circus wedding and a rooftop chase. A ride on a giant octopus parade balloon and a parachute rescue follow. At check-in, the agent asks for his parrot's passport.

The adaptation keeps the source structure, gags and shot plans. Only the cast, their identifying props and the dialogue change. This kept the source's tested prompt "locks" valid (tyre, weapon, scale, blow-off and others). One lock was new and untested: an ORIENTATION LOCK for the balloon.

| Source slot (Passport Rush) | Last Call |
|---|---|
| Teen girl, copper hair, blue hoodie | Theo, 15: black curls, round tortoiseshell glasses, mustard-yellow raincoat, red bandana, green high-tops |
| Little brother on the phone | Grandma Ines, 80, silver-lilac bob, apron with a Captain Okto print |
| Black cat in a carrier | Pistachio, a green parrot with a yellow crest, in a domed brass cage |
| Tired female check-in agent | Tall older male agent, silver moustache, half-moon glasses |
| Motorcycle cops Gordo and Flaco | Traffic wardens Tondo (short, round, sidecar motorcycle) and Longo (tall, thin) |
| Old man in a cream taxi | Dolores, old woman in a headscarf over curlers, roofless orange taxi, plate "404" |
| Red ninjas, groom and bride | The Volanti circus troupe: red acrobats, black-suited groom, white-suited bride |
| Parade balloon "Muchacho" | Captain Okto, a coral octopus balloon with a captain's hat |
| Priest at a second wedding | A registrar at a vow renewal |

### 1.3 Every point where the user acted

| Session | User action (verbatim where quoted) |
|---|---|
| 1 | Three intake answers (table above). "add MAGI-2 section". The MAGI-2-only decision. Asked for Blender previs. |
| 2 | Approved all 8 previs clips: "OK for each of the 8 scenes." Picked Okto facing right (option A). "OK go ahead with A1. then the other cast". Chose "B" (reword the style). "i like A1b_v2.png" |
| 3 | "approve" (cast batch). Accepted Claude's picks, the rerun and the split test. "use your picks, remove strokes". Approved 3 Seedream edits. "Keep suckers, fix text". |
| 4 | "yes, approved; change the prompt text to match the poles". "explain your recommendations. i don't have the context". "approve." |
| 5 | "there are approvals after approvals…". Approved "Whole pilot, 250 cap". "your response is too verbose. briefly" (twice). "Ok generate shot 2 again". "accept the forward landing". "go with A3 v3 and Scene 3 base_v1" |
| 6 | "how much top up to finish the project". "devise a plan to complete the projet with 700 remaining credits." "approve 700 plan. we must finish the project within this budget." |
| 7 | "can you come up with a way to present the videos or images that i need to look ?" "keep 212 and use all your picks/recommendations." |
| 8 | "a, then b if it fails" (Scene 7 options). |
| 9 | `/goal …`. "what is the status" (several times). "where is the "receipt" for the Gemini audit". `/goal clear`. "create html with two tabs to summarize gemini and codex reviews." "did you use api or subscription for the codex review". The request for the README, this document and the GitHub publication. |

The transcripts record no login step. The Higgsfield connector, the Gemini key and the Codex login already existed.

### 1.4 Invisible constraints

The reader cannot see these, but they shaped every output:

- **House writing style.** The user's global rules require ASD-STE100 Simplified Technical English, plain language and precise (never rhetorical) phrasing in every reply.
- **Standing agent rules.** Questions are read-only. Never kill a process by name. Finish the task or name the part left out. Find a path before reading it. Make the smallest change that works.
- **Dark-mode HTML.** Every generated HTML page uses the user's dark palette (`#0f172a` background, `#fb923c` / `#2dd4bf` accents).
- **Two project memory files**, written in session 5: `approval-budgets.md` (one approval per phase, with a credit cap) and `brief-reports.md` (short reports with one ledger line).
- **A "coach" hook.** It printed a warning when a session passed about 150k context tokens, and told Claude to hand off and `/clear`. The warnings in the transcripts range from ~150k to ~269k tokens.
- **The Impeccable stop hook** in session 1, which flagged design findings on the HTML page.
- **The `/goal` Stop hook** in session 9. It evaluated the success sentence each time Claude tried to stop (see section 4).

---

## 2. Setup and session structure

### 2.1 Environment at minute zero

- The folder was not a git repository. Nothing was committed during the 9 sessions.
- Higgsfield: Plus plan, balance 1,045.9 credits. Two Higgsfield connectors were present: "Higgsfield AI" (read-only) and "higgsfield mcp" (generation). All generation used the second one.
- Blender 5.3 was installed at `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`. The Higgsfield Blender bridge was not connected (`get_host_status`), so Blender ran headless from Python scripts.
- ffmpeg and ffprobe were not on PATH at first. Session 5 used the `imageio_ffmpeg` binary and OpenCV. Later sessions used ffmpeg at `~/AppData/Local/Microsoft/WinGet/Links/ffmpeg.exe`.
- Python 3.13 with OpenCV (`cv2`), `faster-whisper` and `google-genai` was available.
- Codex CLI 0.160.1 was installed at `~/AppData/Roaming/npm/codex.cmd`. It was not used until session 9.

### 2.2 The nine sessions

Each session after the first started with `/clear` and then `@HANDOFF.md`, usually followed by "continue". The `handoff-after-clear` skill wrote the first version of `HANDOFF.md` at the end of session 1. Each later session appended to it. Note: `HANDOFF.md` calls session 9 "SESSION 4"; this document numbers by transcript.

| # | Local start | Transcript | Export | What happened |
|---|---|---|---|---|
| 1 | 11-30 18:11 | `4c98db40…` | cc1 | Read sources. Wrote the prompt library HTML. Cost quote. MAGI-2 research and decision. Blender previs (3 subagents). Handoff. |
| 2 | 12-01 04:09 | `5c4682eb…` | cc2 | First paid images: Theo (A1) on SOUL 2.0. Style failure (2D drawings), reworded to 3D. User picked `A1b_v2.png`. |
| 3 | 12-01 07:05 | `c7747671…` | cc3 | Cast batch (44 images), picks, rerun of 4 failed designs, pencil strokes removed. Three Seedream edits (7.5). |
| 4 | 12-01 08:32 | `1314093c…` | cc5 | Scene 3 inputs. Serpentine road plate fixed. |
| 5 | 12-01 12:16 | `738a47ae…` | cc6 | Approval rule changed to one cap per phase. MAGI-2 pilot (A3 + Scene 3). Landing fix failed. Picks. |
| 6 | 12-01 15:30 | `4d6f439d…` | cc7 | Top-up question. The 700-credit plan. Approved. |
| 7 | 12-01 15:51 | `1d25edd8…` | cc8 | Scene 4 part 1. Images phase. `review.html` built for the user's picks. S8 and S4p23 submitted. |
| 8 | 12-01 17:57 | `7034be27…` | cc9 | Production: first takes of all scenes. Scene 7 blocked by the content filter. |
| 9 | 12-01 19:29 | `50e6f96b…` | none | `/goal`: autonomous finish, retakes, edit, Gemini and Codex QA. Ran into 12-02. |

The export files are named cc1–cc3 and cc5–cc9. There is no cc4; the numbering skips 4, and no session is missing. The exports are cumulative terminal scrollback, so later files repeat earlier content.

### 2.3 What was reused instead of re-derived

- `HANDOFF.md` carried every job ID, pick, price and ledger line between sessions.
- Per-folder `jobs.json` files recorded every Higgsfield job ID next to its downloaded file.
- The `blender-headless` skill gave the Blender script pattern. The `superpowers:brainstorming` skill shaped the first intake questions.
- A small contact-sheet script (`sheet.py`, OpenCV, 4 columns with time labels) was reused for every take. It lived in a session scratchpad and is gone. The same job later used ffmpeg's `tile` filter.
- The Gemini key came from an existing local `.env` file of another skill. No new key was made.

---

## 3. Design decisions

### 3.1 Full cast swap, same structure

Options: a light reskin, a full cast swap, or a new story. The full swap won because it keeps the source's shot plans and locks valid. A new story would have discarded the tested prompts. A light reskin would not satisfy "a slightly different cast" in a useful way.

### 3.2 The prompt library first, at 0 credits

The first deliverable was `last-call-prompt-library.html`, about 165–180 KB. It has 9 sections: story and beat map, cast map, workflow (14 rules), asset prompts A1–A15 and previs specs. Then come scene prompts 1–12, edit/post/budget, a MAGI-2 section and gaps. An advisor review in session 1 found missing inputs and dropped source sections (QUALITY, LOCATION MAP, MICRO-ACTING and others). Claude restored them before delivery.

### 3.3 Video model: MAGI-2 only, no Seedance

Prices quoted by Higgsfield on 2026-11-30:

| Model | Setting | Credits |
|---|---|---|
| SOUL 2.0 (`soul_v2`) | 1 image, 2k | 0.12 (the quote tool rounds it up to 1) |
| Seedream 5.0 Pro (`seedream_v5_pro`) | 1 edit | 2.5 |
| Seedance 2.5 | 480p / 720p / 1080p | 3 / 7 / 16 per second |
| MAGI-2 (`magi_2`) | 1080p only | 2.5 per second |

MAGI-2 at 1080p cost 2.5 credits per second against 16 for Seedance 2.5 at 1080p, a ratio of 6.4. MAGI-2 also had no draft mode, so every attempt was already a final-resolution take.

The first whole-film estimate (Seedance only) was 9,031 / 17,536 / 32,377 credits for lean / typical / heavy cases. MAGI-2 only gave 4,261 / 9,802 / 19,219 credits (about $224 / $516 / $1,012 at the $210.53 per 4,000-credit top-up price).

The rejected option was "MAGI-2 + Seedance edit". Only the Scene 12 background pass needed Seedance's `video_edit` mode. Claude removed that need: the MAGI-2 Scene 12 prompt puts the five background people into the take itself. The user's rule was "If we can only MAGI-2, do so and skip Seedance totally". The page has a banner for this decision instead of rewritten headings, to keep the edit small.

MAGI-2 settings used for every take: 1080p and `enhance_prompt: false`, so Higgsfield does not rewrite the LOCK lines. The limits are 10 image references and 5 video references (30 s total). Scene 6 used 11 images, so the snail and rocket balloons went onto one sheet.

### 3.4 Blender previs with flat-colour blocks

The user asked for block-figure scenes before video generation. Claude used headless Blender (`blender.exe -b -P previs/<script>.py`) with the Workbench engine: flat colour, no lights, no textures. Each character is one shape in its costume colour (Theo yellow, Okto pink, Tondo dark green, Longo light green). This colour rule comes from the source: the bride and groom were not consistent until their stand-ins were white and black.

Session 1 built 8 previs clips (24 fps, 1280×720) in `previs/out/`. Three builder subagents made Scenes 3/7, 4/10 and 5/6 plus the construction-site layout. The main session made Scene 8. The shared library `previs/previs_lib.py` needed a fix for Blender 5 layered actions in `linear()`.

The previs key frames were for review only, not MAGI-2 references. The source's workflow rule 11 says that Seedance once drew a storyboard sketch into a shot. Two exceptions were allowed: the Scene 8 placement drawing and the construction-site layout.

**Result:** the pilot showed "no visible gain" from the previs in Scene 3. In previs take v3 of 4, MAGI-2 copied the previs camera onto the wrong rear wheel. It ignored the line "Where the words and @Video 1 disagree, the words win." Previs uploads were still attached as references for Scenes 5, 6, 7 and 8. Scene 7 dropped its previs from v5 on.

### 3.5 Image style: from 2D drawings to plain 3D

The first four SOUL images of Theo came out as 2D marker drawings on paper, not "stylized 3D with pencil strokes". The user chose option B, reword the style. The new prompt started "3D CG animated-feature film character render, volumetric shading…" and added "Rendered as a 3D CG model, not a drawing and not on paper". All four of batch 2 were 3D. The user picked `assets/A1/A1b_v2.png`.

A later split test (8 images with the pencil-stroke sentence, 8 without) showed that the images without strokes looked cleaner. The user chose "remove strokes" for all SOUL prompts.

### 3.6 Approvals and budget: from per-batch to one hard cap

Three approval models were used, in this order:

1. **Per batch** (sessions 2–4). The user said in session 5: "there are approvals after approvals. please streamline this process. i am losing count what i am approving".
2. **One cap per phase** (session 5). Inside the cap, generate without asking. Stop only for a creative pick, a stop-rule failure, or a batch that would pass the cap. Each report ends with one ledger line. The MAGI-2 pilot cap was 250.
3. **One cap for the whole project** (session 6): "approve 700 plan. we must finish the project within this budget." From balance 722.26, the hard stop was at about 22.26. No top-up.

The rejected alternatives in session 6 were top-ups. Claude quoted the 1,000-credit pack ($55.56) for 4 takes per scene (about 1,397.5 credits to finish) and a "mixed" plan of about 912.5 credits. The user asked for a plan inside 700 instead. The 700 plan made four cuts:

| Cut | Replacement | Saved (credits) |
|---|---|---|
| A2 windswept video reference | A frame or a Seedream still | ~25 |
| A13 registrar video reference | Two stills (dressed, swimsuit) | ~42 |
| Scene 1 rough take for its 3 reference frames | Stills (made later as 3 Seedream edits, 7.5) | 37.5 |
| 4 takes per scene | 1 take per simple scene, 2 per hard scene (6, 7, 10) | — |

Plan: images ~35, simple scenes 207.5, hard scenes 180, retake reserve 277.5, total 700.

### 3.7 Accept the forward landing

In Scene 3, Longo must land facing backward in the sidecar (the LANDING LOCK). All 8 pilot takes had him face forward. A 60-credit fix round with screen-LEFT/RIGHT wording gave 0 of 4. The rejected options were a still of Longo seated backward as a new reference, or more rewording. The user said "accept the forward landing". Lesson recorded: words do not fix MAGI-2 spatial orientation; 12 of 12 takes ignored it.

### 3.8 Verification architecture under `/goal`

The `/goal` asked for "another agent (Codex or Gemini) to verify each step". Claude built three layers:

1. **Gemini as a video judge.** `judge_gemini.py` uploads the MP4 through the Gemini Files API at 6 fps. It adds small character reference PNGs from `assets/refs_small/`. It asks for JSON with defects, verdict and clean ranges. Model: `gemini-3.1-pro-preview`, temperature 0.2.
2. **Codex as a contact-sheet reviewer.** Added after Gemini hit its spend cap. `codex exec --skip-git-repo-check -s read-only -i <sheets and refs> < prompt.txt`.
3. **Claude's own frame checks** as the tie-breaker. Claude extracted frames at each claimed time and accepted or refuted each item.

Most paid retakes in session 9 ran in their own subagent. The brief for each allowed exactly one generation call plus a Gemini check. The main thread made 5 paid calls itself: Scene 7 v7a, v7b and v8, the backpack insert, and the music. This kept the main context smaller and made each spend traceable to one job.

### 3.9 Fix by cutting first, regenerate second

Free fixes (a trim or a crop in `assemble.py`) were tried before paid retakes. The source guide says the same: "Fix the cut you have; do not restart." This rule decided the final shape of the film (see section 4).

### 3.10 What was deliberately not built

- No Seedance generation at all.
- No A2 and no A13 reference videos (cut by the 700 plan).
- No colour grade and no separate sound-effects pass. The edit adds only a music bed, ducking and one loudness normalisation.
- No After Effects or Premiere work. The Higgsfield bridge tools for them were available but not used.
- Scenes 9 and 11 were generated and then cut (see 3.11).

### 3.11 Scenes dropped from the film

`assemble.py` keeps the dropped parts as comments with the reason:

| Dropped part | Comment in `assemble.py` (verbatim) | Credits spent on it |
|---|---|---|
| Scene 9, all takes | "dropped: robe->swimsuit change behind tentacles reads as a pop in every take" | 37.5 (t1, t2, t3) |
| Scene 11 shot 1 | "dropped: forced-perspective passport reads as a scale error" | 30 + 2.5 still |
| Scene 11 shot 2 | "dropped: curl crosses the glasses rim; painterly room flagged as style jump" | 25 (t1, t2) |
| Scene 12 parrot close-up | "dropped: one-frame head/feather snap flagged as morph" | 30 (t1, t2, t3) |

Story cost: with Scenes 9 and 11 gone, the film never shows the vow renewal or Theo finding the passport at home. It goes from the parachute rescue to the check-in. In Scene 12, the cage is cropped out (`crop=1100:619:130:80`), so the parrot gag is only the spoken line.

---

## 4. The core problem — proving "free of hallucinated artifacts" with a fixed budget and two judges that do not converge

### 4.1 The state when `/goal` started

Session 9 started at plan spend 404.82 / 700. Every scene had a usable take except Scene 7, which the content filter blocked. The user then wrote the `/goal`. Its success test had two parts: "entertaining" and "free of any hallucinated artifacts such as charater inconsistency and objects clipping into each other". The first part is a judgement. The second part is a universal negative: one remaining defect fails it.

### 4.2 The first deliverable was rejected

The first full deliverable was `last_call_final_v2.mp4`, 115.27 s, 17 parts, at plan spend 533.72. Two parallel Gemini reviews gave 7/10 and 6/10, "intent met", 0 critical. Each listed different ~1 s "major" items. At 21:33 the Stop hook rejected the stop. It quoted Claude's own list of four remaining defects.

From then on, the remaining 166.28 credits and the free edits went into fixes. Most fixes removed footage:

| Build | Length (s) | Parts | Plan spend | What changed |
|---|---|---|---|---|
| First cut | 123.1 | — | 501.22 | All picks assembled |
| First deliverable | 115.27 | 17 | 533.72 | Hand trims, S10 last shot, S11 retake |
| After fix round | 115.84 | 20 | 628.72 | Bridge shot, S10 catch, S12 parrot insert |
| QA trims | 112.68 | — | 628.72 | Repeated agent line cut, S12 crop |
| | 98.41 | 18 | 671.22 | S9 and S11 shot 1 dropped |
| | 90.16 | 16 | 671.72 | S11 hug shot and parrot insert dropped |
| | 87.04 | — | 689.22 | S2 search retake, S7 starts at 1.3 s |
| | 86.02 | 17 | 689.82 | S5 flip shot cut; parrot line re-voiced |
| | 83.92 | — | 689.82 | S7 starts at 3.4 s (clubs) |
| **Final** | **87.101** | **18** | **699.82** | Backpack insert added; S2 close-up cropped to the face |

Gemini also reviewed builds of 121.14, 120.70, 110.78, 90.55 and 89.08 s that are not in this table.

### 4.3 Judge 1: Gemini does not converge

`judge_gemini.py` gave 43 per-take reviews (`assets/scene*/*_gemini.json`) and 19 full-film reviews (runs B–T, in `qa_receipts/`).

- **Every one of the first 12 picks got "retake".** Claude's frame checks refuted several: Scene 8 "flies backwards" was wrong per the contact sheet. The Scene 12 crest pop is the intended gag.
- **A wrong reference caused a false failure.** The judge used A15 (the Okto plush) as the Okto reference. It reported an identity failure on Scene 8. The correct reference was `refs_small/a11.png` (the balloon).
- **Verdicts change on the same file.** Runs S and T reviewed the same 86.02 s build (video MD5 identical). Run S: "use", 7/10, 0 defects. Run T: "retake", 7/10, 4 defects, two of them "critical".
- **Some defects lie past the end of the film.** Run T listed parachutes at 106.167–107.0 s on an 86 s build. Runs O, Q and R did the same.
- **Earlier refuted items came back.** Run K re-raised the S1 phone-face morph and other items that frame checks had refuted.

Claude frame-checked the three in-range items of run T on the final file. The phone: Theo lowers it and pockets it (scene card BEAT 4). The papers at ~28 s: Longo and his clipboard fly off the hood on arcs. The couple at ~41 s: they appear on the next roof after a hard cut at 3.04 s. All three were refuted.

Rule learned: **a non-deterministic judge can find defects, but it cannot certify their absence.**

### 4.4 Judge 2: Codex verdicts depend on the prompt

After the Gemini spend cap, Codex reviewed contact sheets of the film.

- Three "clean" passes on the 86.02 s build all said "VERDICT: CLEAN". They ran at 4 fps (22 sheets, entertainment 8/10) and at 8 fps (43 sheets, 2 batches). The third ran at every frame (2,142 frames, 86 sheets of 25, 4 batches).
- Four "adversarial" passes then ran on the same build and its successors. The prompt (`qa_receipts/codex_adversarial_prompt.txt`) says "Your job is to FIND defects, not to approve" and lists Gemini's earlier claims to check. All four returned "VERDICT: DEFECTS".

| Pass | Build | New real finding | Fix | Cost |
|---|---|---|---|---|
| 1 | 86.02 s | Bride's club (S7) becomes a bouquet (S10) in the same hand; groom's club gone in S10 | S7 starts at 3.4 s (bounce shot only) | 0 |
| 2 | 83.92 s | Theo's backpack worn to ~26.8 s, gone from 30.6 s with no cause shown | 4 s insert: the backpack falls toward the city | 10 |
| 3 | 87.10 s | Backpack on Theo's front (search) then on his back (close-up) at 21.0 s | Close-up cropped to the face, `crop=1024:576:448:0` | 0 |
| 4 | 87.10 s | Red troupe hold clubs in S5 (46–47 s), empty hands on the balloon in S7 (54.8 s) | None: 0.18 credits left | — |

Pass 1 also claimed two items that the scene cards refute. The parachute lines meet the couple's shoulders with no harness: the PARACHUTE RULE requires that. One red acrobat is much bigger: `prompt_v9` asks for the "LAST and BIGGEST" acrobat.

Each adversarial pass found one new prop change across a cut. Each of those changes was already in the film when the earlier passes ran. The three clean passes missed all four.

Rule learned: **a reviewer asked "is it clean?" approves; a reviewer told to find defects finds them. Use the adversarial prompt for any certification.**

### 4.5 The budget ends the search

The backpack insert (job `6e5b47bf-c534-4946-9f09-6aea7d2e7872`, 10 credits) took the plan to 699.82 / 700. Balance 22.44. No retake was possible after that. Pass 4's club item and the S1 → S2 backpack swap (back to front) stayed in the film.

### 4.6 The Stop hook loop

The `/goal` Stop hook rejected Claude's stops 39 times, from 21:33 on 12-01 to 05:09 on 12-02. 21 of those came in the 10 minutes from 04:59 to 05:09, after the budget ran out. Each of those 21 quoted the open Codex pass 4 items. Claude replied briefly each time and drafted local feedback about the loop (not sent). The user then ran `/goal clear`, between 05:09 and 05:32.

The success test could not pass under these conditions. The budget was spent. Each new review found a new item. Claude reported the two open items and stopped generating.

---

## 5. Tools, roles and data flow

### 5.1 Who did what

| Component | Role in this project |
|---|---|
| **Claude Code** | Orchestrator, prompt writer, editor and final judge. Wrote every prompt, picked takes, ran all scripts, edited `assemble.py`, kept `HANDOFF.md`, and refuted or accepted each QA item by frame checks. |
| **Higgsfield MCP** ("higgsfield mcp" connector) | All paid generation. SOUL 2.0 images, Seedream 5.0 Pro edits, MAGI-2 video with native dialogue audio, `elevenlabs_music_v2_5` music (130 s = 18.9 credits), `seed_audio` voice clone (0.5–0.6 credits). Also `estimate_*_cost`, `balance`, `transactions`, `jobs_wait`, `media_upload` / `media_confirm`, `get_preferences`. |
| **Gemini** (`gemini-3.1-pro-preview`) | Video judge through `judge_gemini.py`. 43 per-take and 19 full-film reviews, then stopped at the monthly spend cap. |
| **Codex CLI** 0.160.1 | Read-only reviewer of contact sheets and character references. 3 clean passes, 4 adversarial passes. Ran on the user's ChatGPT subscription (`auth_mode: chatgpt` in the Codex login file), not on the OpenAI API. |
| **Blender 5.3**, headless | Previs: 8 flat-colour block animations plus two layout stills. |
| **ffmpeg** | Trims, crops, push-in, concat, music ducking, loudness normalisation, contact sheets, scene-cut detection, MD5 identity checks. |
| **OpenCV** | Early contact sheets and frame differences. |
| **faster-whisper** | Checked that each dialogue line is heard. Session 5 used `base`. Session 9 used the cached `base.en`, `small`, `small.en` and `medium.en`, offline. |
| **Subagents** | Session 1: 3 previs builders. Session 9: 21 `Agent` calls — 19 paid retakes or audio fixes (one generation each), 1 QA check of the final cut, and the writer of this document. |
| **Advisor tool** | Consulted in several sessions. The one with a recorded effect is the session 1 review, which found missing inputs and dropped source sections in the prompt library. |
| **Hooks** | Coach context warnings, the Impeccable design stop hook (session 1), the `/goal` Stop hook (session 9). |

### 5.2 How the pieces hand data to each other

All hand-offs are files on disk. No tool talks to another tool directly; Claude moves the data.

```
last-call-prompt-library.html  +  assets/sceneNN/prompt_*.txt          (Claude writes)
        |
        v
Higgsfield MCP: estimate_video_cost -> quote_ref -> generate_video -> jobs_wait
   (image_references = SOUL/Seedream job IDs or uploads; video_references = A3 job or previs upload)
        |
        v  curl -s -o assets/sceneNN/<take>.mp4      + job ID into assets/sceneNN/jobs.json
        |
        +--> ffmpeg / OpenCV contact sheet  ------> Claude looks at frames
        +--> judge_gemini.py  -----------------> <take>_gemini.json (defects, verdict, clean ranges)
        +--> faster-whisper  ------------------> are the lines heard?
        |
        v
assemble.py CUT list (clip, in_s, out_s, extra filter)  -> python assemble.py -> last_call_final_v2.mp4
        |
        +--> judge_gemini.py on the whole film --> qa_receipts/run*_gemini.json
        +--> ffmpeg fps=5,scale=384:216,tile=5x5 sheets + assets/refs_small/*.png
                 -> codex exec -s read-only -i ... < prompt.txt -> qa_receipts/codex_*.txt
        |
        v
Claude frame-checks each claimed defect -> edits assemble.py (trim / crop) or briefs a retake subagent
```

### 5.3 Load-bearing files

- `assemble.py` — the edit. Each part is `(clip, in_s, out_s, extra_vf)`. Per part: trim, scale to 1920×1080, 25 fps, `-shortest`, libx264 CRF 18, AAC 192k. Then concat with `-c copy`. Then one audio pass: music at `volume=0.25` with a 1.5 s fade-in and a 3 s fade-out. A `sidechaincompress` ducks the music under the scene audio. One `loudnorm=I=-16:TP=-1.5:LRA=11` ends the chain.
- `judge_gemini.py` — the Gemini judge.
- `previs/previs_lib.py` and the scene scripts in `previs/`.
- `assets/*/jobs.json` — every job ID.
- `qa_receipts/` — all Gemini runs B–T and all Codex pass outputs.
- `qa_review_summary.html` — a two-tab page that summarises the Gemini and Codex reviews.
- `review.html` — the page that showed the user the takes to pick in sessions 7–8.

---

## 6. What went wrong, and the fixes

1. **Scene 7 blocked by the content filter, 14 times.** Every MAGI-2 job of the original gag (a sword swallower pokes the balloon) ended with status `nsfw` and the error "Something went wrong. Please try again, or change your input files or prompt." All 14 were refunded. Claude tested one suspect per round:
   - v2: weapon words softened (stab → poke, blade → sabre). Still `nsfw`.
   - A 4 s text-only run with no references passed (10 credits). So the sabre text alone was not the trigger.
   - v3: without the hole image 604. v4: words that a filter could read as sexual removed. Both `nsfw`.
   - The user chose "a, then b if it fails". v5: without image 602 and the previs. v6: a hat pin, no blade. Both `nsfw`.
   - v7a and v7b split the scene into two jobs. Both `nsfw`. The pin appears in both, so the poke/pin/hole concept was the likely trigger.
   - v8 replaced the gag: the biggest red acrobat cannonballs onto the dome, the rebound pops all ten off, and the valve cap pops. It passed (15). v9 changed it to a feet-first landing (15) and was used.

   Rule: **when a filter is opaque, change one input per round, and test the text alone once.**

2. **SOUL images were 2D drawings.** See 3.5. Other image faults: SOUL wrote "PASSORT" on the passport, and "domino mask" came out as domino-tile dots. Clubs looked like maces, and most images had a white sticker border. One image (271) was flagged with "Content was flagged by the safety system." Fixes: reworded prompts ("plain solid cloth eye mask … no dots", "bowling-pin shape", "Not a paper cut-out, no white sticker border") and Seedream edits.

3. **The serpentine road plate was wrong in all 4 takes.** The valley was on the right (the prompt asks for the left) and the road had guardrails, signs and a tunnel. Fix: a free left-right mirror of v4, then one Seedream cleanup edit (job `4c26de37-7e5a-48a3-8cba-a98e8a98b857`, 2.5).

4. **A batch call hung.** `generate_image_batch` "sent no response or progress for 2038s; aborting." The fault was in the MCP call, not in Higgsfield: all 6 jobs ran. Claude did not resubmit. It found the job IDs with `transactions` and `show_generations`.

5. **`show_generation_by_ids` for 12 videos** returned more than the output limit. Fix: show local files instead.

6. **The LANDING LOCK failed 12 of 12.** See 3.7.

7. **The Scene 1 agent was the wrong character.** The S1 card had no agent reference, so MAGI-2 drew a young woman in a pilot cap. Retake `s1_t2` added the A10 agent as `@Image 5` (37.5).

8. **The parrot changed design.** In all three Scene 12 takes, Pistachio changed from a realistic bird to the cartoon reference at about 4.8–5.0 s. Three close-up inserts followed (30). The third matched the Scene 1–2 bird, but a later review flagged a one-frame head snap. Final fix: crop the cage out of Scene 12 and drop the inserts.

9. **Clipping fixed by trims.** Longo's legs pass through the sidecar on landing in every Scene 3 take → `s3_base_v1` 0–3.67 s. An acrobat's leg crosses Theo's head at S5 4.0–5.0 s → that second removed. The bridge shot's dive overlaps the taxi panel at 2.1–2.4 s → cut at 1.55 s. The S10 catch blurs the grips → start at 2.4 s.

10. **The Gemini judge used the wrong Okto reference.** See 4.3.

11. **The ffmpeg push-in hung.** A `zoompan` filter on the near-still Scene 6 take wrote about 380 MB in 20 minutes. Claude stopped that task by its own task ID. Fix: `scale=w='trunc(1920*(1+0.12*t/6)/2)*2':h=-2:eval=frame,crop=1920:1080`.

12. **The final mix failed** with "returned non-zero exit status 4294967283". A video player had `last_call_final.mp4` open. Fix: write to `last_call_final_v2.mp4`. The old 123 s file stays as a stale copy for the user to delete.

13. **Loudness jumps.** A `loudnorm` per part gave jumps of up to 14 LU between parts. Fix: one `loudnorm` after the music mix. `-shortest` per part removed held frames at the joins.

14. **"parrot's" heard as "parent's".** Small Whisper models heard "parent's passport" in the punchline. A voice-clone line (0.5, job `ebc5a16a-fb80-4661-b8d1-50a91a235f6e`) was no better. A re-voiced line, "…And now, the passport for your parrot, please." (0.6, job `7d3c3365-e260-4722-9828-cf2f0d65e241`), was heard as "parrot" by all 4 local Whisper models. A Whisper `large-v3` download timed out (exit code 124); the cached models were used offline.

15. **Unknown music model.** A music request for "suno" failed: "Invalid request: unknown model "suno". Use models_explore(action:'list') to see available models." Fix: `elevenlabs_music_v2_5`.

16. **Gemini monthly spend cap.** Verbatim: "RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'Your project has exceeded its monthly spending cap. Please go to AI Studio at https://ai.studio/spend to manage your project spend cap. …'". This happened at 00:19 on 12-02, after run T. Fix: Codex and local Whisper took over.

17. **Codex ignored the prompt.** `codex exec … -i <images> "<prompt>"` printed "Reading prompt from stdin... No prompt provided via stdin." The `-i` flags consumed the positional prompt. Fix: pipe the prompt on stdin (`< prompt.txt`).

18. **Stale Gemini receipts.** The JSON files in the project root came from older builds; later runs had been written to a session scratchpad. Fix: copy all runs to `qa_receipts/`.

19. **Smaller errors**, each fixed on the next try:
    - A Read went over the token limit: "File content (25206 tokens) exceeds maximum allowed tokens (25000)." Fix: read in parts.
    - A Bash heredoc failed: "unexpected EOF while looking for matching `''". Fix: write the script with the Write tool.
    - Python `print` failed with a cp1252 `UnicodeEncodeError` on Windows. Fix: `python -X utf8`.
    - "ffprobe: command not found" (exit 127) and "which: no ffmpeg in (…)". Fix: full paths to the binaries.
    - An upload failed: "curl: option --data-binary: error encountered when reading a file" (exit 26). The command used a guessed previs file name. Fix: find the real name with Glob, then upload.
    - In session 1, a built-in Claude Code safety check denied a removal command: "Permission for this command was denied by a built-in Claude Code safety check, not by the user."

### 6.1 Near-misses

- **Retaking all 12 picks.** Gemini rated every pick "retake". Claude frame-checked instead and found false positives (S4p23 direction, S8 direction, S12 crest, S9 tentacle wipe). Retaking all 12 would have used most of the reserve.
- **Declaring the film clean.** Three Codex passes said "VERDICT: CLEAN", one at every frame. The Stop hook did not accept them. The adversarial passes then found four real across-cut prop items in the same footage.
- **Blaming the wrong Scene 7 input.** The sabre text, image 604 and image 602 were each suspected. The text-only test and the v5/v6 rounds showed that none of them alone was the trigger.
- **Billing doubts.** A balance of 327.44 suggested that the failed Scene 7 jobs were refunded. `transactions` confirmed it before more spend. SOUL billed 0.12 credits per image, not the 1 credit that the quote tool showed.

### 6.2 Fragile or lucky

- MAGI-2 gave a usable first take on most scenes. The pilot rate (12 of 12 takes usable at first look) may not hold for other projects.
- The content filter gives no reason. The v8 gag passed; nothing shows why.
- Gemini verdicts vary between runs on the same file.
- The Codex receipts show local MCP connection errors and hook lines at start-up. They did not change the verdicts, but the logs are noisy.

---

## 7. Verification

How each claim was checked:

- **Every take:** a contact sheet plus frame extraction at the times in question. Claude looked at the frames.
- **Identity and physics:** Gemini JSON per take and per film, then Claude's frame check of each item. Codex sheets with the character references attached.
- **Dialogue:** faster-whisper word timestamps on each take and on the final film.
- **Spend:** the Higgsfield `balance` tool after each generation round, and `transactions` when a refund was in doubt.
- **Same-file comparison:** the video-stream MD5 (`-map 0:v -c copy -f md5 -`) showed that runs S and T reviewed the same picture as the 86.02 s build (`3ab4797a…`). That build's audio changed later, with the parrot-line fix.
- **Final file:** ffprobe reports 87.101016 s, h264 1920×1080 at 25/1, AAC.

Not verified:

- The last three fixes (S7 3.4 s start, backpack insert, S2 face crop) were reviewed by Codex only. Gemini could not run after its spend cap.
- Codex billing was checked in the local login file only, not on the OpenAI usage page.

Verified after this document was first written:

- Loudness of the final 87.1 s file: ffmpeg `ebur128` reads −17.3 LUFS integrated, LRA 8.6 LU. The `loudnorm` target is −16 LUFS, so the result is 1.3 LU below the target. (An earlier 112.68 s build read −18.1 LUFS, LRA 6.8.)
- The web copy `media/last_call.mp4`: H.264 CRF 27, 1920×1080, 87.12 s, 24.2 MB (the master is 82.5 MB).
- The GitHub Pages site returns HTTP 200 for the start page, the 3 other HTML pages, the MP4, the poster and a review image. In a clean Chrome context, a click on the poster started playback (4.57 s played after 3 s, no media error). The only 404 was `/favicon.ico`.
- The public repo holds a scrubbed copy only: no `.env`, no `.ignore/` terminal exports, no `HANDOFF.md`, no full-size takes. A script asserted that no committed text file contains the user's name or email address.

---

## 8. Where things stand

### 8.1 The film

`last_call_final_v2.mp4`, 87.101 s, 18 parts, built by `python assemble.py`:

| # | Part | In–out (s) | Note in `assemble.py` |
|---|---|---|---|
| 1 | `scene01/s1_t2.mp4` | whole | retake: agent = A10 man |
| 2 | `scene02/s2_search_t1.mp4` | 1.1–7.12 | gift box stays in the backpack |
| 3 | `scene02/s2_insert_t1.mp4` | whole, `crop=1024:576:448:0` | face only: no back straps |
| 4 | `scene03/s3_bridge_t1.mp4` | 0–1.55 | cut on action before the overlap at 2.1 s |
| 5 | `scene03/s3_base_v1.mp4` | 0–3.67 | cut before Longo's legs pass through the sidecar |
| 6 | `scene03/s3_backpack_t1.mp4` | 0–3.2 | the backpack falls away to the city |
| 7 | `scene04/s4p1_t1.mp4` | 0–3.9 | Gemini: hand defect at 4–6 s |
| 8 | `scene04/s4p23_t1.mp4` | 0–4.5 | window shot only |
| 9–10 | `scene05/s5_t1.mp4` | 0–4.0 and 5.0–7.5 | skip the flip shot |
| 11 | `scene06/s6_t1.mp4` | 0–6.0, push-in | near-still take |
| 12 | `scene07/s7_v9_t1.mp4` | 3.4–end | bounce shot only |
| 13 | `scene08/s8_t1.mp4` | whole | |
| 14 | `scene10/s10_t2.mp4` | 0–3.92 | speck → trio |
| 15 | `scene10/s10_catch_t1.mp4` | 2.4–end | no split screen, correct hands |
| 16 | `scene10/s10_t2.mp4` | 7.5–12.88, white flash in | time skip to open canopies |
| 17 | `scene10/s10_shot4_t2.mp4` | whole | no harness straps |
| 18 | `scene12/s12_t3_audiofix3.mp4` | whole, `crop=1100:619:130:80` | cage and boarding pass out of frame |

Scenes 1–8, 10 and 12 are in the film. Scenes 9 and 11 are not.

### 8.2 Credit ledger

Whole project: 1,045.9 at the start → 22.44 at the end = **1,023.46 credits spent**.

| Phase | Credits | Running balance |
|---|---|---|
| Images before the pilot (A1, cast, rerun, edits, Scene 3 inputs, serpentine) | 23.64 | 1,022.26 |
| MAGI-2 pilot (A3 4 × 30, Scene 3 8 × 15) | 240 | 782.26 |
| Landing fix (4 × 15) | 60 | 722.26 |
| **700 plan** (sessions 7–9) | **699.82** | **22.44** |

The 700 plan in detail:

| Item | Credits |
|---|---|
| Scene 4 part 1 | 20 |
| Images phase (SOUL 66 images + 11 Seedream edits) | 32.32 |
| First takes: S8 10, S4p23 22.5, S2 35, S12 15, S5 25, S9 12.5, S1 37.5, S11 30 | 187.5 |
| Stills: S1 (3 × 2.5), S11 (2.5) | 10 |
| Hard scenes: S6 2 × 20, S10 2 × 52.5 | 145 |
| Scene 7 text-only filter test | 10 |
| *Subtotal at the end of session 8* | *404.82* |
| Scene 7 v8 and v9 | 30 |
| S1 t2, S2 insert, S2 search retake | 65 |
| Music | 18.9 |
| S10 shot 4 t1/t2, S10 catch | 50 |
| S11 shot 2 t1/t2 | 25 |
| S9 t2/t3 | 25 |
| S12 t2/t3, parrot inserts t1–t3 | 60 |
| Bridge shot, backpack insert | 20 |
| Voice clone 0.5, re-voiced line 0.6 | 1.1 |
| **Total** | **699.82** |

By my sum from the ledger, the takes and audio in the final file cost 314.5 credits of the 700 plan. The 32.32 credits of images fed those takes as references. All 14 `nsfw` Scene 7 jobs were refunded and are not in the ledger.

Limits hit: the 700-credit plan (0.18 left), the Gemini monthly spend cap (HTTP 429; raise it at ai.studio/spend). Codex usage counted against the ChatGPT plan allowance; the 4 fps pass alone reported "tokens used 107,716".

### 8.3 Known defects left in the film

Not fixed, because 0.18 credits remained:

1. The red troupe hold clubs in Scene 5 (46–47 s) and have empty hands on the balloon in Scene 7 (54.8 s). Codex pass 4 found it.
2. Theo's backpack is on his back in Scene 1 and on his front when the Scene 2 search starts. Claude found this in a frame check; Codex did not flag it. The only take with the swing (`s2_t1.mp4` 4.24–4.84 s) shows a different backpack design without the gift box.

Accepted misses from the first-take verdicts in `HANDOFF.md`. They are in footage that `assemble.py` keeps, but nobody re-checked them on the final file:

- Scene 3: Longo lands facing forward (the LANDING LOCK failed; the user accepted it).
- Scene 4 part 1: the camera is lower than 45°, the feet are cut by the bottom edge, and the figure drifts from x 30% to centre-right.
- Scene 5: the raincoat reads beige from behind.
- Scene 6: the take is near-still, and the push-in hides this. The troupe stands on the tower roof, not on the 3rd level. Theo is far bigger than the scale lock asks.
- Scene 7 v9: the feet sink into the dome dent at 3.5–4.0 s, inside the part used (3.4 s to the end). One Gemini run also reported acrobats overlapping at the bounce landing.
- Scene 8: the SCALE LOCK failed (Okto about 1/3 of the frame width), there is no building occlusion, and the crew order is bride-groom-boy, not bride-boy-groom.
- Scene 10 t2: shot 3 shows the boy briefly upside-down. The film uses 7.5–12.88 s of that take, so the moment may be in the film.

Earlier lists also named items that frame checks rated minor or refuted. These include a curl near the left lens in shots that are now cut, and Gemini's past-the-end parachute items.

### 8.4 Knowledge captured

- `HANDOFF.md` — every decision, job ID, pick, trim and ledger line, in order of writing (not strictly chronological at the top). Local project folder only; not in the public repo.
- `assets/*/jobs.json` — job IDs per asset and scene. Local project folder only; not in the public repo.
- `qa_receipts/` and `qa_review_summary.html` — all review outputs.
- Two memory files in the project's Claude memory: `approval-budgets.md` and `brief-reports.md`.
- `last-call-prompt-library.html` — all prompts and the MAGI-2 section.
- This document and `README.md`.

### 8.5 Next steps, as options

1. **Fix the club continuity.** One 6 s Scene 7 retake with clubs on the balloon costs 15 credits. Or a short insert of the troupe dropping the clubs, 10 credits for 4 s. Both need a top-up.
2. **Fix the backpack swap.** A 4 s insert of Theo swinging the backpack to his front costs 10 credits.
3. **Restore the passport beat.** A new Scene 11 take (12 s) costs 30 credits and needs a new review.
4. **Re-run Gemini on the final file** after raising its spend cap, with the adversarial framing used for Codex.
5. **Delete the stale `last_call_final.mp4`** (the 123 s cut) when no player has it open.
