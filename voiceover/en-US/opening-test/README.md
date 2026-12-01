# Recording the opening

*The Country We Left* · English voice production · Opening test, draft 1

Thomas Hale is a forty-seven-year-old field geologist bound for Providence, the first Mars settlement intended to last. Play this as the account of a man who remembers what the belt buckle felt like in his hand. He has never seen Mars before. He has seen a river.

[Read the narrative and shot directions](NARRATIVE.md) · [Open the exact recording script](SCRIPT.md) · [Play the guest test](https://the-country-we-left.advguides.chatgpt.site/?preview=opening)

## First recording session

Start with **p01-thomas.mp3 through p06-thomas.mp3**. Together the six clips carry the first sight of Mars through the sighting of the houses. The guide read runs about 81 seconds. Let the professional voice find its own pace. Listen to the six in order before recording the rest. For the complete test, record all 50 clips in SCRIPT.md, including every response on both paths. The crew and Thomas can be recorded in separate sessions.

Paste only the spoken paragraph into the narrator’s text field. Put the casting and line directions in the program’s separate instructions field. The headings, file extensions, character names, scene titles and delivery labels are silent. Keep one voice and settings profile per character. Each clip must match the spoken paragraph and the printed filename. The [cue sheet](cues.json) supplies a direction for every line.

## Casting

| Voice | Performance direction |
| --- | --- |
| **Thomas Hale · male, 47** | North Carolina field geologist. A low or middle register, slight mountain inflection, patient ear. He speaks the field notes to one person, close to the microphone. Take a breath at the thought about the chicken coop. Let the image of the scraped knee carry the weight of the settlement. In the room with Elena, speak at a colleague’s working pace. Use the same voice in both settings. |
| **Daniel Mercer · male, adult** | English biologist. Matter-of-fact and companionable. He has made room for another jacket and is carrying seed trays. The joke about the egg matters less to him than getting Thomas a cup of coffee. Let the humor take Thomas half a beat to catch. |
| **Elena Vargas · female, 39** | An excavation-equipment operator from Mendoza, Argentina. Grounded conversational English with a natural Argentine cadence. The memory of feeling rock through her boots is precise and physical. At the bend, allow genuine curiosity into the question about waves. At the ridge, she understands the risk immediately. |
| **Sarah · female, adult** | Thomas’s daughter, recording a message in Oregon. Familiar, easy, and a little amused about her wet foot. Imagine holding the recorder up for her father to hear the creek. Keep the voice as intimate and clean as an in-person take. The creek is a separate sound in the game. |
| **Commander Ruth Sutherland · female, mature adult** | Economical, steady and attentive. She asks the crew to count roofs, then gives them time with the belts. When she hears the returning rover in the dust, let relief come through on “both of you.” Use an ordinary speaking volume. |

**Pronunciation.** Hale rhymes with *hail*. Mercer is *MER-ser*. Sutherland is *SUTH-er-lənd*. Providence is *PRAH-vih-dəns*. Elena introduces herself as *eh-LEH-nah VAR-gahs*, with the soft Argentine initial consonant in Vargas. Mendoza is *men-DOH-sah* in her voice. Keep pronunciations consistent within each voice.

For the first-person journal, try 120–140 words per minute. Let working dialogue overlap in intention even though each speaker records a separate file. Leave natural space inside a line when Thomas changes his mind or notices a detail. Each shot follows its recording to the end.

## Export and return

| Setting | Delivery |
| --- | --- |
| File | MP3, one take per file, exactly as named in SCRIPT.md, all lowercase |
| Channels and sample rate | Mono, 44.1 kHz |
| Compression | 64 kbps constant bitrate, about 480 KB per minute |
| Level | Aim for −18 LUFS integrated where the line is long enough to measure reliably. Leave at least 1 dB of true-peak headroom. Match short replies to their surrounding exchange by ear. |
| Edges | Roughly 80–120 ms before the first sound and 150–250 ms after the last. Keep intentional pauses inside the line. |
| Mix | Dry, centered speech. The game supplies the room, rover, creek and cockpit. Keep music, effects, original sessions and lossless masters outside the repository. |

Upload the files directly to [takes/](takes/) on the main branch. For example, the first delivery can contain just **takes/p01-thomas.mp3**. A replacement take uses the same filename. Keep the accepted version only. If the generator exports WAV, a local conversion from the opening-test directory is:

```sh
ffmpeg -i /path/to/p01-master.wav -vn -af loudnorm=I=-18:TP=-2:LRA=7 -ar 44100 -ac 1 -c:a libmp3lame -b:a 64k -map_metadata -1 takes/p01-thomas.mp3
```

## Putting a delivery into the game

The GitHub folder is the handoff to the game editor. After the returned files are committed, pull this repository and open the current Sites game source checkout. From the root of this production repository run:

```sh
python3 tools/import-takes.py --game /path/to/mars-expedition --check
python3 tools/import-takes.py --game /path/to/mars-expedition
```

The importer requires Python 3 and ffprobe. It checks filenames, MP3 encoding, and script text against the game before installing any takes. It adds the accepted audio to the game’s English catalog. Review it in the opening, then publish the updated game. A partial delivery replaces only those lines. All other pilot lines continue to play their temporary voices. An upload to this folder alone does not change live playback.
