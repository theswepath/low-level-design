# Rules for drafting episodes

How it works now: a scheduled Claude session runs twice a day, makes one lesson each time, and sends the owner the finished files. The owner uploads them to YouTube and Instagram by hand.
1. `pipeline/setup_session.sh` gets a fresh session ready.
2. Write the lesson, its examples, `episode.json`, `shorts.json` and `social.md`.
3. `pipeline/make_episode.sh NNN` tests, renders and checks everything. Results are in `build/episode-NNN/`, with copies small enough for Google Drive in its `drive/` folder.

- One concept per episode. Audience: beginner and intermediate programmers.
- Write only in `lessons/NNN-slug/` (or `lessons/dsa/NNN-slug/`) and `episodes/NNN/`. Never change `pipeline/`, `publisher/`, `infra/`, `.github/`, `channel.json` or `curriculum.json` while drafting.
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

## Low-level design lessons by `kind` (`docs/LLD_PLAN.md`)
Search the web first (2 to 6 searches or pages) for how the topic is asked, common follow-ups and common mistakes. Put short notes in your own words, with links, in the lesson's `README.md`. Never copy a site's text, diagrams or code. `lists` is how many of the five public lists include a question; never turn it into a percentage.
- `foundation`, `concurrency`: the normal lesson shape. Concurrency tests must be repeatable: start threads together with a latch or barrier, never rely on sleeping, and show the wrong result with a fixed order of steps.
- `pattern`: the problem first, then the pattern. Say its name only after the viewer has felt the need for it. Include the clue that points to it in an interview, the pattern it gets mixed up with, and when plain code is better. `asked` is one guide's rating, not a fact about all interviews.
- `interview-method`: ask questions, list the rules, find the classes, draw them, code the main path, handle the tricky case, talk about changes.
- `interview`: follow that same order. Agree a small scope out loud, name three to five main classes with what each is responsible for, show the one method that matters most, and point to the earlier lesson each pattern came from. Use a pattern only where it earns its place. End with one follow-up an interviewer may ask.
- With `parts` 2, part 1 gives a working simple version, and part 2 starts from that code and solves the hard part. Each video must still make sense alone. Put "Part 1" or "Part 2" in the title.
- In an interview lesson the question is the main example, so one small extra in `examples/` is enough.

## DSA lessons (`"series": "DSA"` in `curriculum.json`)
Everything above still applies, with these changes.
- **Languages:** Python on screen; tested code in Python, Java and C++ (no Go). Folder: `lessons/dsa/NNN-slug/` with `python/` (`solution.py`, `main.py`, `test_solution.py`), `java/src`, `java/test`, `cpp/` (`solution.hpp`, `main.cpp`, `test.cpp`), `cases.txt`, `expected_output.txt`, `README.md`. C++ tests print `PASS name`, like Java, and must exit with an error when a case fails. Put regions in `python/solution.py` with `# region: name` and `# endregion`. The `examples/` folder isn't needed.
- **Research first.** Before writing, search the web (3 to 8 searches or pages) for: how the question is usually asked and its common follow-ups, the best known time and space cost, the mistakes people make most, and the edge cases. Save short notes in your own words, with links, in the lesson's `README.md`. Don't use leaked paid company lists. Never invent how often something is asked: the number in `lists` is how many of the three public lists include it (`docs/DSA_PLAN.md`).
- **Problem text:** explain the problem in your own words with your own example numbers. Never copy a site's problem text, examples, pictures or solutions. The original name and one link in the README and description are fine.
- **Pattern lesson** (`"kind": "pattern"`): what kind of problem it solves, an everyday comparison, the slow way, the idea drawn step by step, the short Python template, how to spot it in a question (the clue words), when it does not work, and the questions coming next. Test the template on a small example of its own.
- **Question lesson** (`"kind": "question"`): the problem with a small example, the clue that points to this pattern, the brute force and its cost, the idea walked through on the drawing one step at a time, the Python code, one tricky case, time and space cost in plain words, a likely follow-up, and one exercise. Say how it builds on the pattern lesson. The story person can be very light here; clear steps matter more.
- If a question needs an idea from outside its pattern, say so honestly.
- Tests cover the normal case, the smallest input, and each tricky case named in the video. Also compare the solution with a brute force on random small inputs in Python before filming.
- **Drawings** for `diagram` scenes:
  - Array: element `{"id":"a","kind":"array","x":0,"y":120,"cell":120,"index":true,"values":[1,3,4]}`. In each beat: `"arrays":{"a":{"at":{"left":0,"right":2},"window":[0,1],"tone":{"1":"good"},"values":[...]}}`. Pointers and the window slide from the last beat. `"vertical":true` draws a stack that grows upwards from `y`.
  - Hash map: `{"id":"m","kind":"map","x":0,"y":80,"w":420,"label":"seen","items":[{"id":"m1","key":3,"value":"1"}]}`. Rows appear when their id is in `show`.
  - Trees and graphs: nodes with `"round":true` and equal `w` and `h`; edges with `"kind":"line"` or `"arrow"`. `"tones":{"n2":"good"}` in a beat colours nodes and map rows.
- Titles start with the question or pattern name, such as "Two Sum in Python: ...". The description says "Code in Python, Java and C++, with matching tests".
- Shorts: the clue that gives the pattern away, the one picture that makes it click, and the common mistake.

## Writing skills in `.claude/skills`
Use them as advisers. These rules and the facts of the lesson always win over a skill's advice.
- `yt-script`: write five hooks and score them with `hookscore.py`. The score is a rough guide; never bend the truth or lose the story to raise it.
- `yt-package`: test at least five titles with `title.py`, together with the thumbnail words.
- `yt-seo` and `youtube` (its hook, script, thumbnail and metadata guides): check the opening lines of the description, pacing and thumbnail.
- The renderer makes the chapters, captions and thumbnail. Don't replace them with a skill's output.
- This runs with nobody watching. Where a skill says to ask the user, use CLAUDE.md, `docs/voice.md` and `curriculum.json` and continue. Skip its "ship it?" question: the owner reviews the finished files.
- Don't start extra agents, and don't use paid services or anything that needs an API key (such as DataForSEO, NanoBanana or the YouTube API), even if a skill suggests it.
