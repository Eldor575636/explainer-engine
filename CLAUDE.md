# Explainer Engine — project brain

Read this first in every session. It holds the decisions, style rules and lessons for this project.
Detailed references live in `docs/`.

## What this is

A partly automated pipeline for **daily 1–3 minute vertical (9:16) explainer reels in Uzbek**
about political ideas, systems and historical figures (democracy, communism, Stalin, NATO…).

- New channel, run in collaboration with the creator's existing Instagram account **california_uzbek**
  (37k Uzbek YouTube subscribers on the related channel). Channel name: **Bilmasboy** ("the one who
  doesn't know" + "boy" = rich man). Handles: YouTube @bilmasboy, Instagram/TikTok @bilmas.boy,
  Telegram @bilmas_boy. Closing line: "Bu haqida men ham bilmas edim. Endi hammamiz bilamiz."
  Character bible: https://claude.ai/artifact/Wh7S4aWNjcpK8cCpQyyxm6
- Cadence goal: **one video per day**, produced in weekly batches of 7.
- Quality bar: the "Bir Foiz" (@birfoiz_) Marco Rubio reel. See `docs/reference-analysis.md`.
  We must match its polish while keeping a clearly different look of our own.
- Owner records the Uzbek voiceover himself (ElevenLabs clone only if a side-by-side test proves
  Uzbek sounds natural).

## Pipeline (one video)

1. **Script** (Claude): English draft → Uzbek translation (owner reviews). 250–400 words.
2. **Pictures**: one image per scene in the locked style (below). Today: Gemini/Nano Banana by hand.
   Next: Higgsfield via the connector, generated **in layers** (background / character / props).
3. **Voiceover** (owner): phone or RØDECaster. Long-form: record **one paragraph per file** (01.m4a, 02.m4a…),
   re-record a piece instead of cutting audio by hand; `join_voice.py` levels and joins them into raw.wav.
   The owner never trims pauses himself: the engine does it.
4. **Align**: `transcribe.py` (faster-whisper medium, `language=uz`) gives word times; `build.py`
   aligns the *exact script* to them (DP alignment), so captions always use correct spelling.
5. **Trim**: v1/v2 cap every pause at ~0.3 s. v3 is position-aware (`smart_pieces`): 0.20 s inside a
   sentence (reading hesitations), 0.28 s after a comma, 0.38 s between sentences, 0.55 s at a new
   picture. Ep01 test: 5:01 raw → 4:12.
6. **Render**: `motion.py` (v2) → layered motion graphics + captions + SFX + ducked music.

See `README.md` for commands.

## Strategy (owner, 2026-11-17)

- Goal is monetization: every decision (topics, length, cadence, Shorts vs long) is judged by how fast it gets the channel
  into the YouTube Partner Program and earning. Current entry bar: 1,000 subs + 4,000 watch hours (12 mo) or 10M Shorts
  views (90 days). From 2027-02-01 new channels need 8,000 hours or 20M Shorts views; channels already in YPP are not affected.
- The same scripts now feed an English channel too: write episodes on global topics with no Uzbekistan-specific references,
  so one script works in both languages. Local material, if kept at all, goes in a separable segment.
- YouTube's "inauthentic content" policy targets mass-produced template videos and is judged channel-wide: keep real editorial
  choices, varied visuals and the owner's voice/likeness.
- **Two channels, one master episode** (from E07): Bilmasboy (Uzbek) and **Eldor Explains** (English, @EldorExplains, "money and
  the economy explained with real data", cartoon Eldor + voice clone, no filming, US/UK comparisons, explain never advise).
  Full template, file layout and per-channel differences: `docs/master-episode.md`. English channel strategy research:
  https://claude.ai/artifact/LP1C4SshvhaHmyu2JtoX9f (copy: projects/eldor-explains-e00-strategy/).
- Chats: one chat per episode covering both languages; separate chats for English channel setup/branding and for weekly
  publishing. Split done 2026-11-23: start each chat from its handover (docs/handover_bilmasboy.md,
  docs/handover_eldor_explains.md, docs/handover_california_uzbek.md); update that file at the end of each session. Both channels live in this one repo; never fork the engine.
- Eldor Explains brand (owner, 2026-11-18): Kit A "Ledger" chosen: paper #F7F5F0, ink #111418, money green #0F7B5A, gold #E3B341 (fills only), loss red #D64545 (losses only); fonts (owner 2026-11-19, testing, may change per situation): Fraunces Black = logo/wordmark/banner/chapter titles, Outfit Black = thumbnails + on-screen tags, Inter = captions (fonts/, roles set at top of logo_v2.py); Look A character (white shirt, green vest, gold coin pin, tablet; `brand/eldor-explains/char/A_analyst.png` = master reference, original build kept). Same face/build/poses as Bilmasboy, different outfit per channel. Logo (owner pick 2026-11-19): green answer bubble with rising gold chart, sibling of Bilmasboy red "?" (`brand/eldor-explains/logo/logo_v2.py`, set in logo/v2/, animated intro `logo/sting.py`, Mac: Eldor Explains/00 Brand/Logo). Slogan still open (banner uses "Money, explained with real numbers."). Board: https://claude.ai/artifact/RXhLVzno3waFPqRMG58kmn
- Owner (2026-11-18): Claude writes and approves the English scripts himself (owner doesn't review English); maximize engagement without being annoying: rules in `docs/master-episode.md` (Engagement rules). Eldor Explains E01 = Gold (`projects/ep06-gold/en/`), Mac: Eldor Explains/Season 1/E01 Gold. Proposed catchphrase "And now you know the numbers."
- Engine to-do for English: cfg `lang` (uz/en) switching new_alphabet, lexicon, Whisper language, end-screen/CTA text,
  partners line; English mascot sheet + pose library; Mac folder "Media Projects/Explainer/Eldor Explains/Season 1/EXX <name>/".

- Eldor Explains voice CHANGED again (owner, 2026-11-28): his own free clone = Chatterbox expressive read -> RVC model trained on
  Kaggle -> clean chain (details + upgrade path in docs/handover_eldor_explains.md). Kokoro is the fallback.

## Operating plan (2026-11-26)

- What we make, how often and with which tools: `docs/operating_plan.md` (Bilmasboy Fri + Eldor Explains Tue, one shared
  master a week, English backlog from E01-E06). Check it before planning new work.
- Topic calendar to Mar 2027 (E07-E21, key dates, credit budget): `docs/content_calendar.md`. Update its Status column as episodes move.

## Script rules

- Structure: hook (0–5 s) → what it is → how it's supposed to work → how it actually worked
  (the reality gap) → why it matters to you → follow call ("Har kuni dunyoni o'zgartirgan bitta
  g'oya uchun obuna bo'ling.").
- Plain language. English channel: neutral international English (US spelling on screen, nothing only Brits or only Americans say, US + UK examples side by side); the British clone voice stays. **No idioms or sarcasm that break in Uzbek translation.** Light, knowing tone.
- Hand the owner clean voiceover text only (no production notes), **one sentence per line**.
- Owner (2026-11-17, E06): pack every episode with as many concrete facts and comparisons as possible (per person, per day,
  vs a famous building/country/company, then vs now) and link sections with a bridging question or line, never a cold jump.
  The mid-video subscribe ask goes right after the first content section, between paragraphs, never inside one.
- Owner (2026-12-07): every script carries 7 built-in viral clips (standalone hook line, one surprising fact, a two-camp
  ending; controversial ideas, never people/religion attacks). Rules + markup: `docs/master-episode.md` (Viral clip rules).
- Every historical detail must be correct in the script **and in the image prompts**
  (e.g. Athenians voted by raised hands and pottery shards, not paper ballots).
- Political red lines: global history and ideas are safe. Avoid mocking or attacking current
  Uzbek/Russian leaders; the owner decides which actors to avoid. Real living people are drawn
  stylized, never photorealistic, never in mocking poses.

## Locked visual style: "bold graphic editorial"

| Element | Spec |
|---|---|
| Background | cream `#F4EEDF` with subtle halftone dots, filled with a pale washed-out navy scene |
| Main | deep navy `#1B2A4A` |
| Accent | signal red `#C8102E` (highlights, pen circles, stamps) — ties to california_uzbek red |
| Secondary | mustard `#D4A23A` (labels, maps) |
| Headline font | Anton (labels, stamps) |
| Caption / tag font | Montserrat ExtraBold |
| Motifs | torn-paper mustard labels, white paper tags, red editor's-pen circles/arrows/✓/✗, red rubber stamps |
| Dark variant | navy-black `#0E1626` background for heavy topics (purges, famines, wars) |

**On-screen text uses the new Uzbek alphabet** (law signed 21 Oct 2026: oʻ→ö, gʻ→ğ, sh→ş, ch→ç,
apostrophe → ʼ). Scripts stay in current spelling; `v3.new_alphabet()` converts captions and labels at
render time. Fonts in `fonts/` include the extended-Latin glyphs.

**Image prompts never contain text** — every word on screen is added by the engine (correct Uzbek
spelling, editable). Full prompt templates: `docs/style-guide.md`.

## Engine status

- **v1** (`build.py`): flat pictures, slow zoom, labels, 3-word captions. Owner verdict: too flat,
  no motion, no music.
- **v2** (`motion.py`): rembg sticker cut-outs with white outline that pop in and float over an
  inpainted background, bouncing labels, word-timed tags, red stamps with screen shake,
  active-word caption highlight, 0.2 s dissolves, synthesized SFX (pop/whoosh/thud), music ducked
  under voice (sidechaincompress), loudness -14 LUFS. Owner verdict: "a bit better, can be much more
  perfect".
- Effects are declared per scene in `projects/<name>/script.json` → `fx` (triggered by sentence
  index + word prefix), `cutouts` lists which images get a sticker cut-out.

## v3 to-do (priority order)

1. **Layered pictures**: generate background, character and props separately so characters can
   walk in and props can move (the biggest gap vs the reference). Prefer Higgsfield.
2. **Faster pacing**: a new visual event every 2–3 s; no scene longer than ~6 s without a change
   (pilot scene 12 sat for 12.8 s).
3. **Hook**: fast visual hook in the first 2 s.
4. **Bigger, bolder tags** (pilot tags at 44 px were too small; try 54+ px).
5. Red pen circles/arrows that **draw themselves on**, animated map arrows, number counters,
   scoreboards (like the reference's "99 | 0").
6. Recurring **narrator character** (stylized owner or mascot) + logo + intro sting once the name exists.
7. More variety in transitions and SFX.

## Environment notes (cloud sessions)

- `huggingface.co` may be blocked: run with `HF_ENDPOINT=https://hf-mirror.com`.
- faster-whisper 1.2.1 + newer PyAV breaks `decode_audio`; `transcribe.py` decodes with ffmpeg to a
  numpy array instead.
- rembg downloads `u2net.onnx` from GitHub releases (works).
- Fonts came from npm `@fontsource/anton` and `@fontsource/montserrat` (woff → ttf via fontTools).
- Music: generated through the owner's **vidIQ** connector (`vidiq_generate_music`, 25 credits per
  track, 150 credits/month). Never reuse other creators' audio.
- 2-core CPU: v2 render of a 105 s video takes ~5 min.

- **v3** (`v3.py`, 16:9): beat sheet (`projects/<ep>/test_beats.json`) with scene types scene/object/map/
  number/title/chapter/portrait and word-triggered events. Two layers per frame: *world* (background,
  figures, props, circles, arrows, pins, rings) goes through a virtual camera that reframes every ~4.5 s
  on long beats; *screen* (labels, tags, stamps, mascot, counters) stays fixed on top. Word triggers fall
  back to the closest word when a line was reworded. Mascot sheet set in the beat sheet (`mascot`:
  img, parts, full_body → framed waist-up).

- **v3 presets** (`fx.py`): animated bar chart (rising/falling tones, optional `novalue`), donut chart,
  subscribe button (cursor, click, bell), like pill, newspaper collage with highlighted word, intro
  wordmark (Bilmas cream + boy mustard), end screen with 4 "watch next" slots, zoom-through and whip
  transitions, extra SFX (ding, bell, click, cash register, swoosh, paper, hit, typewriter, shutter).
  Beat types added: `intro`, `end`, `split`. Transitions are chosen automatically (zoom into chapter/
  title cards, whip between same-type scenes, dissolve otherwise) unless a beat sets `trans`.
- **Auto-director**: adds keyword tags (numbers, names) in any stretch >4 s without a new visual, and an
  extra camera reframe + swoosh in any gap >3.5 s. `edit_report.json` lists what is still slow.
- **Shorts**: `shorts` list in the beat sheet → `<out>_short_<name>.mp4`, 1080x1920, cut from the long
  render: 9:16 crop of the world layer (`vfocus` per beat), re-laid-out labels/charts, 3-word captions
  at 76 px, hook banner for the first 3 s, audio taken from the final long mix.
- **Preview**: `PREVIEW="12.5,@96:57+2" python3 v3.py …` saves 16:9 and 9:16 stills and exits.
- Memory: backgrounds load on demand (LRU 4), captions build on demand; a 13-min episode fits in 8 GB.
- Full episode beat sheet: `projects/ep01-dollar/make_beats.py` → `ep01_beats.json` (84 beats).

## Long-form decisions (2026-10-23)

- Main product is now **YouTube long-form, 16:9 (1920x1080), 12–18 min**; reels/Shorts are 9:16 clips cut from it.
- Owner voice + cartoon mascot; no on-camera footage for now.
- Shared assets: `assets/music/` (curious, dramatic, calm; rotate, never regenerate per episode).
- First episode: `projects/ep01-dollar/` — layers for the test segment + `storyboard_test.md`.
- The v1/v2 engine is vertical; v3 must render 16:9 and support the 10 scene types in the storyboard.

## Open items

- Next end-screen round: put the channel avatar inside the red subscribe ring (empty ring looks unfinished); fix E03 slow spots (chapter card 6:48 holds 6.2 s); owner to pick from the 2026-11-10 suggestions (signature music theme, decisions tracker, Uzbekistan bar, source tags).

- Pilot picture 13 (two ballot boxes) reads as ballot stuffing → owner is regenerating it.
- Owner will send 3–5 more reference reels with timestamped notes → add to `docs/reference-analysis.md`.
- ElevenLabs Uzbek test is pending.
- Mascot: `layers/mascot_v2.jpg` (Higgsfield job cacb2082, 4 poses: thinking, pointing, surprised,
  presenting). Face is close to the owner, clean-shaven; build stays as is: owner tested a slimmer/taller
  version (2026-11-18, Eldor Explains A3_tall) and rejected it ("feels like a different person"). Keep this build on both channels.

## AI narration (2026-11-04)

- Owner's ElevenLabs clone: "Eldor British" (voice_id 1azPJbJwsAdHELWK7HI3), model eleven_v4, via the ElevenLabs connector.
  ~1 credit per character (a 12-min episode ≈ 10,600 credits for one take). Higgsfield clones did not sound like him.
- Eldor Explains voice (owner, 2026-11-19): same clone, eleven_v4, every part opens with
  "[strong General American accent, rhotic R sounds, like a US news anchor]" (repeat "[General American accent]" every ~5
  sentences so it doesn't drift back to British) + one mood tag per sentence ([serious], [leaning in], [curious], [amused],
  [warm]...). Owner: "much better than original accent". Never mix British and American parts in one episode.
  Tested and rejected: plain British, mid-Atlantic tag, v3 American/Canadian, multilingual_v2.
- Eldor Explains voice CHANGED (owner, 2026-11-25): free Kokoro-82M (Apache-2.0, commercial OK), blend am_adam 0.7 + am_onyx 0.3,
  speed 0.95, via `voice_kokoro.py` (0 credits, ~8 min CPU per 10-min episode). The voice no longer has to be the owner's.
  Owner rule: free tools first, paid voice (ElevenLabs/Higgsfield) only as the last option. Kokoro has no mood tags: carry
  energy with pacing, pauses and SFX. Rejected by ear 2026-11-24: default Kokoro/Chatterbox/Piper/Pocket clips, Chatterbox
  Turbo with CC0 donated voices. Own-voice options (Inno Clone Tuner, KVoiceWalk, Chatterbox voice conversion) untested.
- `voice_text.py` + `lexicon.json`: text for the voice only (captions keep the script). Years/dates/numbers in Uzbek
  words, "AQSh dollari" → "Amerika dollari" first time then "dollar", "AQSh" → "Amerika Qo'shma Shtatlari" then "Amerika".
- Voice in ~2,000-char parts (01.mp3…), then `check_voice.py` transcribes each part back and scores every sentence;
  low scores are often Whisper errors (digits, Turkish-like spelling), so re-check a slice before regenerating.
- Whisper sometimes answers Uzbek in Cyrillic: `translit.py` converts; transcribe/patch use it automatically.
- `v3.py` event `flag` (code or list of ISO codes; flag-icons SVGs in assets/flags): pops on the spoken word;
  a newer flag in the same beat replaces the older one. `projects/ep01-dollar/enrich_beats.py` shows the pattern.

## Voice: name pronunciation and reusable lines (2026-11-06)

- "Bilmas" / "Bilmasboy" are sent to the voice as IPA with final stress (/bilˈmas/, /bilmasˈboj/), set in lexicon.json.
- E06 (owner): "kon" is read KON, not "kan": lexicon sends koni/konidir/konlari as IPA with a plain /o/ (/koˈni/); "Muruntov" needs
  the stress on the last syllable (/muɾunˈtov/, /muɾunˈtovniŋ/). Keep a suffixed form as one IPA word: "/muɾunˈtov/ning"
  put too much weight on TOV (owner rejected it). For a single bad word, regenerate only its sentences, splice them
  into raw.wav (level-matched, same silence padding) and re-transcribe; cheaper than redoing a part.
- The intro block and sign-off are recorded once in `assets/voice/` (see its README) and spliced into each episode
  instead of being regenerated. E02 uses them.
- ElevenLabs audio tags ([curious], [serious]...) were tested on E02's opening; owner chose no tags for now.
- ElevenLabs credits are limited (~39.5k/month on the current plan; a 10-min episode is ~9k). Estimate before big runs.
- Budget (2026-11-19): Creator plan ~100k credits/month, resets on the 7th. Always generations_count 1 (the tool defaults to 2 and
  doubles the cost). Per episode: Bilmasboy ~11.5k, Eldor Explains ~11k, Bysmillah UZ ~7k (5 min). Owner: Eldor Explains E01
  American re-voice waits for the Dec 7 reset; until then credits go to Bysmillah UZ long-form FIRST (behind schedule), then Bilmasboy E07 (~8.3k, voice chunks ready,
  owner script review pending) with what is left; if not enough, E07 voice waits for Dec 7 (release Dec 18).

## Calls to action (2026-11-10)

- Spoken asks only three times: one short subscribe line (<5 s) at the first curiosity point (~first third),
  one yes/no-style opinion question at the end, and the final subscribe/bell/share line before the sign-off.
- Like button mid-video is on screen only (animated pill + SFX), never spoken.
- Owner (2026-12-09): every `subscribe` event now plays Eldor's own YouTube like + subscribe + bell clip (the one on the poem
  videos; Mac: Media Projects/00 Content Center/Shared Assets/Follow buttons). Keyed once into assets/follow_buttons/yt_bar_rgba.npz
  (fx.YTBar, 7.6 s, clip audio muted, engine pop/click/click/bell at 0.3/2.95/4.25/5.25 s). Default on; cfg `yt_bar: false` = old
  drawn button. Owner (E07, 2026-12-10): back to the drawn button; E07 and E08 use `yt_bar: false`. Width `w` (16:9 default 0.34 W). Used at the mid-video ask (put it in empty space, E07: x .3 y .55) and on the end
  screen (x .455 y .35); the red ring + footer wait until the clip has finished. The clip already likes, so no separate like pill.
  Its origin/licence is not recorded yet (owner to note it in SOURCE.md there).
- "Which topic next?" goes in the pinned comment and as end-screen text, not in the voice:
  "Keyingi qismda kim yoki nima haqida bilishni xohlaysiz? Yozing, eng ko'p layk to'plagan mavzuni albatta yoritamiz 👇"

## Owner review rules (2026-11-10, E03)

- No spoken sign-off at the end and no "BILMASBOY" end tag; the episode ends on the subscribe line + end screen.
- When the narration is about a person (e.g. "Li Kuan Yuning fikricha"), show that person, not the mascot.
  The mascot is only for narrator commentary with no main character. Real people get several scene pictures
  (young/old, at work), drawn stylized, with arms visible; portrait cut-outs are generated on flat mustard.
- Mascot has 12 poses: 0-3 mascot_v2, 4-11 single files mascot_v3a_0..3 / mascot_v3b_0..3 (in E03 layers, cfg `mascot.more`).
  Rotate poses; don't repeat the same pose twice in a row.
- No picture on screen longer than ~10 s: split long beats and generate extra scene pictures.
- Engine: charts/counters on pictures get a cream card; long tags are clamped inside the frame; stamps accept x/y;
  the corner logo only opens when the top-left is clear; Shorts logo sits at (52, 74) and the hook banner at y=235.
- End screen layout (from E03 on): cfg `end_slots: 2` = 3-column grid: socials header; mascot left pointing right;
  middle column = subscribe animation, then a red ring + "OBUNA BO'LING" (place YouTube's Subscribe element on it)
  above a "KEYINGI QISMDA: <cfg end_next>" teaser; 2 dashed video frames on the right; partner logos + websites as a
  footer strip that appears only after the last caption is off screen. Tweak via cfg `end_layout`. End screen lasts
  ~15 s: cfg `end_hold`. Subscribe event on the end beat: x .47 y .35. Partner logos (assets/partners/, from the owner's Media Projects brand folders): cfg `partner_logos` → logo card with websites on the end screen (after the subscribe animation) and on every Short end card.

## E04 lessons (2026-11-11)

- The AI voice reads ~6-8 s per sentence and the pause trim barely shortens it (673.5 s -> 673.2 s), so plan ~1 beat
  per sentence; after the first PREVIEW run check `beat_times.json` (now written in preview mode too) for beats >10 s
  and split them (a crop variant of the same picture, a prop object beat or a map counts as a new picture).
- Long chapter/title cards: start the next beat on a later word of the same sentence (e.g. `[68, "olmos"]`).
- Pause + sound around the subscribe ask (owner's request): insert ~0.9 s of silence in raw.wav at that boundary
  (shift words.json), set cfg `pauses` {sentence_idx: seconds}, and beat `sfx` [[offset, "ding"]].
- `bigtext` shrinks itself to fit the frame (16:9 and 9:16); auto-director skips beats with bars/pie.
- Picture prompts for an episode live in `projects/<ep>/picture_prompts.json` (Higgsfield nano_banana_pro, 16:9,
  2 credits each). Check contact sheets for stray words (E04: "SCHOOL" on a building -> regenerated).
- Owner chose: no spoken sign-off (keep it off), English pronunciation for foreign place names when the Uzbek
  spelling sounds off (Sierra Leone), "De Birs" for the voice.

## E05 lessons (2026-11-13)

- Shorts `to` is inclusive: it names the LAST sentence of the clip, not the first one after it ([10, ...] ends before the intro).
  Check that consecutive Shorts don't overlap and that none ends on the subscribe ask or a chapter card.
- Before the full render, list every on-screen word from the beat sheet and check spelling (E05: "OZGINA" for o'zgina, also
  in the script captions). The new-alphabet converter can't fix a missing apostrophe.
- A label that appears with the first word of a Short's opening beat collides with the hook banner: trigger it ~3 s later.
- When a re-recorded line is longer than the original, the splice shifts everything after it: transcribe raw.wav again
  instead of shifting words.json by hand.
- device_commit_files with stagedPath fails for files over ~200 MB (HTTP 400): send the file with SendUserFile and commit its fileUuid.
  On a slow link (E06, 2026-11-17) even fileUuid commits over ~50 MB timed out: `split -b 30m` the render, SendUserFile the
  pieces, commit each one, `cat` them on the Mac, check duration, mv over the old file, delete the pieces. The first piece's
  first 8 KB differ (signing box added per upload); compare md5 from byte 8192 on.

## Mascot library and empty scenes (2026-11-14, owner feedback on E05)

- Owner: some scenes felt empty, some text sat on other text or on faces, and some mascot poses didn't fit the moment.
  Standing go-ahead: create new mascot poses/situations whenever a beat needs one, and keep them reusable.
- Library in `assets/mascot/` (README lists every item and what it fits): poses `p_*` (full body holding a prop, on cream;
  beat event `M(at, "p_name")`, drawn as the whole figure at 0.9 H) and scenes `s_*` (16:9, mascot in the left third,
  right half calm for tags; use as a scene `bg`). Copy the ones an episode uses into its layers/.
- New items: same prompt prefix as `assets/mascot/prompts.json`, references = mascot_v2 + mascot_v3a_0 (Higgsfield
  nano_banana_pro, 2 credits each), then add a row to the README.
- Picking: a narrator beat with only tags on cream counts as empty -> give the mascot a pose that matches the sentence
  (prices -> basket/receipt, savings -> piggy, lists/reasons -> pointer, news/expectations -> newspaper, debate -> scale,
  maths -> calculator) or a library scene. Never show an unrelated prop (E05 showed gold while talking about diamonds).
- Number beats: prop is capped to the left column (.11-.41 W), value and sub to the right (.45-.89 W).
- During the audit, look for tags on faces and move them with `tagpos`; on busy scenes put tags in empty sky/wall areas.
- Shorts: object/number beats have their own vertical layout (props stacked mid-frame at full size, number = prop / value / sub);
  when a Short still puts a tag on a face, give that beat `vzoom` 1.3-1.5 + `vfy` 0.6 in VF (medium shot, figures sit lower).

## Visual audit rules (2026-11-11, E04 owner feedback)

- Before every full render, audit one PREVIEW still per beat (end of beat, all events on) as numbered contact sheets,
  both 16:9 and 9:16. Look for: text over faces/subjects, words cut by the frame, missing glyphs, unreadable stamps.
- Beat `tagpos: [x, y]` moves the default tag column (and auto-director tags) off faces; stamps take x/y.
- Number beat values go through new_alphabet too (E08: "SO'M" showed with an apostrophe before 2026-12-10).
- Fonts carry →←✓✗✔✘≈★ (copied from DejaVu by `fonts/patch_symbols.py`; originals in *.orig.ttf). ✓/✗ render as ✔/✘.
- Bars: each item can have `at` (word trigger) so a bar rises when its number is spoken; set it for every chart.
- Stamps (112 px) sit on a cream paper patch; bigtext (default 240) fits the frame around its x and gets a cream card on pictures.
- Auto-director never tags bare numbers (except years) and skips cfg `auto_skip` words (e.g. "Birs").
- Shorts flags sit at (0.86, 0.64).
- Shorts framing is chosen by eye per beat (owner: Shorts lost the characters with a centre crop). Run
  `WORLD_SHEET="ids"` (raw pictures with .1-.9 ticks, no camera), then set per beat in make_beats `VF`:
  `vfocus` x (tight crop, ~0.32 of the width), `vfocus: [a, b]` (pan from subject a to b: hold, glide, hold),
  `vzoom` 1.2-2.0 (medium shot: wider window, blurred bands). Shorts skip the 16:9 camera and use a gentle push-in.
  Saliency models (rembg u2net / human_seg) were tested and miss second characters in these drawings: don't rely on them.
- Shorts pie charts (E09 fix): donut centred at y .34 with the legend stacked under it (fx.Pie `legend: "below"`); the old side legend was cut off at the right edge.
- Whisper hallucinations over a region (Armenian script, words repeated for seconds): re-transcribe only that window with the `small` model, `vad_filter=True`, `condition_on_previous_text=False`, no initial_prompt, and splice it into words.json (E09: an initial_prompt made it repeat the prompt).
- Whisper Turkic drift (E10): medium model sometimes writes Uzbek with Azerbaijani letters (ə ç ş ı ü ö ğ). Map them to Latin
  (ə→a, ç→ch, ş→sh, ı→i, ü→u, ö→o, ğ→g') in words.json before build; alignment then works (1039/1089).
- Bar values with decimals keep them (fx fix 2026-12-22: 12.5 showed as "12").
- Shorts: stamps sit at 0.62 height (off faces), long tags shrink to 92% width, charts on pictures get a cream card.

## Standing rules (owner, 2026-12-22)

- Pictures: generate new pictures (Higgsfield) whenever a beat or Short would look better with one; no need to ask. Keep every
  generated picture an episode uses in its Mac folder (`EXX/2 Pictures`) and in `projects/<ep>/layers`.
- Drafts: when a draft version of a file is replaced by the final one, delete the draft (repo, work dirs, Mac). One final copy per file.

## Delivery (2026-11-12, owner)

- Mac layout (2026-11-18): /Users/eldorruziev/Desktop/Media Projects/Explainer/ = `00 Shared` (Masters/EXX <topic>/1 Master script +
  2 Pictures shared by both channels, Assets, Planning/Main plan.md), `AI Bilmas Boy` (moved here from Media Projects), `Eldor Explains`.
- Deliver every file straight into the episode folder on the owner's Mac ("Explainer/AI Bilmas Boy/Season 1/EXX <name>/1 Script ...
  6 Shorts"), replacing the old copy (one copy per file). Don't attach files in chat; commit them with
  `device_commit_files` using `stagedPath` (under /mnt/user-data/outputs/) and just say what changed and where.

## Thumbnails and titles (2026-11-08)

- Owner (2026-11-17): never reuse the same mascot sheet poses on every thumbnail. Each of A/B/C gets its own topic pose
  (emotion + a topic prop, e.g. hugging a gold bar, wobbling tower, magnifier), generated like the library (`t_<topic>_<what>` in
  assets/mascot, README table) and used as `hero` {part 0, nparts 1}. Same template, different posture/emotion/prop every time.

- Owner's rule: every episode gets **3 titles + 3 thumbnails** (A/B/C, different angles), all run together in YouTube Test & Compare.
  Specs live in `projects/<ep>/thumbs/A.json`, `B.json`, `C.json` (thumbnail.py). Track results in the schedule's "AB tests" tab.
- Every episode gets **7 Shorts** (one a day until the next Friday episode).
- Every long episode gets a **3-question quiz** (4 options max, one correct, one marked Main in case YouTube allows only one),
  written with the script, each with a "Show at" time just after the answer is explained, listed in the schedule's "Quizzes" tab and added in YouTube Studio at upload.
- Partners line (from E03 on, everywhere): "Hamkorlarimiz: californiauzbek.com va bysmillah.com loyihalari." Set `partners` in the
  beat sheet cfg: v3.py shows it on the long-video end screen (under the socials row) and on every Short's end card; also end
  every YouTube description, Shorts caption and Telegram post with it. In text (not on screen) tag the accounts:
  "Hamkorlarimiz: @california_uzbek va @bysmillahcom loyihalari (californiauzbek.com, bysmillah.com)." Handles per platform:
  California Uzbek = @california_uzbek (YouTube, Instagram, Telegram), @california_uz (TikTok), @california.uzbek (Facebook);
  Bysmillah = @bysmillahcom everywhere.

## Publishing via vidIQ (2026-11-15)

- YouTube uploads go through vidIQ: relay each file with Higgsfield media_upload + curl PUT + media_confirm (public CloudFront URL),
  then vidiq_video_upload(url) -> uploadId; thumbnails via vidiq_upload_image (PUT to its uploadUrl). One draft per video,
  publish only after the owner approves the list. Scheduled videos show as private (oEmbed 403) until their time.
- vidIQ free tier: credits ran out on 2026-11-15 (renew Nov 22); drafting, publishing and post status are free.
- vidIQ free plan (2026-12-09): max 3 YouTube uploads/day (resets midnight PT); publishing a draft is what uploads, so spread an
  episode's 8 YouTube uploads over 3 days. After TikTok/IG of a draft are published, its YouTube destination loses its time (draft_get shows
  scheduledFor null): re-send that YouTube destination alone with publishAt via draft_update before publishing it, then verify
  scheduledPublishAt with vidiq_user_videos (private + scheduled). E08 (Dec 11): even a YouTube-only draft that was never published showed scheduledFor null a day later: ALWAYS re-send publishAt in draft_update right before publishing any YouTube destination. Claude in Chrome file_upload now caps at 3.8 MB per file: Shorts can't go to Telegram/FB that way.
- TikTok: connect @bilmas.boy in a private browser window (it lives under the California Uzbek login, and OAuth otherwise
  reuses California Uzbek). Settings the owner chose: public, comments on, AI-generated label, music confirmation accepted.
- **Every Short/Reel gets a cover picture (owner, standing rule).** Style = the owner's Gemini covers in
  `EXX/5 Thumbnail/Shorts/` (E01-E03): cream paper with a faint beige sketch of the scene, one bold sticker figure/prop with a
  white outline in the middle, a mustard torn-paper label near the top with 1-2 words. Make them with nano_banana_pro 9:16
  using two of those covers as style references and NO text in the prompt; `shorts_cover.py --label` adds the label in the
  new alphabet. Save as `5 Thumbnail/Shorts/EXX_<n>_<name>.jpg`. Keep the label below the top ~13% (TikTok's grid crops to 3:4).
- **Owner (2026-12-20): Shorts covers are a STANDARD STEP with ready Nano Banana prompts.** Our Higgsfield covers (E04-E09: small prop
  sticker, pale empty frame) do not match his Gemini style (E01-E03: one LARGE expressive person/scene filling the lower 70%, bold flat
  navy/mustard/red, white sticker outline, faint beige sketch background, mustard torn label near the top). For every episode, write
  `projects/<ep>/cover_prompts.txt` (one prompt per Short: shared style block + scene + exact label, template in ep09-national-debt) and
  put it in `EXX/5 Thumbnail/Shorts/EXX_cover_prompts.txt` together with the Shorts, BEFORE scheduling. Owner makes them in Gemini with
  2 old covers as references and saves them as EXX_<n>_<name>.jpg; then run `shorts_cover.py --video` (and --label only if Gemini
  misspelled the label) and schedule. Real living people: generic faces, never a likeness.
- vidIQ cannot set a cover, so TikTok/Instagram get a copy of each Short that opens on its cover for 0.2 s
  (`shorts_cover.py --video`); YouTube keeps the original file and its Shorts cover is picked in the YouTube app.
- **Owner's manual checklist per release (remind him the evening before every Friday episode, owner's request 2026-11-15):**
  YouTube Studio long video: Test & Compare B/C, quiz, end screen (2 previous episodes), California Uzbek collab invite,
  playlist, altered-content flag, pinned comment. Each Short: cover (from 5 Thumbnail/Shorts), Related video = the episode,
  collab if offered. Instagram: invite @california_uzbek as collaborator on each live Reel (from E06 on, add it in the draft
  instead). Telegram post, California Uzbek stories. vidIQ cannot do any of these.
- Connected in vidIQ (2026-11-15): YouTube Bilmas Boy; TikTok bilmas.boy (+ California Uzbek, unused); Instagram bilmas.boy
  (29287119210882726); Facebook Pages CFA Uzbekistan, Green Card Go, MyHelp, One_nation.uz, but NOT the Bilmas Boy Page.

- Posting times (california_uzbek IG insights, 2026-11-18, PST): followers most active 6-9 AM PST (7-10 PM Tashkent), high 3-6 AM
  and 9 AM-12 PM, dead 12-6 PM PST. Top days Sun, Mon, Wed. Keep long video 04:00 and Shorts 06:00 PST. Uzbekistan has no DST:
  from US DST (Mar 14, 2027) move everything one hour later (05:00 / 07:00 PDT) to keep the same Tashkent times.

## Telegram + Studio via Claude in Chrome (2026-11-15)

- Telegram @bilmas_boy is owned by the owner's personal "Eldor Ruziev" account (web.telegram.org account 3). The Auto Sales
  Manager and Bysmillah accounts are not admins. Posts are scheduled from Chrome: 720p copies of the cover Shorts (<9 MB,
  the upload tool caps at 10 MB; files must sit under /home/claude), captions pasted from the schedule's Telegram column with the
  real episode link, announcement at 4:15 AM with thumbnail A, Shorts at 6:00 AM. Telegram picks its own preview frame (no cover option on web).
  Wait ~8 s after each schedule click before the next upload, or captions merge into the draft. E03-E05 done (24 posts).
- FIX 2026-12-10: Telegram ignores a file set on its hidden attach input (no trusted click), so no send window opens.
  Working method: file_upload into the composer's hidden file input, catch the File with a capture-phase 'change' listener
  (stopImmediatePropagation), then dispatch a ClipboardEvent('paste') with that File on the visible message input -> "Send Photo/
  Video" window opens; paste the caption the same way (text/plain), then send button -> schedule picker (in Scheduled Messages
  view the send button opens the picker directly). Upload cap 3.8 MB per file: Shorts go as 540p copies of the cover-opening
  *_tiktok.mp4 (two-pass, ~3.4 MB, /home/claude/tg/enc540.sh). Splitting files to get around the cap is not allowed.
- Telegram picker (2026-12-22): typing into the hour/minute fields shifts digits (got 20:41, 02:14). Set them with JS instead:
  the two visible `.popup input` fields -> value '04'/'15' + input/change events; the button then reads SEND ON <date> AT 04:15.
  The picker opens on the current month: one click on the down arrow (891,70) = next month; a JS day search across the scroller
  picked Feb 8, so click the day by coordinate and only set hour/minute with JS. Send button in the media popup = `.simple-message-input-confirm`.
- 2026-11-26: extra link-only posts (Short's YouTube link + same caption, ~06:08-06:11) appeared on Nov 16 and Nov 26. Not from
  our schedule (queue checked: one video post per day). Only other channel admin = the owner's VPS agent "Ava · CEO — HQ";
  it is the likely source (Nov 26 post came right after Ava's server came back from an outage). Fix is on Ava's side.
- Studio editor (2026-12-24, E08-E10 done this way): end screen, info cards AND quizzes all work on SCHEDULED (private)
  videos, and private/scheduled episodes can be picked as end-screen/card videos. Go straight to /video/<ID>/editor (the
  details-page pencil opens vidIQ's overlay). Time boxes are M:SS:FF for videos under 10 min, MM:SS:FF for 10+ min; triple-click
  and type. Quizzes: Add quizzes > question + answers (find refs, "Add an answer" for 3 and 4) > mark correct > Save > confirm
  (a saved quiz can't be edited, only deleted). Shorts "Related video" lists PUBLIC videos only: set it on release day.
  New cards/quizzes start at the playhead and the list re-sorts by time: fill each one's text first (click its fields via find
  refs), set its time last. A Chrome tab can lock up ("Cannot access a chrome-extension:// URL") after typing in a card field:
  open a fresh tab. 2026-12-24: end screen + cards + quiz done on ALL long episodes E01-E10 (E03/E04 quizzes in their quiz.txt;
  E01 uses its old 4-frame end screen = E02/E03/E04/E07, no subscribe ring).
- Studio (2026-12-24): Related video on a Short opens via JS `document.querySelector('#linked-video-editor-link ytcp-dropdown-trigger').click()`;
  picker search box (470,134) click twice, type, pick the landscape (long) tile. An EMPTY field saves itself on pick; REPLACING a value
  needs the top-right Save. The field first renders "None" while loading: wait ~3 s before reading it. All 49 public Shorts E01-E07 linked.
  Pinned comment: post on youtube.com/watch as @bilmasboy, then the thread's #action-menu > Pin > dialog "Pin" button (E01 keeps its own
  pinned question; E02-E07 have the standard topic question). Collab: Details > Show more > Manage collaborators (E01-E05 active,
  E06/E07 pending acceptance on the California Uzbek side).
- YouTube Studio must be on the Bilmas Boy account (California Uzbek has no edit rights). Thumbnail Test & Compare, quizzes and
  the Shorts' Related video only work once the episode is public; do them on release day. Set Video language + title language = Uzbek.
- End screen: 2 video elements on the dashed frames + Subscribe on the red ring, all from the end-screen start (E03: 9:52).
  YouTube's minimum video element is ~20% larger than our 0.27 W frames: make END2 size ~0.32 from E06 on.

## Facebook Reels via Meta Business Suite (2026-11-16)

- DECISION 2026-12-10 (owner): NO separate Facebook-only Reels from E07 on. Every Instagram Reel posted via vidIQ is auto-crossposted
  to the Bilmas Boy FB Page and gets 3-6x the views of the Business Suite copy (Dec 7-9: 4,514/2,062/3,769 vs 1,049/585/645).
  E07's four FB-only Reels were moved to Drafts; old duplicates are kept. If FB Reels are ever needed again: Business Suite builds its
  file picker on click, so add a temporary input, file_upload into it, and hand the File to the picker by patching
  HTMLInputElement.prototype.click; check the step (Create/Edit/Share) before every Next click, because a late page load once put a click
  on Share and published a Reel immediately (deleted, Dec 10).

- vidIQ never imports the Bilmas Boy Page (only Pages the profile manages directly), so FB Reels are scheduled in Business Suite
  (reels_composer?asset_id=1417098538157897): untick Instagram in "Post to" every time, first suggested thumbnail = cover,
  turn off auto closed captions, Schedule 06:00 America/Los_Angeles. Caption ends with the @california.uzbek partners line.
- Meta stalls uploads at 0% after ~20 in a row; wait a few hours and it works again.
- Status 2026-11-16: every E02-E05 long video and Short is scheduled on all 5 platforms through Dec 10 (E02 TikTok/YouTube by owner).
- Business Suite only schedules 20 min to 29 days ahead: schedule each episode's FB Reels within that window (E06's Dec 17 Reel had
  to wait a day). Date: open the picker and click the day (typing into the field resets it); time: click the hour, type 06, click the
  minutes, type 00 (the hour doesn't auto-advance). Closed captions = checkbox under "Closed captions" on the Share step.
- Status 2026-11-18: E06 (YouTube https://youtu.be/IEbjAFRweXM, Dec 11 04:00) + 7 Shorts scheduled on YouTube/TikTok/Instagram
  (vidIQ, one draft per Short with 3 destinations, IG collaborator california_uzbek), Telegram (8 posts) and FB Reels Dec 11-17 (Buffett added Nov 18). E06 fully scheduled everywhere.
