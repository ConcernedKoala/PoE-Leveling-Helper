# PoE 2 Leveling Helper

A lightweight, always-on-top PyQt6 desktop overlay and Text-to-Speech (TTS) companion for **Path of Exile 2**. It tails your `Client.txt` log file in real time to detect zone transitions and automatically displays build-specific HUD reminders, quest boss rewards, and league mechanic loot alongside spoken audio cues.

---

## Features

* **Real-Time Log Watching (`Client.txt`):** Automatically detects zone changes as you progress through the campaign without memory reading or screen-scraping overhead.
* **Custom JSON Build Guides:** Load any `.json` guide file on the fly via the **Load Guide** button, supporting custom HUD notes, TTS callouts, vendor regex strings, and level/zone triggers. NOTE: You can build the json file using the provided templats "Guide.json" and "Witch.json". Just provide the target build url and the file to your preferred AI agent, and ask it to build the json.
* **Spoken TTS Callouts:** Hands-free audio alerts when entering campaign zones (with silent handling for endgame Atlas maps and hideouts).
* **Click-Through Lock Mode:** Toggle between unlocked configuration mode (drag, resize, adjust background opacity, switch guides) and locked HUD mode (frameless, transparent-for-input overlay that never blocks in-game clicks).
* **Persistent Settings:** Automatically saves window position, dimensions, background opacity, and lock state to `overlay_settings.json`.

---

## Project Structure

```text
PoE-Leveling-Helper/
├── main.py             # Entry point, global hotkeys, and event wiring
├── overlay_ui.py       # PyQt6 frameless overlay window, styling, and settings persistence
├── guide_parser.py     # JSON guide loader and zone matching logic
├── log_watcher.py      # Path of Exile 2 Client.txt log tailer
├── tts_engine.py       # Background Text-to-Speech worker thread
├── guide.json          # Default campaign & build leveling guide
└── requirements.txt    # Python dependencies
