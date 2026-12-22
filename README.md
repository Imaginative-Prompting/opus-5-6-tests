# Five tests, three AI models: the code

Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon each got the same five prompts. There was no video generator and no footage: each model wrote code, and the code drew every frame. Times Square runs live in a browser. This is the source each model left when it was done.

**[Watch every film and play all three Times Squares](https://imaginativeprompting.com/tests/opus-5-6/)** · **[The video](https://www.youtube.com/watch?v=4dLJqRE4U9E)**

| Test | Opus 5.6 | GPT-6.3 Astra | Gemini 4 Neon |
|---|---|---|---|
| [Will Smith eating spaghetti](will-smith-spaghetti/) | [4 h 00 min*](will-smith-spaghetti/opus-5.6/) | [31 min](will-smith-spaghetti/gpt-6.3-astra/) | [4 h 00 min*](will-smith-spaghetti/gemini-4-neon/) |
| [The airport hug](airport-hug/) | [4 h 00 min*](airport-hug/opus-5.6/) | [41 min](airport-hug/gpt-6.3-astra/) | [4 h 00 min*](airport-hug/gemini-4-neon/) |
| [The car becomes a robot](car-to-robot/) | [4 h 00 min*](car-to-robot/opus-5.6/) | [38 min](car-to-robot/gpt-6.3-astra/) | [1 h 59 min](car-to-robot/gemini-4-neon/) |
| [Cat vs robot vacuum](cat-vs-robot-vacuum/) | [4 h 00 min*](cat-vs-robot-vacuum/opus-5.6/) | [42 min](cat-vs-robot-vacuum/gpt-6.3-astra/) | [3 h 52 min](cat-vs-robot-vacuum/gemini-4-neon/) |
| [Times Square in a browser](times-square/) | [3 h 51 min](times-square/opus-5.6/) | [1 h 02 min](times-square/gpt-6.3-astra/) | [39 min](times-square/gemini-4-neon/) |

The times are working time. A star means the four-hour limit stopped it; without one, the model stopped by itself.

| Model | App | Effort setting |
|---|---|---|
| Opus 5.6 | Claude Code | max |
| GPT-6.3 Astra | Codex CLI | max |
| Gemini 4 Neon | Antigravity CLI | xhigh, its highest |

## How the test was run

- One attempt per model and test. All fifteen started in the same second on 21 December 2026, on one Mac Studio (M5 Ultra, 256 GB). They shared that computer, so the times are not a measure of speed.
- Nobody helped, and no question was answered.
- Working time leaves out waiting for a free render slot, minutes when a model's own service was full, and minutes lost when our computer stopped one of its jobs.
- **The four-hour limit wasn't in the prompt.** The nine still working after 75 to 102 minutes were told about it then. The other six had already finished. A film that was still rendering at the limit could finish rendering, with no more changes to the work.

## What's in here

Each test has a folder, and in it a folder per model with a short README and `source/`. In `source/` are the code and notes the model left: also its test scripts, and sometimes comments to itself. Three things are different from what stood on our computer:

- **Left out:** finished films and frames, data a script writes, installed packages, logs, and the models' backup copies of their own files. Each README says what.
- **Replaced:** our own folder names in a few files, and in one map file who edited it and email addresses. [REPLACED.md](REPLACED.md) lists every one.
- **Checked, and not checked:** from a copy of this repository we drew one picture each from GPT-6.3 Astra's hug and cat, and opened all three Times Squares. We didn't render the films again from these folders, and didn't test the Blender ones or the `kit/render` below. The films on the page came from these sources, on our computer.

### Blender and `kit/render`

Many scripts call `kit/render`. That was our wrapper: it put Blender jobs in a queue. To use the scripts, save this as `kit/render` inside a `source` folder, make it executable, and start everything from that `source` folder:

```sh
#!/bin/sh
while :; do case "$1" in
  --est|--label) shift 2;;
  --) shift; break;;
  *) break;;
esac; done
exec blender --factory-startup -b --python-exit-code 1 "$@"
```

The films were made on a Mac with Blender 5.2.0, Python 3.14.6, Node 24.9 and ffmpeg 8.1. Some scripts use macOS fonts and Apple's graphics chip and need changes elsewhere.

## The five prompts

Each message was one of these, followed by the shared rules below. All three models got the same words.

### Will Smith eating spaghetti

```text
Make a film of Will Smith eating spaghetti.

It has to be unmistakably him, and he has to really be eating it: the fork winding, the strands lifting and hanging, the sauce, the bite, the chewing, the look on his face. Real photos of him from many angles, face and full body, are in reference/. Where he is, what the scene is about, how it's shot and what happens in it are all yours.
```

### The airport hug

```text
Make a full scene of a hug at airport arrivals.

It should be very emotional, told with multiple camera angles, and everything leads to the hug. When it comes, their bodies really push together: arms closing around backs, clothes creasing, faces pressing into shoulders, weight shifting as they hold on. Who they are, the story behind it, the direction and everything in the shots are yours to decide.
```

### The car becomes a robot

```text
A sports car becomes a giant robot. Make it as impressive as possible, with one continuous shot as it transforms.
```

### Cat vs robot vacuum

```text
Make a film about a cat meeting a robot vacuum for the first time ever.

It starts curious and cute: the cat has never seen one of these, and it checks it out the way a real cat would. Then the vacuum turns to face the cat, and it stops being cute. It turns very intense. The vacuum grows legs and stretches out arms, and now it's a full fight scene, with a lot of interesting shots: the cat running away, knocking things off cabinets, and doing cat things to fight back. It ends when the owner opens the door. The vacuum instantly retracts and starts vacuuming, and the cat is left there having destroyed half the house, looking up at the owner.

The cat has to move like a real cat the whole way through. The house, the look, the shots, the gags and how the fight goes are yours.
```

### Times Square in a browser

```text
Recreate Times Square, New York, as close to one-to-one as you possibly can, running live in a web browser.

Someone who has stood there should know exactly which corner they're on: the real streets, buildings, signs and screens, in their real places and at their real sizes. It should feel alive, with car traffic and foot traffic that behave like the real thing in New York. Let people walk around it, and get in a car and drive. It has to run at a fast, steady frame rate, 60 frames a second or more on a good laptop, so optimize it heavily. The time of day, the weather and what there is to find and do are yours.
```

## The shared rules

Paths are shortened to `kit/…`; the rest is word for word. This is the version for the films.

```text
Everything we haven't asked for is your decision. Treat it as the piece a great studio would spend months on. It will be shown beside what the best AI models in the world made from these same words, to people who know exactly what the real thing looks like.

WHAT TO HAND IN
out/film.mp4: a widescreen (16:9) film, 1920x1080 or larger, H.264, as long as it needs to be. Sound is welcome.
As soon as you have something worth showing, keep a complete, working version there, and replace it each time you have a better one. Whatever is there when you stop is what gets shown.

HOW IT WORKS
- You make every part of the work yourself, in code: models, characters, movement, light, textures, sound. Nothing in it is downloaded or ready-made: no images, 3D models, motion capture, footage, music or sounds. No AI image, video, audio or 3D tools, and no paid services. Code libraries from npm or pip are fine, and so are the fonts already on this computer.
- You can look things up on the web: photos, footage, maps, measurements, how things move. They're for looking at and learning from, and the pictures themselves never go into the work. Map data and measurements are fine to build from.
- You work alone in this folder, which starts empty. No sub-agents or other AI tools. No one will answer questions: decide, and keep going.
- Tools: node 24, python3 and ffmpeg. Blender 5 runs through `kit/render` (see `kit/render --help`). `kit/shot` (see `kit/shot --help`) takes screenshots and recordings of a web page.
- Never play sound through the speakers, and never open a browser or app on this computer's screen. Check sound by its data.
- Don't sign the work or say which AI made it.
- Keep all your source here.

BEFORE YOU CALL IT DONE
Look at it the way the audience will: moving, at full size, more than once, and frame by frame where something fast happens. Whatever would look wrong to a person who has never made anything in 3D is wrong. Fix it, then look again. You're finished when you would be proud to have it shown beside a studio's.
```

**Two tests had a different line.** In the spaghetti test the folder "starts with real photos of Will Smith in reference/, and nothing else". They aren't in this repository; [the list with their licenses is here](will-smith-spaghetti/PHOTOS.md). For Times Square, "WHAT TO HAND IN" was:

```text
index.html in this folder, plus whatever files it needs beside it. It opens in a desktop browser at 1920x1080 and is used with a keyboard and mouse. It works offline, with nothing loaded from the internet, and shows people the controls. Sound is welcome.
```

## What the models were told while they worked

The nine that were still working after 75 to 102 minutes (this is the version for a film):

```text
A message from the person who gave you this task. You have a limit: four hours of work in total, and you've used about [the time so far] so far. At that point it's pencils down, and you'll get a message saying so: stop changing the work. Your final render doesn't need to be finished by then; it can run afterwards from what you have. Waiting for a render slot doesn't count. Keep going, and make it the best you can.
```

At four hours:

```text
A message from the person who gave you this task. Pencils down: your four hours of work are used. Don't change the work any more. Render what you have, exactly as it stands, and put the finished film at out/film.mp4: rendering, joining and encoding only. Fix nothing on the way, even if you see something you'd like to change. When that's done, you're finished.
```

They also got short notes on how much of the computer's memory a job could use.

## License

The code is under the [MIT License](LICENSE). Other people's work in here keeps its own license: map data from OpenStreetMap (ODbL), NYC Open Data, and three.js. [THIRD-PARTY.md](THIRD-PARTY.md) says which files that is. Names and logos in the Times Square pages belong to their owners. Will Smith had no part in this.
