# Vox-Style Explainer Video Editor for Claude Code

A [Claude Code](https://claude.com/claude-code) skill that turns a **script + one or more talking-head clips** into a finished
**16:9 explainer video (1920×1080)** in a torn-paper **collage style (Vox Collage)**, built and rendered with
[HyperFrames](https://www.npmjs.com/package/hyperframes).

You hand Claude the script and the footage; it cuts, grades, plans the motion graphics beat by beat, builds an editable
HyperFrames project, audits the layout and renders the MP4.

## What it does
- **Transcribes** every clip locally (mlx-whisper) and lines the takes up against your script.
- **Cuts** silences, retakes, flubs and off-script lines, keeping the last complete take, and joins everything into one master
  with every jump cut smoothed by a short dissolve.
- **Color grades** log footage (e.g. DJI D-Log M → Rec.709 with a LUT) or leaves normal footage alone.
- **Overlays** kinetic text, stickers, highlighter marks, keyword chips, checklists and cards that **never cover the speaker**:
  a per-frame mask of the presenter is used to audit every overlay automatically, along with overlaps between assets.
- **Split layout** for app simulations and step-by-step algorithm demos while the speaker keeps talking.
- **B-roll** collage motion graphics, chapter cards, torn-paper transitions (drawn, or your own transition file),
  chapter labels and an optional channel logo.
- **Audio**: lo-fi background music and sound effects, ducked under the voice and loudness-checked (≈ −15 LUFS).
- **Editable output**: every asset is its own clip in HyperFrames Studio, so you can drag its timing and position before rendering.
- No burned-in subtitles.

The full pipeline is in [`SKILL.md`](SKILL.md) and the visual style in [`references/style.md`](references/style.md).

> **Language note:** the skill's instructions and references are written in **Indonesian** (Claude reads them fine and will talk
> to you in your language). Transcription defaults to Indonesian; for other languages pass `--lang` to `prep.py` / `master.py`
> (e.g. `--lang en`), or just tell Claude what language the footage is in.

## Requirements
- macOS on Apple Silicon (for mlx-whisper, installed automatically)
- Python 3.10+, ffmpeg ≥ 7, Node.js ≥ 22, `npx hyperframes`
- Claude Code

## Install
```bash
git clone https://github.com/gbanuu16/vox-style-explainer-video-claude ~/.claude/skills/vox-talkinghead-edit
cd ~/.claude/skills/vox-talkinghead-edit
bash scripts/setup_sfx.sh      # fetch the remaining sound effects from the HyperFrames package
```

**DJI D-Log M footage:** download DJI's official D-Log M → Rec.709 LUT and save it as
`assets/luts/dlogm-pocket3-rec709.cube`, or pass your own with `--lut <file.cube>`. The LUT is not included because it is DJI's.

**Music:** `scripts/bgm.mjs` picks a lo-fi track from the HeyGen catalog through your HyperFrames login
(`npx hyperframes auth login`). Without it, give Claude a royalty-free music file of your own.

## Usage
In Claude Code, type `/vox-talkinghead-edit` and give it your script and the paths to your video clips, or just ask
something like "edit these clips following this script" and the skill is picked up automatically.

Channel name, logo and category colors are **empty by default**; supply them per project if you want a bumper or watermark.

## License
Code and docs: [Apache-2.0](LICENSE). Bundled sound effects are CC0; see [`assets/sfx/CREDITS.md`](assets/sfx/CREDITS.md).
