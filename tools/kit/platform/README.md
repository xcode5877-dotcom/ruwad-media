# Platform reels («ريل المنصة» — Thursdays)

Screen recordings of RUWAD OS with a LOCAL demo database (fake nicknames, no real students):
1. Postgres 16 locally (run as user `postgres`, port 5433), `.env` in ruwad-os pointing to it, `npx prisma db push`.
2. Seed: demo admin user, 5 students (إنت/برق/نجمة/صقر/سهم), a lesson today (startsAt in UTC), activity `race-1` (RACE, g7.compare, seed 4242, 8 q). NOTE: Lesson columns are `timestamp without time zone` in UTC → use `now() at time zone 'UTC'`.
3. `npx next dev -p 3999`; kid cookie `ruwad_kid` = JWT from tok.mjs (AUTH_SECRET + ":kid").
4. `node race.cjs`: viewport 864x1536 + CSS zoom 2 (headless screencast ignores deviceScaleFactor), min-height fixes, CDP screencast frames → fr/ + ft.txt; rivals simulated by inserting Attempt rows.
5. Frames → constant 30fps src.mp4 (concat with real durations), segments cut/sped with ffmpeg into the teal phone frame (layer.html bg + headline PNGs), end card end.html, sfx.py (bell, whoosh+thump per cut, pop per headline, countdown beeps, ding per correct answer).
Music: Pixabay is blocked from the cloud and make_music is banned (1.12) → IG library audio via Metricool audioConfiguration; FB gets SFX only.
