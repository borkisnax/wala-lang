# soft_spot // lyric code

Keshi - "Soft Spot" as a live-typed CRT code editor. Uses the MIT-licensed Lyric Code engine from
[ryo-builds/fallingforyou](https://github.com/ryo-builds/fallingforyou) (browser engine, no dependencies).

    python run.py

Opens http://localhost:8765/songs/softspot/ - click or press any key at the prompt to start with sound.
Options: `--port N`, `--t SECONDS`, `--no-browser`. Keys: Space pause, arrows seek 5s, R restart, F fullscreen.

- `songs/softspot/audio.mp3` - excerpt of the track (0:50.72 onward); lyric times in `index.html` are shifted to match.
- Song audio and lyrics belong to their rights holders; the mp3 is for personal use only.

## Performance

The engine picks a quality tier on load (low-core / low-memory / mobile devices start lower) and auto-downgrades if the
frame rate drops below ~48fps for a couple of seconds: `q2` full look -> `q1` no blur/chromatic filters -> `q0` lite (no grain,
glare, blur or glow animations). Force one with `?q=0`, `?q=1` or `?q=2` in the URL.

## Audio

`songs/softspot/audio.mp3` is committed so the repo runs as-is. It is loudness-normalized (-18 LUFS, about 10 dB
quieter than the original) with a 2.5s fade-in and 5s fade-out. Tweak `volume` (0..1) in `songs/softspot/index.html`.
Remove the mp3 before publishing if you don't want to distribute the audio; the visualizer then runs silently on its
internal clock (and you can drag any audio file onto the page).

## Put it on GitHub

```bash
git init && git add . && git commit -m "soft_spot lyric code"
git branch -M main
git remote add origin https://github.com/<you>/softspot.git
git push -u origin main
```

Then enable **Settings -> Pages -> Deploy from branch -> main / (root)**. It will be live at
`https://<you>.github.io/softspot/` (click once on the page to start the sound).
