# Rules for drafting episodes

How it works now: a scheduled Claude session runs twice a day, makes one lesson each time, and sends the owner the finished files. The owner uploads them to YouTube and Instagram by hand.
1. `pipeline/setup_session.sh` gets a fresh session ready.
2. Write the lesson, its examples, `episode.json`, `shorts.json` and `social.md`.
3. `pipeline/make_episode.sh NNN` tests, renders and checks everything. Results are in `build/episode-NNN/`, with copies small enough for Google Drive in its `drive/` folder.

- One concept per episode. Audience: beginner and intermediate programmers.
- Write only in `lessons/NNN-slug/` and `episodes/NNN/`. Never change `pipeline/`, `publisher/`, `infra/`, `.github/`, `channel.json` or `curriculum.json` while drafting.
- Never upload, publish, deploy, or handle Google, YouTube or Instagram credentials.
- Never weaken a test or check to make an episode pass. Fix the episode.

## Lesson
Copy the shape of `lessons/001-composition-vs-inheritance`: Java, Python and Go, `cases.txt`, `expected_output.txt`, `README.md`.
- All three languages have the same test cases by name, and print exactly `expected_output.txt`.
- Tests: Java prints `PASS name`; Python uses `test_name`; Go uses `Test_name`. No outside libraries.
- Code shown in the video comes from `// region: name` blocks in the tested Java files. Keep a region to 15 lines and 60 columns.
- Check: `python3 pipeline/run_lesson.py lessons/NNN-slug`

## Real-life examples
Add two or three small programs in `lessons/NNN-slug/examples/`, each laid out like a lesson (`cases.txt`, `expected_output.txt`, `java/`, `python/`, `go/`), plus a README table. Use situations people know, such as a coffee order. They are tested with the lesson.

## Script (`episodes/NNN/episode.json`)
Copy the shape of `episodes/001/episode.json`. Keep its `voice` value, so the host always sounds the same. Scene types: `diagram`, `compare`, `code`, `terminal`, `list`.
- Aim for 620 to 720 spoken words (episode 1 is 704 words and about 4:30 with its pauses). Each `say` entry is one caption: at most 100 characters.
- Start with a concrete problem in the first 10 seconds. No greeting, no channel intro. Show where the obvious code gets stuck, then fix it, run it, say when NOT to use the idea, recap, and give one small exercise.
- Sound like a kind colleague, not a textbook. Build each lesson around a person with a small, real-feeling need, like Ana and her delivery updates. Use contractions, short reactions and questions. The host is an AI-voiced character, so never give him invented memories, jobs or credentials.
- The host (`"host": "big"` on a diagram scene) opens and closes every episode; keep content left of x=1030 in those scenes. Elsewhere he appears small, next to the captions.
- On each beat, choose `mood` (happy, think, worried, aha) and, for the big host, `pose` (rest, point, open, think, wave, count) to match the words.
- Movement explains something or it goes. `show` brings items in, `stagger` spaces them, `flow` sends messages along diagram edges, and `marks` circle, underline or strike code, with a short handwritten `note`. One or two marks per code scene.
- Explain, don't read. The picture and the words must not say the same sentence: the screen acts out the idea, the host talks about it. Prefer an everyday comparison (a power strip, a family) before the code. Avoid slides made of bullet text (`compare`, `list`).
- Direct the voice. Put `pause` (seconds) on a sentence: about 1.0 after a question, 0.7 before an answer or a contrast, 1.0 after a key point. Mix very short sentences with longer ones. Ask three or more real questions. Use `speed` 0.95 on a beat for something important.
- Speech recognition checks every spoken sentence against its caption. If it rejects one, reword it or fix `speak`.
- Use at least one diagram. Change what is on screen at least every 15 seconds.
- Short, plain spoken sentences. Every claim must match the code. No invented statistics, quotes or credentials.
- Use `speak` beside `text` when the voice would misread something.
- Title under 70 characters with the concept first. Thumbnail: at most 3 words that add to the title. At least 3 chapters. Keep `{{CHAPTERS}}`, `{{CODE_URL}}` and the AI narration line in the description.
- Read `docs/voice.md` before writing; it is the voice for this channel.
- Layout check: `pip install playwright && python3 pipeline/render.py NNN --stills build/look`, then look at the images.

- People you can draw (`who`): ana, ben, maya, leo, nina, omar, mom, kid. Give each lesson a new person or story.

## Shorts (`episodes/NNN/shorts.json`) and post text (`episodes/NNN/social.md`)
Copy the shapes in `episodes/001/`. Make three vertical clips of 25 to 60 seconds from the lesson's strongest moments.
- Every scene is a `diagram` with `"host": "big"`. `chapter` is the headline on screen: at most about 35 characters.
- Each clip opens with its own hook, makes one complete point, and ends with "Full lesson on the SWE Path." (`speak`: "Full lesson, on the S W E Path.").
- `social.md` has a different YouTube title for each Short, a shared Shorts description, and an Instagram caption for each clip with a question, "link in bio", the AI voice note and five hashtags.
- Check the layout: `python3 pipeline/render.py NNN --shorts --stills build/shorts-look`

## Writing skills in `.claude/skills`
Use them as advisers. These rules and the facts of the lesson always win over a skill's advice.
- `yt-script`: write five hooks and score them with `hookscore.py`. The score is a rough guide; never bend the truth or lose the story to raise it.
- `yt-package`: test at least five titles with `title.py`, together with the thumbnail words.
- `yt-seo` and `youtube` (its hook, script, thumbnail and metadata guides): check the opening lines of the description, pacing and thumbnail.
- The renderer makes the chapters, captions and thumbnail. Don't replace them with a skill's output.
- This runs with nobody watching. Where a skill says to ask the user, use CLAUDE.md, `docs/voice.md` and `curriculum.json` and continue. Skip its "ship it?" question: the owner reviews the finished files.
- Don't start extra agents, and don't use paid services or anything that needs an API key (such as DataForSEO, NanoBanana or the YouTube API), even if a skill suggests it.
