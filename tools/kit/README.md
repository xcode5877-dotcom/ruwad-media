# RUWAD content kit (Claude)

Everything needed to keep the RUWAD page (ruwad.academy / FB page 102371038845741) posting daily.

## Rules (from Fawaz)
- Story order: space a day's stories 10 min apart (13:00 question, 13:10 answer, 13:20 CTA). 1-min gaps got published out of order on 19.11.
- Post EVERY day: stories daily + a reel or carousel at least every 2 days; always keep 48h scheduled ahead in Metricool (brand id 7641800, timezone Asia/Jerusalem). APPROVAL RULE (Fawaz, 25.11.2026): prepare everything, but do NOT schedule until Fawaz replies «موافق» on the `[موافقة] محتوى رواد` issue in xcode5877-dotcom/nmd-hub (see AGENTS-RUNBOOK.md there). The 18.11 blanket permission is replaced.
- Goal: grow organic followers in Daburiyya and the surrounding area; exam season (1.11–20.12.2026).
- Style: dark teal brand (#1A433F / #FFD84D / #3EE08A), Lalezar headlines + Rubik, every post with a visual hook. No clichés (no results posts, no testimonials). Never claim "guaranteed" results.
- Voice-overs: synthetic voice ONLY in fusha (edge-tts ar-JO-TaimNeural), and NO word containing ج (the voice says it like Egyptian g). Dialect voices sound wrong — never use them. On-screen text can be Palestinian dialect.
- Content facts must come from the RUWAD platform (repo xcode5877-dotcom/ruwad-os, src/lib/play/...) — real curriculum, real features (diagnosis, plan, dynamic questions, error report, parent portal).
- WhatsApp CTA: 0546111668, keyword «امتحان».

## Files
- posts/: HTML templates rendered with shot.py (playwright). car.html (4:5 carousel), qday.html (question-of-the-day stories 9:16), how.html, story.html. Copy fonts/ next to the HTML.
- reel/: "الامتحان يتكلّم" series (talking exam paper). Edit captions in reel.html, lines in vo/gen.py, then: timeline.py → music.py → mix → render.py video → concat (see previous runs). v9.wav = fusha narrator outro.
- ad/: direct parents ad (no voice).
- Publish media via raw.githubusercontent.com/xcode5877-dotcom/ruwad-media/main/<path>.

## Series so far
Episodes: 1 math g8, 2 English g9 (British voice + Arabic subtitles), 3 Arabic g7. Next ideas: 4 science/physics g8–9, 5 "exams hold an emergency meeting about RUWAD", finale "the exam surrenders".
Episode 4 physics g8 forces (reels/exam-talks-ep4.mp4, files in reel/ep4) → 23.11 19:00.
Stories: question of the day per grade (q-a phys9 speed, q-b phys8 rocket, q-c chem9 H2O, q-d math7 clock angle 4:00 → 22.11, q-e g5 divisible-by-9 digit-sum 2,718 → 23.11, q-f g10 parallel 6Ω‖3Ω=2Ω → 24.11, q-g g4 rounding: smallest number that rounds to 4,700 = 4,650 → 25.11), financial-literacy g9 (fin9). Carousel fact9 «امتحان التحليل حاطط 5 فخاخ» (posts/fact9, template car-fact9.html) → 25.11 19:00. Episode 5 chemistry g9 (reels/exam-talks-ep5.mp4, files in reel/ep5 incl. mix.py = music*0.45 + VO at timeline offsets; render 3 scenes in parallel with ONLY=0/1/2) → 27.11 19:00. Stories q-i g6 science series circuit (one bulb burns → the other goes off; home = parallel) → 27.11. Next ideas: carousel ~29.11; ep6 "emergency meeting". shot.py: use /home/claude/work-style abs path of cwd (fixed copy in run).

## Ads
Account retalbox (act 1430002849233135), campaign "RUWAD | امتحانات | واتساب أهالي". Region ad set paused 18.11; Daburiyya ad set running (25₪/day; raising budget needs a verified advertiser identity on the ad set).

## Log
- 24.11: 26.11 stories q-h (g3 order of operations 6+4×2=14) were scheduled by the 10:23 run, whose GitHub push failed; images recovered from Metricool into stories/qday/q-h1..3.jpg. Next due: reel 27.11 19:00 (ep5) + stories 27.11.
- 25.11: someone else scheduled 2 reels on 25.11 (17:00 math g8 3 mistakes, 21:00 English 3 mistakes). Added 27.11 stories q-i + 27.11 19:00 reel ep5 (chem g9). Next due: stories 28.11 + carousel 29.11 19:00.
- 26.11: prepared (NOT scheduled, waiting for Fawaz approval): stories q-j g7 temperature −3+8=5 → 28.11 13:00/13:10/13:20; stories q-k g2 sun/moon lam (الشّمس) → 29.11 13:00/13:10/13:20; carousel chem10tf «صح ولا غلط؟ 5 جمل عن الذرّة» (g10 chem: A=p+n, Na⁺ lost e⁻, Cl⁻>Cl, Cl-35/37 isotopes, period radius shrinks) → 29.11 19:00. Run had no access to nmd-hub, so no approval issue was opened; approval requested via message to Fawaz.
- 27.11: 26.11 set (q-j 28.11, q-k 29.11 stories) still pending approval; chem10tf carousel DROPPED for 29.11 because the approved December plan (26.11) puts «3 أخطاء» عربي إعراب سابع on Sunday 29.11 and info carousels perform worst. Made reel err3-ar7 (reels/err3-ar7.mp4, 24.5s, music only, frames from tools/kit/posts/err3-ar7.html, music err3-music.py, assembled with zoompan+xfade): يكتبون (النون مش فاعل) / كتبَتْ vs كتبْتُ / زارَنا الطبيبُ (نا مفعول) — content from ruwad-os g5/arabic-guide.ts → 29.11 19:00. Stories q-l g8 net force tug-of-war 70N vs 50N = 20N toward the stronger (qday-g8-tug.html) → 30.11. Approval issue opened in nmd-hub.
- 28.11: 29–30.11 already scheduled (approved #226). Prepared (NOT scheduled, waiting for approval): stories q-m g9 time trap 1.5 h = 90 min (qday-g9-time.html) → 1.12; parents carousel parents-q1 «ابنك رجع من أول امتحان… أول سؤال بتسأله بيفرق» (car-parents-q1.html, 7 slides 4:5) → 1.12 19:00; stories q-n g5 fractions 1/2+1/3=5/6 (qday-g5-frac.html) → 2.12; reel err3-sci8 «3 أخطاء بالقوى» ثامن (action/reaction on different bodies, perpendicular 3N+4N=5N, force = magnitude+direction+point; from ruwad-os grade8.ts; err3-sci8.html, err3-music.py, 30.8s, music only) → 2.12 19:00. New templates link base.css (shared kit CSS); shot2.py renders from the cwd (args: file w h n [id-prefix]).
- 1.12: 1–2.12 scheduled (approved #283; duplicate copies are drafts). Prepared (NOT scheduled, waiting for approval): stories q-o g7 «مين الأكبر: −3 ولا −7؟» (qday-g7-neg.html; number line; teases tonight's race) → 3.12 13:00/13:10/13:20; first PLATFORM reel platform-race-g7 «ابنك عالتلفون؟ خلّيه على هالتلفون» (race on g7.compare recorded from a local RUWAD OS with fake nicknames, 29.9s, SFX baked in, IG library music at scheduling; see tools/kit/platform/README.md) → 3.12 19:00. Next due: 4.12 stories + ep6 «الامتحان يتكلّم» math g9 19:00. Note: RTL bidi glitch in the platform shows «7−» instead of «−7» in compare questions.
- 1.12 (manager request, 2nd run): prepared for 4–5.12 (NOT scheduled, added to #323): stories q-p g9 «(x + 3)² = ?» middle-term trap (qday-g9-sq.html) → 4.12; reel ep6 «الامتحان يتكلّم» math g9 (tools/kit/reel/ep6: reel.html = ep5 with blue bg + g9 algebra text, gen.py VO, sfx6.py = SFX bed mapped through timeline.json instead of synthesized music; mix.py uses music.wav = sfx.wav at 1.0) → 4.12 19:00; stories q-q g4 place value «قيمة الـ7 بـ47,305» (qday-g4-place.html) → 5.12. edge-tts needs certifi_patch to set both `_SSL_CTX` and `SSL_CTX` (newer edge_tts). Music for both reels = IG library via Metricool audioConfiguration; FB = VO/SFX only until Pixabay tracks land in nmd-hub brand/ruwad/music/.
