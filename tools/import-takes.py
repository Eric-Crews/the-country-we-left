"""Validate returned English recordings and install them in the Sites game checkout."""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ENGLISH = Path(__file__).resolve().parents[1] / "voiceover/en-US"


def dialogue(node):
    if isinstance(node, dict):
        if "vo" in node:
            yield node
        for value in node.values():
            yield from dialogue(value)
    elif isinstance(node, list):
        for value in node:
            yield from dialogue(value)


def require_mp3(path):
    args = ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode:
        raise ValueError(f"{path.name}: ffprobe could not decode the file")
    probe = json.loads(result.stdout)
    streams = probe.get("streams", [])
    if len(streams) != 1 or streams[0].get("codec_name") != "mp3":
        raise ValueError(f"{path.name}: deliver one MP3 audio stream")
    stream = streams[0]
    if stream.get("channels") != 1 or stream.get("sample_rate") != "44100":
        raise ValueError(f"{path.name}: export mono at 44.1 kHz")
    if abs(int(stream.get("bit_rate", 0)) - 64000) > 1000:
        raise ValueError(f"{path.name}: export at 64 kbps")
    duration = float(probe["format"].get("duration", 0))
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError(f"{path.name}: recording has no playable duration")
    return duration


def install(src, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as output:
        tmp = Path(output.name)
    try:
        if isinstance(src, Path):
            shutil.copyfile(src, tmp)
        else:
            tmp.write_text(src, encoding="utf-8")
        os.chmod(tmp, 0o644)
        os.replace(tmp, dest)
    finally:
        tmp.unlink(missing_ok=True)


def run():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--game", type=Path, required=True, help="root of the Sites game checkout")
    p.add_argument("--pack", choices=("opening-test", "episode-02"), default="opening-test",
                   help="English delivery folder (default: opening-test)")
    p.add_argument("--check", action="store_true", help="validate without installing")
    args = p.parse_args()
    dist = args.game.resolve() / "dist"
    production = ENGLISH / args.pack
    scenes = json.loads((dist / "story/opening.json").read_text(encoding="utf-8"))["scenes"]
    scene_cues = {}
    for scene in scenes:
        for line in dialogue(scene):
            cue_id = line["vo"]
            if cue_id in scene_cues:
                raise ValueError(f"{cue_id}: duplicate ID in the game screenplay")
            scene_cues[cue_id] = (scene["id"], line)
    cues = json.loads((production / "cues.json").read_text(encoding="utf-8"))["cues"]
    lookup = {cue["filename"]: cue for cue in cues}
    if len(lookup) != len(cues) or len({cue["id"] for cue in cues}) != len(cues):
        raise ValueError("Duplicate filename or cue ID in the recording pack")
    out = dist / "audio/voiceover/en-US"
    catalog_path = out / "catalog.json"
    catalog = json.loads(catalog_path.read_text()) if catalog_path.exists() else {}
    if not isinstance(catalog, dict):
        raise ValueError("Expected an object in the existing recording catalog")
    for cue in cues:
        scene_id, line = scene_cues.get(cue["id"], (None, {}))
        if scene_id != cue["scene"] or line.get("text") != cue["text"] or line.get("speaker") != cue["performer"]:
            raise ValueError(f"{cue['id']}: recording script differs from the game's current dialogue")
        if cue["filename"] != f"{cue['id']}-{cue['performer'].lower()}.mp3":
            raise ValueError(f"{cue['id']}: filename does not match cue ID and performer")
    accepted = []
    for path in sorted((production / "takes").iterdir()):
        if path.name == "README.md" or path.name.startswith("."):
            continue
        if path.name not in lookup or not path.is_file():
            raise ValueError(f"{path.name}: unexpected delivery filename; see SCRIPT.md")
        accepted.append((path, lookup[path.name]["id"], require_mp3(path)))
    if not args.check and accepted:
        for path, cue_id, _ in accepted:
            install(path, out / path.name)
            catalog[cue_id] = f"./audio/voiceover/en-US/{path.name}"
        install(json.dumps(catalog, sort_keys=True, indent=2) + "\n", catalog_path)
    seconds = sum(item[2] for item in accepted)
    action = "Checked" if args.check else "Installed"
    print(f"{action} {len(accepted)} of {len(cues)} takes ({seconds:.1f} seconds).")


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Delivery error: {error}")
