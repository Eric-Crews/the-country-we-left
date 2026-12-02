# Recording Episode 2

*The Stairs Beneath the Mountain* begins on Sol 42. A landslide has exposed a straight edge. Thomas and Elena follow it, first to a flight of worn steps, then to the marks someone left on a wall. They compare what each of them can see before either one tries to name it.

There are **39 takes across nine scenes**. Every spoken word comes from the playable Episode 2 screenplay. Use the same saved voice profiles as in Episode 1. The [script](SCRIPT.md) gives each filename, exact spoken text, and a separate performance direction. The [cue sheet](cues.json) maps each recording to its scene and speaker.

| Performer | Takes | Direction for this session |
| --- | ---: | --- |
| Elena Vargas | 21 | Female, 39, excavation-equipment operator from Mendoza. She knows this slope from driving it. Her instructions to Thomas are practical and quiet. At the handprint, give him the time she needed to recognize it herself. |
| Thomas Hale | 16 | Male, 47, North Carolina field geologist. Use Thomas’s conversational voice throughout. Work from observations he can touch or measure. His recognition of the coastline comes in small, increasingly personal steps. |
| Daniel Mercer | 1 | Male, adult, English biologist. His one line is a personal send-off from Providence. Keep its warmth and curiosity even over the radio. |
| Commander Ruth Sutherland | 1 | Female, mature adult, expedition commander. She wants an accurate field report. Speak calmly and put the practical emphasis on sending a scale. |

A useful first delivery is the five-line handprint scene, **EP02-S07**. It tests both leads at low volume and includes one-word responses. Record each line as its own file. The other eight scenes can be delivered in any order.

## Audio delivery

Use mono MP3 at **44.1 kHz, 64 kbps constant bitrate**. Aim for −18 LUFS integrated when a line is long enough to measure reliably. Keep at least 1 dB of true-peak headroom and match the shortest replies by ear to the surrounding speech. Leave roughly 80–120 ms of air at the start and 150–250 ms at the end. Keep longer silences for player discovery in the game timing.

Put only the spoken words into the narrator’s speech field. Put the italic direction into its instructions field if available. Export dry, centered speech, including for the two radio voices. The game supplies the acoustic setting and effects. Upload the selected files with their printed names to [takes/](takes/). The first filename is `e2-s01-e01-elena.mp3`. Save studio masters and alternate readings in your production workspace.

## Import a delivery

From the root of this recording repository, use an up-to-date Sites game checkout with Episode 2 cue IDs. The first command checks the delivery. The second installs its files and updates the English voice catalog.

```sh
python3 tools/import-takes.py --pack episode-02 --game /path/to/mars-expedition --check
python3 tools/import-takes.py --pack episode-02 --game /path/to/mars-expedition
```

The importer validates a partial batch before installing it. Play the affected scenes in the game, then publish the Sites build. Keep an existing filename when sending a replacement. For comparison, the Episode 1 recording guide is [here](../opening-test/README.md).
