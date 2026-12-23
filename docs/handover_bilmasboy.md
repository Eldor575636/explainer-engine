# Handover: Bilmasboy (Uzbek) — status 2026-11-23

Read CLAUDE.md first; this file is only the current status and next steps.

## Released / scheduled
- E01 Dollar, E02 Sanctions, E03 Singapore (live Nov 20) are out; E04 Diamonds, E05 Inflation, E06 Gold (YouTube Dec 11 04:00 PST)
  and all their Shorts are scheduled on YouTube/TikTok/Instagram (vidIQ), Telegram and FB Reels through Dec 17.
- Instagram connection in vidIQ expired on Nov 20 and was reconnected by the owner on Nov 22 (failed Reels re-posted).
  Check `vidiq_social_post_list` for failures after each release.
- Release-day reminders are scheduled tasks bound to the old big chat; the owner's manual YouTube Studio checklist is in CLAUDE.md.

## Next: E07 Remittances (release Fri Dec 18)
- 2026-12-11: E07 FULLY SCHEDULED. YouTube Shorts 6 https://youtu.be/nGd7Jla6V3E (Dec 23) and 7 https://youtu.be/7pHeuM0ZX_k (Dec 24) uploaded, scheduledPublishAt verified.
- 2026-12-09 night: owner OK'd E07 ('good enough'). Everything is on the Mac (FINAL render via Higgsfield CloudFront
  media 5819ece8-f1e0-41e4-adff-c1d1c3e449f1, md5 6bef3d5b...; 6 Shorts + TikTok Instagram copies; 2 Pictures).
  Schedule workbook updated (Posting calendar rows 62-71, AB tests, Quizzes, Season 1 plan E07-E14 to the new topics).
  Waiting: owner yes to schedule on vidIQ (YouTube long + 7 Shorts, TikTok, IG), Telegram, FB Reels. Then E08.
- 2026-12-09 (later): VOICE DONE (ElevenLabs flow PSzY7Uh7ScC2tgX3hxxy, 6 parts, 8,551 credits, takes in voice_takes.json;
  every sentence + number verified against a Whisper transcript; Whisper hallucinated 0:30-0:56, re-transcribed that slice).
  RENDER DONE: /home/claude/work/ep07/E07_Pul_otkazmalari.mp4 (9:38) + 7 Shorts (som/russia/debate re-cut after moving
  their first label 3 s later). Thumbs A/B/C (new t_remit_* poses), 7 Shorts covers + _tiktok copies, upload_texts.txt (titles,
  chapters, quiz). On the Mac: voice, thumbs, covers, upload texts. NOT YET on the Mac (bridge went offline): 4 Renders FINAL
  (191 MB, copy in /mnt/user-data/outputs/e07/), 6 Shorts, TikTok copies (outputs/e07/shorts, outputs/e07/tt), 2 Pictures.
  Next: owner watches the preview -> deliver -> schedule (vidIQ YouTube/TikTok/IG Dec 18-24, Telegram, FB Reels).
- 2026-12-09: owner edited the script (11 lines, still 92 sentences) and it is on the Mac; voice text regenerated (~8.5k chars).
  Fact fixes: Russia rule = migrants barred from WORKING in alcohol/tobacco sales outside Moscow; 1.18m = more than 1/3 of Tashkent.
  Owner tried his own YouTube like/subscribe/bell clip (fx.YTBar), then chose the engine's drawn button for now: E07 cfg yt_bar False.
- E07 SCHEDULING (2026-12-09): vidIQ: long video uploaded, public Dec 18 04:00 PST, https://youtu.be/-8O2uuwX754 (title A, thumb A).
  YouTube Shorts 1 hook (https://youtu.be/HTdzC-vkhus) + 2 tajik (https://youtu.be/rAlfwB9DXTU) uploaded, public Dec 18/19 06:00.
  TikTok + Instagram (collab california_uzbek): all 7 Shorts scheduled Dec 18-24 06:00 PST.
  NEW LIMIT: vidIQ free plan = 3 YouTube uploads/day. Shorts 3-5 YouTube parts are saved drafts, publish after midnight PT Dec 10;
  Shorts 6-7 after midnight Dec 11 (session reminders set). From E08 on, spread YouTube uploads over 3 days or upload by hand.
  NOT DONE: Telegram (Dec 18 04:15 announcement + 7 Shorts) and Facebook Reels: Claude in Chrome now caps an upload at 3.8 MB
  per file (Shorts are 8-14 MB) and Telegram's attach input ignored the uploaded thumbnail. UPDATE 2026-12-10: Telegram DONE via Chrome (paste method, see CLAUDE.md): announcement Dec 18 04:15 + 7 Shorts (540p cover copies) Dec 18-24 06:00. The tg_poster zip for Ava must NOT be used for E07 (would double-post). YouTube Shorts 3-5 uploaded Dec 10; 6-7 upload after midnight Dec 11. FB: no separate Reels any more (IG crosspost covers FB; owner 2026-12-10).
  Telegram announcement text (same format as E05): "7-qism chiqdi! 💸 / Migrantlar O'zbekistonga oltindan ikki barobar ko'p pul olib
  kelmoqda. / 18,9 milliard dollar, Tojikiston, Rossiyaning yangi qoidalari va yangi yo'nalishlar. / 👉 https://youtu.be/-8O2uuwX754 /
  Bilmaganimizni birga bilib olamiz. / Hamkorlarimiz: @california_uzbek va @bysmillahcom loyihalari (californiauzbek.com, bysmillah.com)."
  4 long beats split with existing layers (no new pictures): 26 'chet' bg_send_money, 28 'Davom' s_bank, 58 'rasmiy'
  bg_construction_moscow, 83 'millionlab' bg_family_home. Estimated timing: no beat >10 s. Waiting: owner 'go' for voice +
  answer on two wordings (s84 'davlat so'm kursi', s26 'qo'shimcha qiymat').
- `projects/ep07-remittances/`: script.txt (Uzbek, 92 sentences), sources.md, ep07_sentences.json, ep07_voice.json,
  ep07_voice_chunks.json (6 parts, 8,339 chars; intro lines 10-12 are spliced from assets/voice/intro_bilmas_v2.mp3).
- Owner has NOT reviewed the script yet (Mac copy unchanged since Nov 17: Explainer/AI Bilmas Boy/Season 1/E07 Remittances/1 Script).
  Ask him to approve or edit before voicing. Open points: the E08 teaser ("banklar pulni qanday yaratishini") and how much of
  the Russia 2026 rules section to keep.
- Voice credits: Bysmillah UZ long-form gets ElevenLabs credits first; E07 (~8.3k) only if enough is left, otherwise right after
  the Dec 7 reset. Always generations_count 1.
- Pictures DONE (2026-12-07): 19 new scene pictures in layers/ (nano_banana_pro for all: gpt_image_2_6 looked busier and off-style,
  so stay on nano_banana_pro for scenes too, ~2.5 cr each; prompts in picture_prompts.json; bg_bank_card, bg_house_building,
  bg_clinic_reception were redone for stray text / a wrong flag). Reused layers + mascot library copied in.
- Beat sheet DONE: make_beats.py -> ep07_beats.json, 105 beats, 7 Shorts defined. Audited on ESTIMATED timing (synthetic
  words.json + tone raw.wav in /home/claude/work/ep07_est, ~11 min): no picture >10 s except subscribe/end. After the real voice:
  re-run PREVIEW, re-check beat_times.json, then set Shorts framing (VF) from WORLD_SHEET.
- Engine: fx.py bars accept item "text" (exact final label, e.g. "16,8%") because values >=10 are rounded.
- Next: owner approves script -> voice (6 parts, gen count 1) -> check_voice -> transcribe -> render -> 7 Shorts + covers,
  3 thumbnails A/B/C with topic mascot poses, quiz, upload texts, scheduling.

## E08 Bank Money status (2026-12-10)
- 2026-12-11: long video uploaded https://youtu.be/FVKOGDUD1Mk (private, scheduledPublishAt 2026-12-25 12:00Z verified).
- 2026-12-11: Telegram DONE in Chrome: announcement Dec 25 04:15 (thumb A + link) + 7 Shorts Dec 25-31 06:00 (540p copies, captions with link), verified in Scheduled Messages.
- 2026-12-12: YouTube Shorts 1-3 scheduled + verified: https://youtu.be/-OS3--nNqbo (Dec 25), https://youtu.be/59o5e0Rccl8 (Dec 26), https://youtu.be/Asf9M8T-QH4 (Dec 27), 06:00 PST. Shorts 4-6 next (Dec 13 reminder), 7 on Dec 14.
- 2026-12-13: YouTube Shorts 4-6 scheduled + verified: https://youtu.be/Ll0XB5aeE-c (Dec 28), https://youtu.be/u1XE7ZJEeIE (Dec 29), https://youtu.be/0QYcHxj0_bU (Dec 30). Short 7 next (Dec 14).
- 2026-12-14: YouTube Short 7 scheduled + verified: https://youtu.be/7-8Iemc5nH0 (Dec 31). E08 FULLY SCHEDULED on all platforms.
- PRODUCED: owner's edited script (108 sentences) voiced (ElevenLabs 6 parts, 4,502 credits), render 10:00
  (work/ep08/E08_Banklar_va_pul.mp4), 114 beats, 7 Shorts, thumbs A/B/C, 7 Shorts covers + _tiktok copies, upload_texts.txt
  (titles, chapters, quiz, Shorts/Telegram captions). All on the Mac (E08 Bank Money/1-6 + E08_upload_texts.txt).
- SCHEDULING (owner OK 2026-12-10): TikTok + Instagram for all 7 Shorts SCHEDULED Dec 25-31 06:00 PST (IG collab california_uzbek).
  YouTube parts are vidIQ drafts (ids in projects/ep08-bank-money/vidiq_drafts.json), published by session reminders:
  Dec 11 00:40 long video (then Telegram in Chrome with its real link), Dec 12 Shorts 1-3, Dec 13 Shorts 4-6, Dec 14 Short 7.
  Reminder Dec 24 18:00: release-eve checklist. Cards: 1:00 E07, 7:27 E05 (hjmaAFAWi5g), 9:38 playlist; end screen E07 + E05.

## Next scripts (written 2026-12-07, owner review pending)
- E08 Bank Money (release Dec 25): projects/ep08-bank-money/ (master.md, sources.md, uz/script.txt 108 sentences ~8.1k chars,
  clips.md = 7 Shorts). E09 National Debt (release Jan 1): projects/ep09-national-debt/, rendered 2026-12-11 (9:53, 102 sentences, 7 Shorts, covers, TikTok copies, upload_texts with quiz), all on the Mac. Owner OK 2026-12-12: TikTok + IG for all 7 Shorts SCHEDULED Jan 1-7 06:00 PST (IG collab california_uzbek). YouTube long + Shorts are vidIQ drafts (projects/ep09-national-debt/vidiq_drafts.json), published by reminders Dec 14 (long + S1, then Telegram with the real link), Dec 15 (S2-4), Dec 16 (S5-7). Release-eve reminder Dec 31 18:00.
- 2026-12-14: YouTube long https://youtu.be/JsbBMTEop5w (Jan 1 04:00, thumb A) + Short 1 https://youtu.be/IEJoeCKokp0 (Jan 1 06:00) scheduled + verified. Telegram DONE: announcement Jan 1 04:15 + 7 Shorts Jan 1-7 06:00 (540p, captions with link), verified one post per day. Note: in the Telegram picker, wait ~1 s after switching month before clicking the day.
- 2026-12-15: YouTube Shorts 2-4 scheduled + verified: https://youtu.be/b_qxbHtftrQ (Jan 2), https://youtu.be/TW_hFH6eYEM (Jan 3), https://youtu.be/c9OhY-P8HrY (Jan 4). Shorts 5-7 next (Dec 16).
- 2026-12-16: YouTube Shorts 5-7 scheduled + verified: https://youtu.be/X_hC5BAmrz0 (Jan 5), https://youtu.be/pWApMN2Bs1I (Jan 6), https://youtu.be/tnb8-2mfcUk (Jan 7). E09 FULLY SCHEDULED on all platforms.
  Both on the Mac: AI Bilmas Boy/Season 1/E0X <name>/1 Script and 00 Shared/Masters/E0X <name>/1 Master script.
- Both follow the new Viral clip rules (docs/master-episode.md): 7 standalone clips per script, cut list ready for make_beats.
- E10 Bitcoin (Jan 8, 94 sentences ~6.7k chars) and E11 Housing (Jan 15, 87 sentences ~6.2k chars) written the same day;
  E11 teases E12 = Taxes ("how much tax do we really pay?"). Each teaser line is the last-but-one sentence: change it if the owner picks another topic.
  E11 is the shortest (~9-10 min); add a section (e.g. rent vs buy) if the owner wants 12 min.
- 2026-12-08: E12 Taxes (Jan 22, 92 sentences ~6.7k chars) and E13 Pensions (Jan 29, 81 sentences ~6.0k chars) written, on the Mac.
  E13 teases E14 = AI and jobs. E11 and E13 are ~9 min; extend if the owner wants 12. Review backlog: E07 (urgent) to E14.
- 2026-12-08: E14 AI and jobs (Feb 5, 84 sentences ~6.8k chars, ~9.5 min; facts checked same day incl. Challenger Nov 2026),
  teases E15 = minimum wage. Plan to Mar 26 (E15-E21 topics, key dates, credit budget): docs/content_calendar.md.

## E10 Bitcoin status (2026-12-22)
- Produced: voice (ElevenLabs, 5 parts, ~4.3k credits), 26 new pictures + 3 thumb poses (t_btc_*) + 2 props, 106-beat sheet,
  render E10_Bitkoin.mp4 (9:31), 7 Shorts (pizza, firstcountry, crash, salvador, ftx, uzbekistan, debate), thumbs A/B/C,
  cover_prompts.txt, upload_texts.txt (titles, description, chapters, quiz, cards, Shorts captions, Telegram). All on the Mac in E10 Bitcoin/.
- Next: owner makes the 7 Shorts covers in Gemini (5 Thumbnail/Shorts/E10_cover_prompts.txt) -> shorts_cover.py --video -> schedule
  Jan 8-14 (needs owner approval; vidIQ 3 YouTube uploads/day). Re-check BTC price lines in the description before Jan 8.
