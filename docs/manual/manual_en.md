---
title: Mega Drive Audio Converter
subtitle: User manual — version 0.12.0
description: Extracts the music from Mega Drive games, arcade games (Capcom CPS1, Irem, Capcom, Konami, Neo Geo) and Game Boy Advance games, converts it to the Sega Mega Drive sound and generates XGM v1 files (for games made with SGDK), VGM, Furnace projects and sound effects as C code.
note: This manual explains what the program does and every function of the window: what each field, option and button does, and when to use it.
footer: Mega Drive Audio Converter 0.12.0 — User manual
toc: Contents
pdf_title: Mega Drive Audio Converter — User manual
subject: Version 0.12.0
---
# 1. What the program does

The Mega Drive plays music with an FM synthesis chip (YM2612), a square-wave chip (PSG) and a channel that plays samples (PCM). The program takes the music from another system and rewrites it for these chips, trying to keep it as close to the original as possible.

The window has three tabs and a tools window:

- **Extraction** — takes the music straight from the game ROM. For **Mega Drive games** (.md, .bin, .gen, .smd), the game's own sound driver runs on the emulated 68000 and Z80, and the music comes out ready (XGM, VGM, Furnace and preview), with no chip conversion. For Capcom CPS1 arcades (MAME .zip) and Game Boy Advance games (.gba) that use Nintendo's sound engine, it generates the MIDI (the notes) and the .sf2 SoundFont (the instruments), which go on to the Conversion tab. For Moon Patrol, Kung-Fu Master, Lode Runner, Ghosts 'n Goblins, Nemesis, The King of Fighters '94 to '98 and Garou: Mark of the Wolves (Neo Geo), the music comes out **ready for the Mega Drive** (XGM, VGM, Furnace and preview), and the sound effects come out as C code.
- **Conversion** — turns MIDI + SF2 into Mega Drive music: an XGM file ready for an SGDK game, a VGM to listen to in players, a Furnace project (.fur) to edit and a WAV preview. It also accepts MIDI + SF2 extracted by GBA Mus Ripper and regular MIDIs (General MIDI) without a SoundFont.
- **Mega Drive catalog** — a list of Mega Drive games where you mark what worked in the converter (green) and what didn't (red), and export a CSV with the result. See section 4.
- **Tools** (Tools menu → Converters and effects…, Ctrl+T) — direct VGM conversion (AY-3-8910 and YM2203), chip effects as C code, sound effects and voices as WAV for SGDK, and the .tfi patch bank. See section 6.

## What it decides for you — and what is up to you

<!-- cols: 0.32,0.68 -->
| **Task** | **Who does it** |
|---|---|
| Extract the notes and instruments from the ROM | The program (Extraction tab). You choose the ROM and the songs. |
| Read notes, volumes, pitch bend, vibrato and loop from the MIDI | The program. |
| Create the FM sound of each instrument (the “patch”) | On CPS1 the original FM voices come ready. On GBA the program proposes candidates; you choose by ear and approve (or use the automatic draft and review later). The approved patch is stored and applies to every song that uses the same instrument. |
| Games with direct output (Irem, Ghosts 'n Goblins, Nemesis, Neo Geo) | The program: the game's sound program runs emulated (or the ROM scripts are interpreted) and what it plays is translated chip by chip. There are no patches to approve. You choose the effect channels and, on the Neo Geo, how much the samples may weigh. |
| Mega Drive games | The program: the game's own sound driver runs on the emulated 68000 and Z80 and what it plays goes straight through, with no conversion. For a game without a profile, the automatic analysis finds the song list; you check the previews and mark the result in the Catalog. |
| Decide who plays on FM, PSG or PCM | The program, by importance: bass and melody first; echoes and supporting parts give way when channels run out. You choose whether FM channels are fixed per part or note by note (or leave it automatic), the PCM and PSG channels and the mix. |
| Drums | Become PCM samples, on the channels you free for the music. Optional: hi-hats and cymbals on the PSG noise. |
| Tempo | Same as the original; optional: locked to the 60 Hz grid so the rhythm doesn't waver. |
| Loop | Read from the MIDI or estimated; for direct outputs, found from the repeated state of the board or from the repetition of the notes. You check the seam and fix it if needed. |
| Notes that didn't fit | Never disappear silently: every shortened or omitted note shows up in the report, with time and reason. |

## Words used in the program

<!-- cols: 0.22,0.78 -->
| **Term** | **Meaning** |
|---|---|
| FM / YM2612 | The Mega Drive synthesis chip. 6 channels; plays almost every instrument. |
| PSG | The square-wave chip: 3 note channels + 1 noise channel. Only plays from A2 (~109 Hz) up. |
| PCM | 8-bit samples played by FM channel 6 (the “DAC”). The XGM driver mixes up to 4. |
| CPS1 / YM2151 / Oki | Capcom's arcade board (Street Fighter II, Final Fight…). The music uses the YM2151, an FM chip related to the YM2612 (8 channels), and the Oki MSM6295, which plays the samples. |
| AY-3-8910 / YM2203 | Sound chips from 80s arcades and computers. The AY is related to the PSG (square waves, noise); the YM2203 has 3 FM channels from the same family as the YM2612 and a built-in AY (SSG). |
| K005289 | Konami chip (Nemesis) with 2 wavetable voices of 32 steps. |
| Neo Geo / YM2610 | The Neo Geo chip: 4 FM channels (YM2612 family), 3 SSG, 6 ADPCM-A sample channels (drums, effects) and 1 ADPCM-B channel (pitched sample). |
| Sound program | The program that runs on the arcade's sound CPU (a Z80) and plays the music. For direct outputs it runs emulated inside the converter. |
| Sound driver | The program that plays the music inside a Mega Drive game. It runs on the Z80 (e.g. Sega's SMPS) or on the 68000. |
| 68000 / Z80 | The Mega Drive's two processors. The 68000 runs the game; the Z80 usually handles the sound. The converter emulates both. |
| Profile (Mega Drive) | A .json file that tells the converter where a game's sound driver is and which numbers are songs. Ready-made for several games or created by the automatic analysis. |
| Cartridge code / checksum | The identification stored in the ROM header (e.g. GM T-18063 -00, checksum 02F7). The checksum changes with any altered byte (translation, region patch). |
| Chip effect | A sound effect made by the chips (tones and noise), without a sample. Comes out as a .c file for SGDK. |
| MP2k (Sappy) | Nintendo's sound engine used by most GBA games. |
| Patch | The recipe of an FM sound: algorithm, feedback and the 4 operators (tuning, volume, envelope). |
| Operator / carrier | Each FM channel has 4 operators. The carriers are the ones you hear; the others modulate (shape the timbre). |
| Feedback | Operator 1 modulating itself. Makes the sound richer; too high becomes hiss. |
| Detune | Fine detuning of an operator, from −3 to +3 (a few cents). |
| Library | The folder with the approved FM patches. An approved patch applies to every song that uses the same instrument. |
| Draft | A patch approved automatically by the program (⚡ Automatic draft), for you to review. |
| Locked patch | A patch stored in a song's project (.mdcproj): approving other patches later doesn't change that song. |
| Noise | The 4th PSG channel: hiss (white noise). Good for hi-hat and cymbal. |
| Frame | 1/60 of a second. The XGM plays the music frame by frame. |
| Echo | A part that repeats another one a moment later, quieter. |
| Cost | Measured difference between the FM sound and the original. Lower = closer. Your ear decides. |
| XGM / VGM | XGM v1: the format of SGDK's sound driver (goes in the game). VGM: a log format for players. |
| Furnace / .fur | A free tracker for sound chips. The .fur file is a Furnace project, with patterns, instruments and samples, that you can open and edit. |

# 2. A song step by step

**CPS1 and GBA** (go through the Conversion tab):

<!-- cols: 0.05,0.22,0.73 -->
| **#** | **Where** | **What to do** |
|---|---|---|
| 1 | Extraction tab | Choose the ROM (CPS1 .zip or .gba), check the song list and click **Extract**. Choose a MIDI in “Take to conversion” and click **Open in conversion →**. (If you already have MIDI + SF2, skip to step 2.) |
| 2 | Conversion — Files | Check the MIDI, the SF2, the patch library, the ready-made patch bank (optional) and the output folder. Click **Open song**. |
| 3 | Tab 1 — Instruments | For each provisional instrument: **Generate candidates**, listen to the A/B and **Approve selected** (or ✖ Reject the bad ones). To speed things up, use ⚡ Automatic draft and review later. On CPS1 the FM instruments already show as approved. |
| 4 | Tab 4 — Preview | **Generate preview** and listen to the whole song. If an instrument sounds off, go back to step 3 and change the patch. |
| 5 | Tab 2 — Arrangement | If needed, change PCM/PSG channels, vibrato or balance and click **Apply and redo the arrangement**. Read the report. |
| 6 | Tab 3 — Loop | Check the loop. If it is ESTIMATED, use **Listen to the seam** and fix the bar. |
| 7 | Tab 4 — Export | Check XGM, VGM and/or Furnace and click **Export**. Use the .xgm in SGDK. |
| 8 | File menu | **Save project** to keep every choice for this song — including the FM patches, which get locked in the project. |
**Games with direct output** (Irem, Ghosts 'n Goblins, Nemesis, Neo Geo):

<!-- cols: 0.05,0.29,0.66 -->
| **#** | **Where** | **What to do** |
|---|---|---|
| 1 | Extraction tab | Choose the game .zip. The list shows songs, effects and voices. |
| 2 | Effect channels… / Neo Geo options… | Optional: choose the channels of each effect (so effects that play together don't cancel each other) and, on the Neo Geo, the PCM channels and the size of the samples. |
| 3 | Extract | Saves everything ready: **musicas** folder (XGM, VGM, .fur, preview), **efeitos** (.vgm, .c, preview) and **vozes** (WAV for rescomp). There is no Conversion tab in this path. |
**Mega Drive games** (the game's own sound driver):

<!-- cols: 0.05,0.29,0.66 -->
| **#** | **Where** | **What to do** |
|---|---|---|
| 1 | Extraction tab | Choose the ROM (.md, .bin, .gen, .smd or .zip). With a profile, the song list shows up; without one, accept the **automatic analysis** (1 to 3 minutes). |
| 2 | Files for each song / Extract | Tick what you want to save — XGM, VGM, Furnace (.fur) and/or Preview (.wav) — and click **Extract**. |
| 3 | Previews | Listen to the songs. Numbers that play nothing are skipped (the log says so). |
| 4 | Mega Drive catalog tab | Mark the game green (works) or red (doesn't work). If it isn't recognized, link the ROM to the game in the list. |
| 5 | Mega Drive profiles… | Optional: save the profile to share it with other people. |

> **Tip.** For songs that go through Conversion, start with the one that has the most instruments of the game: the patches you approve there are ready for the others.

# 3. Extraction tab

It works like a separate program: choose the ROM, the songs and what to generate, and it saves everything into a folder. On CPS1 and GBA, at the end, it sends the chosen song to the Conversion tab; for games with direct output — including the Mega Drive's own — the music already comes out ready.

## Box 1 — Game ROM

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| ROM path | The game file or folder. | CPS1: the MAME .zip (or a folder with the loose ROMs). GBA: the .gba (or a .zip with the .gba). Irem: mpatrol.zip, kungfum.zip, ldrun.zip. Capcom: gng.zip. Konami: nemesis.zip. Neo Geo: kof94.zip to kof98.zip and garou.zip (with neogeo.zip in the same folder). Mega Drive: .md, .bin, .gen or .smd (or a .zip with one of them). |
| File… / Folder… | Opens the file or folder picker. Once chosen, the game is recognized and loaded. |  |
| CPS1 game | List of the known CPS1 games. On CPS1 the game is recognized by the zip name. | Choose here if the zip has another name. Empty for the others. |
| Load | Reads the ROM and fills the song list. The summary shows next to it: platform, number of songs and effects. | After changing the game in the list. |

## Boxes 2 to 4 — Songs, what to generate and output folder

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Song list | Everything that was found. CPS1: “Música 0A” (number in hexadecimal, as in the game). GBA: “song001”. Direct output: songs, effects and voices, with the sound command number. | Select several with Ctrl or Shift. |
| All / None | Selects or clears the list. |  |
| Song MIDIs | One .mid per selected song (CPS1 and GBA). | Always. |
| SoundFont (.sf2) | The game's instruments, for the conversion and to listen to in any player. | Always (the conversion needs it). |
| Oki samples (.wav) — CPS1 | The drum and voice samples, as WAV. | Optional. |
| FM patch library — CPS1 | Converts the original YM2151 voices to the YM2612 and saves them as already approved patches (biblioteca_megadrive folder). | Leave checked: this is what makes the CPS1 FM instruments come out ready in the conversion. |
| SF2 quality (CPS1) | Full: 3 rendered samples per FM instrument. Fast: 1 sample. | Full, unless you are testing. |
| Loop repetitions (CPS1) | How many times the looped section is played in the MIDI (1 to 8). The loopStart/loopEnd markers are written either way. | Default 2. |
| Effect channels… | Table with one effect per row and the channels it may use: PSG tones 1–3 and FM 1–6. Shows which effects each one shares a channel with. Saved per game. See below. | Irem and Nemesis. When two effects that play together cut each other. |
| Neo Geo options… | Song PCM channels, metallic pieces on the noise, ADPCM-B on FM, maximum sample length, volume steps and echo cut. See “Neo Geo”. | Neo Geo. To fit in the ROM or to leave PCM channels free for the game's voices. |
| Files for each song (Mega Drive, Neo Geo, arcades) | **XGM**, **VGM**, **Furnace (.fur)** and **Preview (.wav)** boxes: only what is ticked is saved. The choice is remembered and is the same as in the VGM music tab. | Untick what you won't use: extraction gets faster and takes less space (the preview is the slowest part). |
| Mega Drive profiles… | Menu to save the open game's profile (to share it), export all your profiles, import a profile you received and open the profiles folder. | See “Mega Drive profiles”. |
| Output folder | Where the extraction is saved. When extracting, the program asks: **In the output folder** or **In a new folder inside it…** (just type the name), and whether each song gets its own folder (**One folder per song**). | The program remembers the last one. With one folder per song, each one keeps its own files inside. |
| Extract | Saves the checked files. The log shows each song and the progress. |  |
| Open folder | Opens the extracted game's folder in Explorer. |  |
> **Tip.** Options that don't apply to the open game are disabled (e.g. Oki samples on GBA, Effect channels on CPS1).

## Box 5 — Take to conversion

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| MIDI list | The MIDIs from the last extraction (still there when you reopen the program). | Double-click to open in conversion. |
| Open in conversion → | Goes to the Conversion tab with the MIDI, the SoundFont and, on CPS1, the game's patch library filled in, and opens the song. | After extracting (CPS1 and GBA). |

## Files generated by the extraction

<!-- cols: 0.32,0.68 -->
| **File** | **What it is** |
|---|---|
| midi/ | One MIDI per song (CPS1: game_0A.mid; GBA: song001.mid). |
| game.sf2 | The SoundFont with the instruments (CPS1 and GBA). |
| biblioteca_megadrive/ (CPS1) | The original FM patches already converted for the Mega Drive. This is the folder for the “Patch library” field of the conversion. |
| samples_oki/ (CPS1) | The Oki samples as WAV. |
| musicas/ (direct output) | For each song (in its own folder, if ticked): .xgm (SGDK), .vgm (players), .fur (Furnace) and _previa.wav — only the types ticked in Files for each song. |
| efeitos/ (direct output) | For each chip effect: .vgm, .c for SGDK (name_play / name_update / name_stop) and _previa.wav. |
| vozes/ (Irem) | Voices and digitized samples as 8-bit WAV at 14 kHz, ready for rescomp. |

## CPS1: games and ROMs

- 32 games are recognized (Street Fighter II and its versions, Final Fight, Captain Commando, among others). Games with QSound (Cadillacs and Dinosaurs, The Punisher, Warriors of Fate, Saturday Night Slam Masters) and CPS2 are not supported.
- MAME clones (e.g. sf2hf): the sound ROM is in the “parent” game's zip (e.g. sf2ce.zip). Keep both zips in the same folder. If something is missing, the program says which file it didn't find.
- Old romsets with different file names work: the sound ROM is looked up by content, but only inside the game's own zip.
- Each song has up to 12 tracks: FM 1 to 8 (YM2151) and Oki 1 to 4. In the MIDI, the FM voices are in bank 0 and the Oki samples in bank 1.

## GBA: games and ROMs

- Works with games that use Nintendo's sound engine (MP2k/Sappy), the vast majority. The song table is found automatically.
- The result follows the same conventions as GBA Mus Ripper: song numbering, banks, SoundFont names and the note velocity and volume curve. Patches approved with Ripper files keep working.
- The GBA has no FM: the patches for the Mega Drive are created in the conversion, from the samples.
- Compressed samples (rare) are left out, with a warning. Games with their own sound engine are not recognized.

## Games with direct output

For these games the music doesn't go through MIDI: the original sound is translated chip by chip to the Mega Drive's YM2612, PSG and PCM, and comes out ready.

<!-- cols: 0.28,0.24,0.25,0.24 -->
| **Game (MAME zip)** | **Sound board** | **How it is read** | **What comes out** |
|---|---|---|---|
| Moon Patrol (mpatrol), Kung-Fu Master (kungfum), Lode Runner (ldrun) | Irem: AY-3-8910 (+ MSM5205 for voice) | The ROM's sound scripts are interpreted. | Songs, chip effects (.c) and voices (WAV). |
| Ghosts 'n Goblins (gng) | Capcom: Z80 + 2× YM2203 | The sound program runs emulated. | 63 commands: songs and SSG-only effects. |
| Nemesis (nemesis) | Konami Bubble System / GX400: Z80 + 2× AY-3-8910 + K005289 | The sound program runs emulated. | 16 songs and jingles, 24 effects. |
| The King of Fighters '94 to '98 (kof94 … kof98), Garou: Mark of the Wolves (garou) | Neo Geo: Z80 + YM2610 | The sound program (M1 ROM) runs emulated with the YM2610 timers. | The game's songs (27 to 48 per game). |
| Mega Drive games (.md, .bin, .gen, .smd) | Mega Drive: 68000 + Z80 + YM2612 + PSG | The game's own sound driver runs emulated. | The game's songs, with no chip conversion. See “Mega Drive”. |
In all of them, the loop is found automatically: from the repeated state of the board (exact loop) or, when some counter of the program never repeats, from the repetition of the notes. A song that neither repeats nor ends is recorded up to 300 s (the log says so).

## Effect channels (Irem and Nemesis)

Chip effects come out as C code and play at the same time as the music and the other effects. Two effects on the same channel cut each other: the last one to write wins. The **Effect channels…** button opens a table where each effect gets its own channels:

- Tones that fit on the PSG use the checked PSG tones; whatever doesn't fit — or if no PSG tone is checked — goes to the checked FM channels, as a square wave.
- The noise always uses the 4th PSG channel (there is only one).
- The **Shares a channel with** column shows the conflicts; **Game default** goes back to the suggested split.
- Leave free the channels the music uses. FM 6 is usually the XGM PCM.
Moon Patrol default (the background music uses FM 1, the noise and PSG tone 3):

<!-- cols: 0.41,0.59 -->
| **Effect** | **Channels** |
|---|---|
| Flying UFO (continuous) | PSG 1 |
| Shot, Coin | PSG 2 |
| Jump | FM 4 and FM 5 |
| Space plant (continuous) | FM 3 |
| UFO explosion, Checkpoint | FM 2 |
| Car explosion | all (silences the music, as in the arcade) |
! **Note.** An effect that uses the PSG noise fights with the music's drums if they also use the noise (e.g. Car explosion × Moon Patrol background music). Do as the arcade does: stop the music (XGM_stopPlay) before that effect and start it again afterwards.

## Nemesis (Konami)

<!-- cols: 0.35,0.65 -->
| **Part** | **Goes to** |
|---|---|
| AY 2 (music) | PSG tones 1–3; low parts on FM 1–2, as a square wave. |
| K005289 (2 wavetable voices — the melody) | FM 3 and FM 4. Each waveform becomes a 4-carrier patch with the table's 4 strongest harmonics. |
| AY 1 (effects) | Chip effects (.c), on FM 5 by default; adjust in Effect channels…. |
Names come out as “Música 41”, “Efeito 12”: the game has no names. The full extraction takes about 4 minutes.

## Neo Geo (The King of Fighters '94 to '98, Garou)

The sound program of the M1 ROM runs emulated. The converter automatically recognizes the two families of SNK sound programs used in these games (“Ver 3.0 by MAKOTO” in 94/95 and “Sound Driver” 0.1/1.1/1.7 in 96/97/98), finds the music command table and the command that enables the music. Keep **neogeo.zip** in the same folder. KOF 98 is also accepted with the file names kof98_m1.rom, kof98_v1.rom….

<!-- cols: 0.32,0.68 -->
| **YM2610 part** | **Goes to** |
|---|---|
| FM (4 channels) | FM 1–4, with the frequency recalculated for the Mega Drive clock. Voices and pan as they are. |
| SSG (square wave) | PSG, through the AY-3-8910 converter; low parts on FM 5. |
| ADPCM-A (6 channels: drums, effects) | XGM PCM (8-bit, 14 kHz) on the chosen channels (default 1 and 2, leaving 3 and 4 for the game's voices and hits). Each note's volume is stored in the sample, normalized by the loudest note of the song. |
| Hi-hats and cymbals | PSG noise (optional; a new hit cuts the previous one). |
| Pitched ADPCM-B (instrument) | FM 5, with the pitch measured from the sample itself and the timbre taken from its harmonics. |
| Unpitched ADPCM-B (voice, effect) | PCM, at the rate it plays. |
**Neo Geo options…**

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Song PCM channels | Which of the 4 XGM PCM channels the music uses. | Default CH1 and CH2. Leave the others for the fighters' voices. |
| Hi-hats and cymbals on the PSG noise | Metallic pieces (detected by sound) go to the noise. | Saves PCM and ROM. Only applies if the music's SSG doesn't use noise. |
| ADPCM-B on FM 5 | The pitched instrument becomes FM. Unchecked, it goes as samples (one per pitch: very heavy). | Leave checked. |
| PSG overflow | When the PCM channel is busy with a note that has just started, the new one is imitated on a free PSG tone: square wave at the sample's pitch, bass drum and toms with falling pitch, snare on the noise (if free). Voices and effects stay on PCM. | Unchecked by default. Useful with a single PCM channel: in Dong Hwan's theme (Garou), vanishing notes dropped from 277 to 56 and the XGM got 10 KB smaller. |
| Maximum length of each sample | Cuts long tails. | Default 0.8 s. Less = less ROM. |
| Volume stored in the sample | Volume variations of each sample, in steps of 6 or 12 dB. | Default 6 dB. 12 dB = fewer samples. |
| Notes quieter than… | ADPCM notes below this volume (echoes) are left out. | Default −15 dB. |
! **Note.** The Neo Geo samples are what weighs the most: each song takes 100 to 400 KB of PCM, and a whole game adds up to 5 to 15 MB of XGM. Each song's report shows the KB. Above 4 MB the Mega Drive ROM needs bank switching (SSF mapper) — see section 14.

> **Tip.** Extracting a whole KOF takes 20 to 80 minutes: each song is recorded until it repeats twice. Identical songs (different commands for the same song) are recorded once, and empty commands are skipped.

## Mega Drive (console ROMs)

The converter emulates both Mega Drive processors (68000 and Z80) and runs **the game's own sound driver**: it requests each song the way the game does and records everything the driver writes to the YM2612 and the PSG. Since the music is already Mega Drive music, there is no chip conversion and no loss of timbre. Drums and voices (PCM) go to XGM PCM channels 1 and 2; in the VGM they come out as in the game, with the console's exact timing. Each song's loop is found automatically.

Each game needs a **profile**: where the sound driver is and which numbers are songs. These come ready:

<!-- cols: 0.45,0.55 -->
| **Game** | **Note** |
|---|---|
| Street Fighter II' Special Champion Edition | 40 entries: songs, jingles and effects. |
| Sonic The Hedgehog, Sonic The Hedgehog 2 | Sonic 1: driver on the 68000. Sonic 2: SMPS on the Z80. |
| Thunder Force III, Thunder Force IV | Technosoft driver. |
| Streets of Rage 1, 2 and 3 | 2 and 3 use numbers from 100 up (hexadecimal). |
| Mortal Kombat, Mortal Kombat II | Reviewed profiles: the 68000 follows the score and the Z80 plays the notes. |
| Mortal Kombat 3, Ultimate Mortal Kombat 3 | Made by the automatic analysis (not reviewed yet). |
| Golden Axe, Altered Beast | |
| Michael Jackson's Moonwalker, Aladdin | Aladdin: some numbers may play nothing. |

Numbers that play nothing are skipped during extraction (the log says so). For other games, use the automatic analysis.

## Automatic ROM analysis

When you open a Mega Drive ROM without a profile, the program offers to analyze it. It takes 1 to 3 minutes:

- Runs the game in the emulator for up to 60 s, pressing Start now and then to get past title screens, until it finds the opening music.
- Finds out how the game asks the sound driver for music. It understands the most common kinds: driver on the Z80 (like Sega's SMPS), driver on the 68000, games that call the driver directly with the song number (Streets of Rage 2 and 3), games that send the sound program with each song (Altered Beast) and games where the 68000 follows the score and the Z80 only plays the notes (Mortal Kombat).
- Tries every number and builds the list with the different songs it found (short jingles included).
- Saves the profile in your profiles folder and opens the game.

! **Note.** The analysis is experimental: the list may include sound effects or numbers that play nothing — check the previews. If the name stored in the cartridge is unreadable (some Japanese games), the profile uses the ROM file name.

<!-- cols: 0.42,0.58 -->
| **Analysis message** | **What it means** |
|---|---|
| “o jogo não tocou nenhuma nota FM nos primeiros 60 s” (no FM note in the first 60 s) | The emulator doesn't run this game yet, or the music only starts after a screen the automatic Start doesn't get past. |
| “não achei música na abertura” (no music in the opening) | Only effects or silence in the first 60 s. |
| “o 68000 não escreveu na RAM do Z80…”, “nenhuma das escritas muda a música”, “nenhum byte da RAM escolhe a música” | The game asks for music in a way the analysis doesn't understand yet. |

> **Tip.** When the analysis fails, mark the game red in the Mega Drive catalog tab and send the CSV: the error message goes with it and helps teach the program this kind of driver.

## Mega Drive profiles

Profiles are .json files, one per ROM version. The converter looks in two places:

<!-- cols: 0.52,0.48 -->
| **Folder** | **What it holds** |
|---|---|
| perfis_megadrive (next to the program) | The profiles that ship with the converter, in every version (Windows and Linux). It also holds the catalog and a LEIA-ME on how to contribute. |
| Your profiles folder <br> Windows: %APPDATA%\MegaDriveAudioConverter\perfis_megadrive <br> Linux: ~/.config/MegaDriveAudioConverter/perfis_megadrive | Profiles made by the analysis and the ones you import. If the same game is in both folders, yours wins. |

**Mega Drive profiles…** button (Extraction tab):

<!-- cols: 0.30,0.40,0.30 -->
| **Option** | **What it does** | **When to use / tip** |
|---|---|---|
| Save this game's profile to share… | Saves the open game's .json wherever you choose (opens on the Desktop, with the right name). | Send it to the converter's maintainer or to a friend. |
| Export all my profiles… | Copies all your profiles to a folder. | Zip the folder and send it at once. |
| Import a profile I received… | Copies a received .json to your profiles folder. | Then just open the game's ROM. No folder hunting. |
| Open my profiles folder | Opens the folder in Explorer (or in the Linux file manager). | |
| Put this game's profile in the project folder | Only shows up when the program runs from source: copies straight to perfis_megadrive. | For the project maintainer. |

A profile is just data: anyone with a converter version that already understands that kind of game can import it without updating the program.

## Other versions of the same ROM

The converter recognizes the game by the cartridge code and the checksum stored in the ROM. A translation, a region patch or another revision has the same code but a different checksum. In that case the program tests the game's profile on that ROM (plays two songs for a few seconds): if they play, it uses the profile and says “Esta ROM é outra versão de …” (this ROM is another version of …); if not, it offers the analysis. The result is kept in versoes_testadas.json, in your profiles folder, and the same ROM is not tested again.

# 4. Mega Drive catalog

The **Mega Drive catalog** tab is a list of Mega Drive games where you mark whether each one worked in the converter. The list then becomes a spreadsheet (CSV) to send to the converter's maintainer: it shows which games need attention.

## The list

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Dot | Grey = not tested; green = works; red = doesn't work; yellow = analyzed, not heard yet. Click it to change (grey → green → red → grey). | Mark after listening to the previews. |
| Columns | Game name, franchise, region (W world, U USA, E Europe, J Japan, B Brazil, K Korea…), type (official, translation, prototype, unlicensed, homebrew…), ✓ when the game already has a profile, and the note. | Versions of the same game (revisions, regions) share one row. |
| Letters, Search, Type, Franchise, Status | Filter the list. Search looks in the name, the franchise and the note. | Status = only greens, only reds… |
| Right click | Set the color, write a note, link the open ROM to this game or remove the links. Double click also opens the note. | Write what happened: “black screen”, “song 85 noisy”… |
| Add game… | Adds a game that isn't in the list. | Games you added can be removed with the right click. |
| Footer | How many games work, don't work, are waiting to be heard and weren't tested. | |

## The ROM open in Extraction

The box at the top shows the Mega Drive ROM open in the Extraction tab (with its cartridge code and checksum) and which game of the list it is:

<!-- cols: 0.38,0.62 -->
| **Situation** | **What to do** |
|---|---|
| Recognized (link saved before, or file name equal to the catalog's) | Nothing: the game is selected in the list. |
| “looks like … Confirm?” | Click **Confirm** if it's the right game; otherwise select the right one and click **Link to the selected game**. |
| Not recognized (e.g. unreadable title in the cartridge) | Select the game in the list and click **Link to the selected game**. If it's not in the list, use **Not in the list…**. |

Once the ROM is linked, the catalog updates by itself: opening with a profile or a successful analysis turns the game yellow (not heard yet); a failed analysis turns it red, with the reason in the note. A green or red you marked is not undone by these updates — only an analysis that fails after a green turns the game red again. The next time the same ROM is opened, the link is made automatically.

## Export CSV

**Export CSV…** saves a spreadsheet (semicolon-separated; opens directly in Excel) with name, region, type, franchise, status, note, analysis error, cartridge code, checksum, title in the cartridge, ROM file and whether the game has a profile. By default only marked games go out; tick **Also export untested games** to take the whole list.

> **Tip.** Your marks are kept in your profiles folder (catalogo_status.json): updating the converter erases nothing. The catalog itself is the perfis_megadrive/catalogo_megadrive.json file that ships with the program.

# 5. Menus

## File menu

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| New project (Ctrl+N) | Clears the Conversion tab to start another song. Keeps the library and the output folder. | When switching songs without saving the previous one. |
| Open project… (Ctrl+O) | Opens an .mdcproj with every choice for a song and opens the song. If the library has patches different from the locked ones, it asks whether to update. | To go back to a song converted before. |
| Save project (Ctrl+S) | Saves the current choices to the .mdcproj and locks the FM patches used. | Whenever you finish or change something important. |
| Save project as… | Saves under another name. | To try variations. |
| Update locked patches from the library… | Shows the locked patches that differ in the library and lets you switch to the new ones. | When you improved a patch and want it in an already saved song. |
| Unlock this song's patches… | The song goes back to using the library patches (until saved again). | To redo the patches from scratch. |
| Decision history… | Summary of approvals, rejections, drafts and listens. File at %USERPROFILE%\.mdconv\decisoes.jsonl. | Curiosity; the basis for improving suggestions. |
| Exit | Closes the program (asks if a task is running). |  |

## Tools menu

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Converters and effects… (Ctrl+T) | Opens the Tools window, with one tab for each converter outside the MIDI + SF2 flow. See section 6. | AY/YM2203 VGM, chip effects, effects and voices as WAV, .tfi bank. |
| XGM size | **Maximum quality**: removes only what doesn't change the sound (repeated register writes, identical samples, silence at the end). **Balanced** (default): also sample tails below −42 dB and nearly identical samples. **Compact**: tails below −30 dB, no sample longer than 0.55 s, and copies of the same sample at different volumes (up to 6 dB) become one. | Applies to XGM, VGM and preview written after the change, extractions included (not to the .fur of a MIDI song). To shrink an XGM you already have, open it in the VGM music tab: you get *name_mode.xgm*, the original is not overwritten. The log shows how much was saved. E.g. Terry's theme (Garou) 409 KB → 392 KB (Balanced) → 257 KB (Compact). |

## Help menu

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Idioma / Language | Português or English. The first time, the program follows the Windows language. | The change applies when the program is reopened. The log and the reports are still in Portuguese. |
| About | Program and extraction version, supported sources, credits and licenses. |  |

# 6. Tools — converters and effects

The window opens from **Tools → Converters and effects…** (Ctrl+T) and can stay open next to the main window. Each tab has its own file list (Add… / Remove / Clear), output folder and options on screen; the program remembers everything. Progress and reports show up in the main window's log, and only one task runs at a time. The window can be resized: each tab's content scrolls and the action button (Convert, Prepare, Build bank) is always visible at the bottom.

## VGM music tab (AY / YM2203 / OPL / Mega Drive)

For music from the AY-3-8910 chip (Moon Patrol and other arcades, MSX, ZX Spectrum, Amstrad CPC…), from the YM2203 (Ghosts 'n Goblins and other arcades), from the OPL chips — YM3812, YM3526 and Y8950 (arcades such as Street Smart, AdLib/Sound Blaster cards) — and VGMs that are already Mega Drive music (YM2612 + SN76489: game rips, exports from DefleMask, Furnace, SMPSPlay…). Use the .vgm/.vgz files from vgmrips; the chip is recognized automatically. The music is translated command by command, with no MIDI and no patches to approve.

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| VGM / VGZ files | The files to convert. | Several at once. |
| Output folder | Where to save the XGM, VGM, .fur and preview of each. |  |
| Generate | **XGM**, **VGM**, **Furnace (.fur)** and **Preview (.wav)** boxes: only what is ticked is saved. | The same choice as in the Extraction tab. |
| Lock the tempo to the 60 Hz grid | Adjusts the tempo (up to 6%) so the rhythmic step lasts a whole number of frames. | A steady rhythm that “limps” in the XGM. |
| Start at the first note | Removes the silence before the first note; the loop follows. | On by default. |
| Loop — Choose: loop back to … when reaching … | Adds a loop to a VGM that has none or changes the one it has. “When reaching” cuts the song at that point (“end of song” = no cut). Times count from the start of the converted song. | VGMs without a loop (e.g. exported from a tracker). Check it in the preview; unchecked = the VGM's own loop. |
| PCM channel (Mega Drive VGM) | Which XGM PCM channel (CH1 to CH4) gets the DAC samples. | Default CH1. The others stay free for the game's sound effects. |
| Reference style — Copy from | Gives the song the technical characteristics of another one (XGM or Mega Drive VGM). Check what to copy: **Sample volume** (the peak matches the reference, one gain for all), **Fixed FM volume** (each instrument always at the loudest volume it already used), **Algorithm and feedback** of each FM channel and **LFO** (global and per-channel AMS/FMS; panning stays the song's). **Show** displays what the reference has. | E.g. a song extracted from the Neo Geo with the feel of a soundtrack made for the Mega Drive. The algorithm changes the timbre (the operators stay the song's own); fixed volume removes accents, echoes and fades. An XGM in the list produces a new XGM, without overwriting the original. |
| Destination of each channel — AY-3-8910 tab | For each channel (A, B, C of the 1st and 2nd AY): Automatic, PSG tone 1–3, FM 1–6 or Omit. Channels on Automatic take what is left. | E.g.: send the bass to FM even if it fits on the PSG, or swap channels. |
| Destination of each channel — OPL tab | The same for the 9 OPL channels and the rhythm mode bass drum and tom. | When automatic sends to the PSG a voice that sounds bad as a square wave. |
| Analyze the 1st file | Shows which channels play in the 1st file of the list and where automatic would send them. | Before choosing destinations. |
| All automatic | Sets every channel back to Automatic. |  |
| Convert | Converts every file in the list. Repeated destinations are warned about first. |  |

## Neo Geo (YM2610), options and destination folder

The tab also accepts **Neo Geo** VGM/VGZ files (YM2610 chip: The King of Fighters, Garou and other games from vgmrips). The music goes through the same conversion as the ROM extraction (section 3, “Neo Geo”), using the chip writes and the ADPCM samples that come inside the VGM itself. Useful for Neo Geo games the Extraction tab doesn't recognize yet, and to compare with the music taken from the ROM.

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Neo Geo options… | The same options as the Extraction tab: the song's PCM channels, hi-hats and cymbals on the PSG noise, ADPCM-B on FM 5, PSG overflow, maximum length and volume of the samples. Next to the button, a summary of what is in effect. | They are saved in the same place: changing them here changes them in the Extraction tab too. Keep the PCM channels of the game's voices free. |
| XGM size | Maximum quality, Balanced or Compact — the same as the Tools → XGM size menu (section 5), kept in sync with it. | Applies to every conversion in the tab, Neo Geo VGZ files included. Compact = much smaller XGM. |
| Convert — destination folder | Before converting, it asks where to save: **In the output folder** or **In a new folder inside it…** — then just type the name and the folder is created. **One folder per song** keeps each song's files apart. **Cancel** converts nothing. | One folder per game or per batch keeps everything organized. Names with < > : " / \ \| ? * are refused. |

<!-- cols: 0.31,0.69 -->
| **YM2610 part** | **Goes to** |
|---|---|
| FM (4 channels) | FM 1–4, with the frequency recalculated for the Mega Drive clock. Voices and panning as they are. |
| SSG (square wave) | PSG, through the AY-3-8910 converter; low parts on FM 5. |
| ADPCM-A (drums, effects) | XGM PCM on the channels chosen in the Neo Geo options, with each note's volume baked into the sample. |
| ADPCM-B | Pitched (instrument): FM 5. Unpitched (voice, effect): PCM. |
| Samples | They come inside the VGM (ADPCM-A and ADPCM-B data blocks). A VGM without them comes out with FM and SSG only; the log says so. |
| YM2610B or 2nd chip | The 2 extra FM channels of the YM2610B and the writes of a 2nd chip are left out (the log says so). |
! **Warning.** The XGM takes up to 63 samples per song. When the volume variations go past that, neighbouring volumes of the same sample become one, and every note keeps playing — the log shows how many variations were merged. This applies to the ROM extraction and to VGZ files.

> **Tip.** The vgmrips VGZ is recorded from the game running in MAME. If a song extracted from the ROM sounds different, convert its VGZ and compare the previews. On KOF '97's “Bloody (New Face Team)”, the comparison showed FM and ADPCM identical note for note.

<!-- cols: 0.32,0.68 -->
| **AY part (automatic)** | **Goes to** |
|---|---|
| Tones of channels A, B, C | PSG tones 1, 2, 3, with the same frequency and the converted volume. A part that goes below ~109 Hz goes entirely to FM, with a square-wave timbre. |
| 2nd AY chip | FM channels, also as a square wave. |
| Noise | PSG noise channel, at the same rate as the AY (clocked by PSG tone 3 when it is free). |
| AY automatic envelope | Recalculated 60 times per second as volume. |
| VGM loop | Kept in the XGM, the VGM and the .fur. |

<!-- cols: 0.32,0.68 -->
| **YM2203 part** | **Goes to** |
|---|---|
| FM channels (3 per chip) | YM2612 FM channels: the 1st chip on FM 1–3, the 2nd on FM 4–6. The voices go through as they are; the frequency is recalculated and the envelopes corrected for the clock difference. |
| SSG | PSG, the same way as the AY — only when it plays something. The destination table doesn't apply here. |
The YM2203 VGM keeps the exact timing of the original. The XGM follows the 60 frames per second grid of the SGDK driver: each note may land up to 8 ms early or late.

<!-- cols: 0.32,0.68 -->
| **OPL part (YM3812, YM3526, Y8950)** | **Goes to** |
|---|---|
| 2-operator FM channels (9) | YM2612 FM channels (6), with the modulator → carrier pair on operators 1 → 2. MULT, TL, feedback, envelope (with the rate correction: the OPL envelope runs ~3× faster at the same rate), KSR, KSL (into the TL at each note), tremolo and vibrato (LFO at 6 Hz) converted. |
| Voices left over (more than 6) | PSG tones, as a square wave, with the OPL envelope calculated frame by frame — only the ones that don't go below ~110 Hz; the low and most important ones stay on FM. Whatever doesn't fit is left out (the log says so). |
| OPL2 waveforms | Sine as it is. Half-sine and absolute sine (and pulse) approximated with the 2nd operator pair (3 → 4) playing the 2nd or 4th harmonic. |
| Rhythm mode | Bass drum and tom as voices; snare, cymbal and hi-hat on the PSG noise. |
| Y8950 ADPCM | Not converted (the log says so). |

<!-- cols: 0.32,0.68 -->
| **Mega Drive VGM** | **Goes to** |
|---|---|
| FM and PSG writes | Go through as they are, grouped per frame (like SGDK's xgmtool). Timers and DAC registers are dropped: the XGM driver handles them. |
| DAC samples (data blocks, compressed or not, played by stream or byte by byte) | XGM PCM samples (8-bit, 14 kHz) on the chosen PCM channel; each stream stop becomes “stop the channel”. Up to 63 different samples. |
| FM channel 6 playing FM notes together with samples | Silent in the XGM (FM 6 is the DAC); the log says so. |
The tab also accepts a **ready-made XGM** (from SGDK, xgmtool or another program): it becomes a VGM, a .fur and a preview. The XGM is only rewritten if you choose another loop. In the .fur, XGM PCM channels 3 and 4 go to PCM 2 (Furnace has 2 sample channels on the YM2612); the log says how many hits were merged.

## Chip effects tab (AY)

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Files | Short AY-3-8910 VGMs, one effect per file. | Effects generated by the chip (jump, shot, coin…), faithful and without samples. |
| Free PSG channels / Free FM channels | The channels the game's music leaves free for effects. The tones take the checked PSG tones, in order; whatever doesn't fit goes to the checked FM channels, as a square wave. | Default PSG 1–2 and FM 4–5. With no PSG checked, the effect goes entirely to FM. |
| Convert | Saves, for each effect, a .vgm, a preview and a .c for SGDK. See section 14. |  |

## Sound effects and voices tab (WAV)

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Files | WAVs of sound effects and voices, at any rate and resolution. | Effects and voices that come out “hoarse” in a plain conversion. |
| Driver rate | Output rate (14,000 Hz = XGM v1). | 14,000 for XGM v1. |
| Slightly compress the dynamics | Brings the quiet parts closer to the loud ones to use more 8-bit levels. | Recommended. |
| Keep the relative volume | Same gain for every file (the loudest reaches the maximum). | Unchecked: each one at maximum, less hiss. |
| Prepare | Saves 8-bit mono WAVs ready for rescomp and previews in the previa subfolder. |  |

## .tfi patch bank tab

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Folder with the .tfi files | .tfi files (TFM Music Maker), subfolders included. | Once, or when you get new .tfi files. |
| Bank folder | Where to save the bank (preferably empty). |  |
| Build bank | Reads them all, drops duplicates and saves the bank. At the end, the Conversion tab's Ready-made patch bank field points to it. | Thousands of patches take a few minutes. |

# 7. Conversion tab — Files box

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| MIDI | The song (.mid): from the Extraction tab, GBA Mus Ripper or a regular MIDI (General MIDI). | The loopStart/loopEnd markers, when present, define the loop. |
| SoundFont (.sf2) | The game's instruments and samples. Empty = the program's default General MIDI bank. | Use the SF2 from the same game as the song. For a regular MIDI without a SoundFont, leave it empty. |
| Patch library | Folder of the approved FM patches (one file per patch). An approved patch applies to every song that uses the same SF2 instrument. | GBA: one folder just for the game. CPS1: the extraction's biblioteca_megadrive folder. |
| Ready-made patch bank | Folder of the bank built from the .tfi files (optional). | Leave empty to not use it. |
| Output folder | Where the preview, the candidates (ajustes_fm) and the exported files go. | One folder per song keeps everything organized. |
| Browse… | Opens the picker for the field next to it. |  |
| Open song | Reads the MIDI and the SF2, builds the arrangement and fills the tabs. | Also reloads. |
> **Tip.** The program remembers the last library, bank and output folder used.

## MIDI without a SoundFont

A regular MIDI (General MIDI, downloaded from the internet or made in an editor) doesn't carry the instruments. Leave the SoundFont field empty: the program uses its own default General MIDI bank:

- **Drums** (channel 10): a kit with the 47 General MIDI pieces (kick, snare, toms, hi-hats, cymbals, Latin percussion…). They become PCM, and hi-hats and cymbals can go to the PSG noise, as in any song.
- **Instruments**: the 128 General MIDI programs, with their names (Acoustic Grand Piano, Finger Bass…), as simple waveforms for each family. They start as provisional: generate candidates and approve the FM patches as usual.
- A patch approved for a General MIDI program applies to every MIDI without a SoundFont that uses that program (with the same library).
The bank is generated the first time and is stored at %USERPROFILE%\.mdconv\gm_padrao_v1.sf2.

## SoundFont check

When opening the song, the program checks whether the SoundFont matches a General MIDI MIDI. If the drum kit doesn't fit, it is replaced by the default kit and a message says so; the other instruments still come from the SoundFont.

<!-- cols: 0.41,0.59 -->
| **The program replaces the kit when…** | **Example** |
|---|---|
| the SoundFont has no drum kit (bank 128) | An instruments-only SF2. |
| the “kit” is the Oki samples of a CPS1 game | A Street Fighter Alpha MIDI with the SF2 extracted from Street Fighter II: the drums would play the fighters' voices and hits. |
| more than 30% of the pieces the song uses are missing | Incomplete kit. |
| every piece plays the same sample | A single sample, transposed. |
If the instruments also come from an extracted game, the message suggests leaving the SoundFont field empty. MIDIs from the Extraction tab and GBA Mus Ripper skip this check: the game's own SoundFont is the right one.

# 8. Tab 1 — Instruments

On the left, the song's instrument table. On the right, the panel of the selected instrument.

## Instrument table

<!-- cols: 0.21,0.79 -->
| **Column** | **Meaning** |
|---|---|
| Instrument | Bank:program and preset name in the SF2. |
| Channels | MIDI channels that use the instrument (C1 to C16). |
| Notes | How many notes it plays in the song. |
| Role | Role in the arrangement: bass, melody, harmony, echo or drums. Sets the priority when channels run out. |
| Destination | FM, PSG, PCM, or FM + PSG (plays on FM and overflows to the PSG in the busiest passages). |
| Chip channel | Which Mega Drive channels the instrument played on in the last conversion, with the share (e.g. “FM1 70% · FM4 30%”). Shows up after “Apply and redo the arrangement” or a preview. |
| FM patch | approved (green) · approved (draft) · provisional (yellow: no patch yet, plays with a neutral sound). The padlock means a patch locked in the project. Drums (PCM) and PSG don't need a patch. |

## “Generate FM candidates” panel

<!-- cols: 0.21,0.43,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Search | Fast (~30 s to 2 min), Normal or Full (slow). More time = more combinations tested. | Normal most of the time. Full for an instrument that didn't turn out well. |
| Max feedback | Feedback limit (0 to 7). 6 and 7 tend to hiss at the end of notes. | Default 5. |
| Allow detune | Lets the search slightly detune the operators against each other (chorus effect). | Strings, pads, choirs, sections. |
| Include candidates from the bank | Searches the ready-made patch bank for the closest ones (testing octaves), adjusts them and shows them too. | Whenever there is a bank. |
| Bank only | Skips the search from scratch (~15 s per instrument). | A quick first pass. |
| Include similar patches I already approved | Patches approved for similar sounds come in as candidates. | Leave checked. |
| Generate candidates | Creates the candidates for the selected instrument and an A/B WAV for each. |  |
| ⚡ Automatic draft | Generates candidates and approves the best one for every provisional FM instrument, marked as a draft. Never picks a rejected one. | To get the whole song playing quickly. |

## Candidate list and buttons

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Candidate list | Number, origin (search from scratch, bank or library), algorithm, feedback, MULs and cost. The approved one shows in bold with ✔ APPROVED. | Double-click to listen. |
| ▶ Listen A/B | For each test note, first the original, then the FM. | Compare timbre, attack and tail. |
| ✔ Approve selected | Saves the candidate to the library (replaces the previous one; removes the draft mark). | When in doubt, approve and compare in the preview. |
| ✖ Reject | Marks the candidate as bad; the automatic draft doesn't pick it. | Candidates that hiss. |

## Patches locked per song

- When the project is saved, the FM patches the song uses are stored in the .mdcproj: approving or changing patches in other songs doesn't change a finished song.
- When the project is opened, if the library has different versions, the program asks whether to update.
- File menu → Update locked patches… / Unlock this song's patches….

# 9. Tab 2 — Arrangement

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Drums as PCM | Plays the drums with samples; FM 6 becomes the sample channel (5 FM left). | Leave checked. |
| Song PCM channels (CH1–CH4) | Which of the 4 XGM PCM channels the song's drums may use. Unchecked ones are left free for the game's effects. | Default CH1 and CH2. |
| PSG tone channels (PSG1–PSG3) | Which PSG tones the song may use. Notes that would go to an unchecked one stay on FM or go to the other PSGs; whatever doesn't fit shows up in the report. | All checked by default. Uncheck if the PSG buzzes or gets in the way (common on low notes, near 110 Hz). |
| FM channels | Automatic (default), Fixed per part or Note by note. | Automatic. |
| Lock the tempo to the 60 Hz grid | Adjusts the tempo (6% at most) so the rhythmic step lasts a whole number of frames. | A steady rhythm that seems to “limp”. |
| Start at the first note | Removes the silence before the first note; the loop follows. | On by default. |
| Hi-hats and cymbals on the PSG noise | The metallic pieces play on the PSG noise instead of PCM. | Many cut PCM hits, or to save ROM. Unchecked, the song doesn't use the noise channel. |
| Vibrato (m4a modulation) | Recreates the vibrato requested by the MIDI, 60 times per second. | Leave checked. |
| Drums × rest balance | Automatic: measures the ratio in the original and lowers FM and PSG to match it. Manual: you choose the attenuation in dB. | Almost always Automatic. |
| Apply and redo the arrangement | Applies the options and shows the updated report. |  |

## FM channels: fixed per part or note by note

- **Note by note**: each note goes to any free channel. Loses fewer notes in busy songs, but the patch is reloaded and the tail of the previous note is cut.
- **Fixed per part**: melody, bass and the busiest parts get their own channel; echoes and short parts share what is left.
- **Automatic**: converts both ways and keeps the one that loses fewer notes. The report shows the comparison.

## The report

- role / prio.: bass (90) and melody (88) are the most protected; echoes (30) give way first.
- destination / reason: where the part plays and why.
- capacity and demand: how many voices the Mega Drive has and for how long the song asks for more than that.
- shortened / omitted: what didn't fit — and at the end, every changed note with time and reason.
The report and the log are written in Portuguese, in both languages of the interface.

# 10. Tab 3 — Loop

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Mode — Automatic | Uses the MIDI's loopStart/loopEnd markers. Without a marker, if the song ends “cut off”, it estimates that it goes back to the first note. | Default. |
| Mode — Only with marker | Without a marker, the song plays once and stops. | To not rely on the estimate. |
| Mode — No loop | Plays once, even with markers. | Jingles, victory, game over. |
| Current loop | Where the song loops back from, how far it goes and the source: marker, estimated (⚠) or manual. |  |
| Loop start at bar / Use this bar | Chooses the bar the song goes back to. | When the estimated return is wrong. |
| Back to detection | Undoes the manual choice. |  |
| ▶ Listen to the seam | Plays the end of the song followed by the start of the loop — what the game will do when it repeats. | Whenever the loop is estimated or manual. |

# 11. Tab 4 — Preview and export

## Preview

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Generate preview | Converts and renders the whole song to a WAV and plays it. | After approving patches or changing the arrangement. |
| ▶ Play / ■ Stop | Plays the last preview again / stops the sound. |  |
| FM emulator | Nuked-OPN2 (cycle-accurate, Mega Drive 1 mode, more accurate) or Built-in emulator (faster). | Only changes the preview; the exported files are the same. |

## Export

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| XGM v1 (SGDK) | The game file: FM, PSG and the drums on the chosen PCM channels. | Always, for the game. |
| VGM 1.71 | File for players and emulators; the drums are pre-mixed. | To listen. Don't use it in rescomp. |
| Furnace 0.6.8.3 (.fur) | Furnace project with the same layout as the XGM. See section 12. | To edit. |
| File name / Title / Game | Base name of the files and information stored in the VGM. | Optional. |
| Export | Saves the checked formats and verifies each file by reading it back. |  |
| Open output folder | Opens the folder in Explorer. |  |

## What shows up in the result

- XGM size (samples + music), length and loop point.
- PCM channels used by the music (the others are free for the game) and locked patches.
- “validado: … idêntico quadro a quadro ao fluxo da prévia” — the file was read back and matches the preview frame by frame.
- Warnings: provisional instruments, estimated loop, clipped drum samples.

# 12. The song in Furnace

The .fur file opens in Furnace 0.6.8.3 (and newer versions). It holds exactly what goes into the XGM. It comes from two paths: the Conversion tab export and, since 0.11.1, **every direct conversion** (Extraction tab for games with direct output and the Tools VGM music tab), next to the XGM and the VGM.

## Song from the Conversion tab (MIDI + SF2)

<!-- cols: 0.19,0.81 -->
| **In Furnace** | **What you will find** |
|---|---|
| System | YM2612 DualPCM (FM 1 to 5 + PCM 1 and PCM 2) and SN76489 (PSG 1 to 3 and Noise). Without PCM, YM2612 with 6 FM channels, set up like the Mega Drive 1's. |
| Instruments | FM …: the approved patches. PSG …: ADSR volume macro. Bateria …: sample instrument with a note map. Ruído …: volume macro with the piece's envelope. |
| Tempo | Each row lasts at most one frame (1/60 s); Furnace's “virtual tempo” (N/D, up to 255) is calculated to play at the MIDI's exact speed, at any resolution. Tempo changes: FDxx. |
| Effects | E5xx pitch bend · 04xy + E4xx vibrato · 08xy pan · EDxx delay · ECxx cut · FDxx tempo · 0Bxx loop jump · 0D00 early pattern end. |
| Volume | FM from 00 to 7F (each step = 0.75 dB); PSG from 0 to F. |
| Note end | OFF on FM; REL (===) on the PSG. |

## Song from the direct conversions

<!-- cols: 0.19,0.81 -->
| **In Furnace** | **What you will find** |
|---|---|
| System | The same (YM2612 DualPCM + SN76489, or 6 FM without PCM). |
| Tempo | One row per frame: 60 rows per second, speed 1, 240-row patterns (4 s). It is the exact timing of the XGM. |
| FM | Each note uses the channel's voice at that moment as its instrument (the same registers). Carrier volume in the volume column; fine pitch in E5xx; a larger pitch change without a new attack becomes a legato note (EA01); pan in 08xy; note end as OFF. |
| PSG and noise | Followed frame by frame: a note when the volume leaves silence, a new note at each pitch change, volume in the volume column. Noise: mode in 20xy and rate by the note. |
| Samples | A drum instrument with one key per sample, on PCM channels 1 and 2 (XGM PCM channels 3 and 4 go to PCM 2; the log says so). |
| Loop | 0Bxx at the same point as the XGM. |
> **Tip.** On the PSG, notes show 2 octaves below how they sound: it is Furnace's convention for the SN76489.

! **Note.** Furnace mixes the chips about 8 dB quieter than the converter's preview; the balance between FM, PSG and drums is the same. In direct conversions the patterns are dense (one row per frame): faithful, but less comfortable to edit than a hand-made module.

# 13. Log, cancel and generated files

## Log panel

<!-- cols: 0.21,0.42,0.36 -->
| **Control** | **What it does** | **When to use / tip** |
|---|---|---|
| Progress bar | Moves while a task runs. |  |
| Cancel | Stops the current task at the next step. |  |
| Log (text) | Everything the program did: files read, steps, approvals, locks, channels and errors (in Portuguese). | Copy this text when reporting a problem. |
> **Tip.** The Extraction tab has its own log and progress bar. The Tools window uses the main window's log.

## Files in the output folder

<!-- cols: 0.26,0.74 -->
| **File** | **What it is** |
|---|---|
| name.xgm | The song for the game (SGDK, XGM v1). |
| name.vgm | The song for players. |
| name.fur | The Furnace project (also from direct conversions). |
| name_previa.wav | The song preview. |
| name_exportacao.txt | Export summary (Conversion tab): loop, layout, locked patches and every changed note. |
| name_emenda_loop.wav | The loop seam (Listen to the seam button). |
| ajustes_fm/ | Candidates for each instrument: A/B WAVs and patches.json. |
| name.c (effects) | The chip effect for SGDK: table of writes and the _play, _update and _stop functions. |
| name.mdcproj | The project (wherever you save it): the song's choices and locked patches. |

# 14. Using it in the game (SGDK)

In the resource file (.res):

```
XGM song001 "music/song001.xgm" -1
```

In the code:

```
XGM_setForceDelayDMA(TRUE);    // once, at startup
XGM_startPlay(song001);
XGM_setLoopNumber(-1);         // repeats forever
```

- The music only uses the checked PCM channels (default CH1 and CH2). The game's effects use the others.
- The song's samples take XGM ids 1 to 63; the game's effects should use ids from 64 on.
- The files are NTSC (60 frames per second).
- XGM_setForceDelayDMA(TRUE): the Z80 needs the bus to write to the PSG; with this call the PCM doesn't glitch during sprite DMAs.
- PCM priority: a new sound replaces the one playing on the same channel if its priority is greater or equal. The song's drums use 3 on their channels.

## Chip effects (.c)

Chip effects don't go through the XGM: the 68000 plays them, writing straight to the chips every frame.

```
#include "sfx_12_tiro_do_carro.c"   // or compile the .c with the project

sfx_12_tiro_do_carro_play();         // triggers
// in the main loop, once per frame (after SYS_doVBlankProcess()):
sfx_12_tiro_do_carro_update();
sfx_12_tiro_do_carro_stop();         // silences it at once (continuous effects)
```

- PSG: the 68000 writes straight to the PSG port (0xC00011), without requesting the Z80 bus.
- FM: the writes go through YM2612_writeRegSafe, which requests the Z80 bus for a moment. If you hear clicks in the PCM when an FM effect plays together with a voice, keep that effect on the PSG only.
- The music (on the Z80) and the effects (on the 68000) don't know about each other: if they use the same channel, one erases the other. Choose effect channels outside the ones the music uses (Effect channels… or the Chip effects tab).
- An FM effect replaces the channel's voice with the square wave; if the music uses that channel, it may sound wrong until it rewrites the instrument.
- Continuous effects (space plant, flying UFO) repeat until _stop() is called.

## Sound effects and voices (PCM)

Tools → **Sound effects and voices (WAV)** tab. The sound comes out “hoarse” in a plain conversion for three reasons, and the tool handles each:

<!-- cols: 0.47,0.53 -->
| **Problem** | **What the tool does** |
|---|---|
| Highs above half the new rate (aliasing) turn into harsh hiss | High-quality anti-aliasing filter along with the resampling. |
| Low volume: in 8 bits, a sound peaking at 30% uses only ~40 of the 256 levels | Normalizes the peak (−0.5 dB) and, optionally, compresses the dynamics slightly. |
| DC offset and inaudible lows waste levels and click | High-pass filter at 30 Hz. |
```
WAV sfx_jump "sfx/jump.wav" XGM
```

## ROMs larger than 4 MB

The 68000 sees 4 MB of cartridge. Beyond that (flashcarts that accept up to 15 MB or more), the game uses bank switching (SSF mapper, in 512 KB pages). The XGM driver reads the music and the samples straight from the ROM while playing: keep the songs and samples in the fixed area (the first 4 MB) and use the switchable pages for graphics, or map the song's page before XGM_startPlay and don't switch while it plays. On a manufactured cartridge, more than 4 MB requires a mapper chip on the board.

# 15. Common problems

<!-- cols: 0.35,0.65 -->
| **Symptom** | **What to do** |
|---|---|
| CPS1: “ROM de som não encontrada” (sound ROM not found) | The zip is incomplete or is a clone without the parent zip next to it. The message lists the missing file. |
| GBA: “Tabela de músicas … não encontrada” (song table not found) | The game uses its own sound engine. Not supported yet. |
| Neo Geo: “programa de som do Neo Geo não reconhecido” (sound program not recognized) | The game uses another sound program or the M1 ROM is encrypted. The ones from KOF 94 to 98 and Garou are recognized today. |
| XGM too big (hundreds of KB) | Almost all of the size is PCM samples. Tools → XGM size → Compact and convert again; listen to the preview. For a Neo Geo song, also Neo Geo options… (0.5 s maximum length, 12 dB steps, cymbals on the noise). |
| Neo Geo: very slow extraction | Normal: 20 to 80 minutes per game. Select only the songs you want. |
| Neo Geo: songs too big for the ROM | Neo Geo options…: shorter maximum length (0.5 s), 12 dB volume steps, cymbals on the noise. Or take fewer songs. |
| “sem loop nem fim em 300 s” (no loop or end in 300 s) | The song didn't repeat or end in that time (credits, ambience, or a loop longer than 150 s). Listen to the preview. |
| Chip effect silent or cut off in the game | Another effect (or the music) uses the same channel. Use Effect channels… to separate them. |
| Mega Drive: “Jogo de Mega Drive ainda sem perfil” (no profile yet) | Accept the automatic analysis. If it fails, mark the game red in the Catalog and send the CSV. |
| Mega Drive: “no FM note in the first 60 s” | The emulator doesn't run this game yet (or the music starts after a screen the automatic Start doesn't get past). Mark it red in the Catalog. |
| Mega Drive: “Esta ROM é outra versão de …” (another version) | Normal: the ROM is a translation, a patch or another revision, and the profile was tested on it and works. |
| Mega Drive: the list has sound effects or numbers that don't play | The automatic analysis list may have leftovers: numbers that play nothing are skipped during extraction. Listen to the previews. |
| Mega Drive: the Catalog didn't recognize the game | Select the game in the list and click Link to the selected game (or Not in the list…). |
| Automatic draft taking too long | Use Fast search. |
| High hiss at the end of notes | Max feedback 4 or 5. For strings and pads, check Allow detune. |
| Instrument sounding “neutral” | It is provisional: generate candidates and approve one. |
| I improved a patch, but the saved song didn't change | Locked patch: File → Update locked patches…. |
| PSG buzzing or getting in the way of the music | Arrangement tab: uncheck the PSG tone channels that sound bad (or all of them) and click Apply and redo the arrangement. |
| Missing notes | See in the report which parts lose notes (usually echoes in busy passages). |
| Drums playing voices, hits or wrong sounds | The SoundFont is from another game. Leave the SoundFont field empty (default General MIDI bank) — the program already swaps the kit by itself when it notices. |
| I don't have the MIDI's SoundFont | Leave the field empty: the program uses the default General MIDI bank. |
| Drum hits cut off | Check one more PCM channel for the music (taking one from the game). |
| Drums too loud or too quiet | Arrangement tab: uncheck Automatic and adjust the attenuation. |
| The song loops back to the wrong place | Loop tab: listen to the seam and choose the bar. |
| Error loading the emulator | Choose “Built-in emulator” and send the message from the log. |
| A steady rhythm that seems to “limp” | Check Lock the tempo to the 60 Hz grid. |
| Sound effect or voice “hoarse” in the game | Run the original WAV through Tools → Sound effects and voices (WAV). |
| I can't find the VGM conversions in the File menu | Since 0.11.1 they are in Tools → Converters and effects… (Ctrl+T). |
| The window is still in the other language | The language changes when the program is reopened (Help → Idioma / Language). |

# 16. Limitations and credits

- Exports XGM v1 only, NTSC only.
- XGM v1 PCM: 8 bits, ~14 kHz, no per-note volume, up to 4 channels and 63 samples per song.
- The SSG-EG effect of some .tfi patches is not reproduced yet.
- The preview simulates the chip; the hiss at low volumes and the board's filter only show up on hardware.
- A loop without a marker is estimated; check the seam.
- PSG noise: one hit at a time.
- Default General MIDI bank: the instruments are simple waveforms (a reference for the FM patches), not instrument recordings; the drum kit is synthesized.
- CPS1 extraction: 32 games; no QSound and no CPS2/CPS3. GBA extraction: MP2k only.
- YM2203 VGM: the XGM stays on the 60 Hz grid; channel 3 special mode is not converted.
- OPL (YM3812, YM3526, Y8950): the OPL2 waveforms are approximated; with more than 6 voices, the extra ones go to the PSG as a square wave; the Y8950 ADPCM is not converted.
- AY-3-8910: a single noise for the 3 channels; the envelope is sampled 60 times per second (the “buzzer” is not reproduced); samples played through the volume register (digidrums) disappear; the YM2149 and the AY8930 are treated as a regular AY; stereo is lost.
- Nemesis: the K005289 is approximated on FM (4 harmonics per waveform); the VLM5030 voice is not converted.
- Neo Geo: only the KOF 94 to 98 and Garou sound programs; encrypted M1 ROMs are not read; the ADPCM samples become 8-bit PCM at 14 kHz and use at most the chosen PCM channels (other notes are cut by the newest); pitched ADPCM-B is approximated on FM 5; songs without a loop are recorded up to 300 s.
- CPS1 uses up to 8 FM channels; the Mega Drive has 5 or 6.
- Mega Drive: each game needs a profile; the automatic analysis is experimental and doesn't understand every sound driver yet (e.g. EA's, in Road Rash; Gunstar Heroes'). Its list may include effects or numbers without music. In the XGM, the game's PCM goes to PCM channels 1 and 2.
- The program runs on Windows (8.1, 10 and 11, 64-bit) and Linux (x64: AppImage, folder or Arch package). How to build each one is in COMPILAR.md, in the project folder.
- English interface: the window is translated; the log, the arrangement report, the exported .txt files, song names and error messages from the converter are still in Portuguese.

## Credits and licenses

- Mega Drive Audio Converter: free, open-source software.
- CPS1 extraction: based on VGMTrans — zlib license (mdconv/extract/LICENSE-VGMTrans.txt).
- Musashi (68000 emulator) © Karl Stenerud — MIT license. The Z80 is emulated by the converter's own code.
- Nuked-OPN2 © Alexey Khokholov (Nuke.YKT) — GNU LGPL 2.1 or later; shipped as a separate library, with the source code and the license alongside the program.
- Memory maps and wiring of the sound boards (Ghosts 'n Goblins, Nemesis, Neo Geo, Mega Drive) checked against the MAME drivers, used as documentation. Moon Patrol: disassembly from computerarcheology.com.
- TFI format: TFM Music Maker (Shiru). XGM format and driver: SGDK (Stephane Dallongeville). .fur format: Furnace (tildearrow). GBA MIDI + SF2 conventions: GBA Mus Ripper.
