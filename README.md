# PoE 2 Leveling Helper

A lightweight, always-on-top leveling overlay with voice callouts for Path of Exile 2. It automatically updates your on-screen build notes, boss rewards, and mechanic reminders every time you enter a new zone. Completely read-only and ToS-safe—it only reads your Client.txt log file and never touches or sends information to the game.

---

## Features

* **Standalone Windows Executable:** Launch directly via `PoE2-Leveling-Helper.exe` with no Python installation required (or run from source via `main.py`).
* **Real-Time Log Watching (`Client.txt`):** Automatically detects zone changes as you progress through the campaign without memory reading or screen-scraping overhead.
* **Custom JSON Build Guides:** Load any `.json` guide file on the fly via the **Load Guide** button, supporting custom HUD notes, TTS callouts, vendor regex strings, and level/zone triggers.
* **Spoken TTS Callouts:** Hands-free audio alerts when entering campaign zones (with silent handling for endgame Atlas maps and hideouts).
* **Click-Through Lock Mode:** Toggle between unlocked configuration mode (drag, resize, adjust background opacity, switch guides) and locked HUD mode (frameless, transparent-for-input overlay that never blocks in-game clicks).
* **Persistent Settings:** Automatically saves window position, dimensions, background opacity, and lock state to `overlay_settings.json`.

---

## Quick Start (Standalone `.exe`)

1. Set **Path of Exile 2** to **Windowed** or **Windowed Fullscreen** mode (required for always-on-top overlays to render over the game).
2. Make sure `guide.json` is in the same folder as `PoE2-Leveling-Helper.exe` (or select a custom `.json` guide after launching).
3. Double-click **`PoE2-Leveling-Helper.exe`** to open the overlay.
4. Drag and resize the overlay window while unlocked, adjust the background transparency slider, and click **Load Guide** if switching builds.
5. Press **`F11`** to lock the overlay into click-through HUD mode before playing.

---

## Running from Source (Optional)

1. Ensure **Python 3.10+** is installed on Windows.
2. Clone the repository and install dependencies:
   ```bash
   git clone [https://github.com/ConcernedKoala/PoE-Leveling-Helper.git](https://github.com/ConcernedKoala/PoE-Leveling-Helper.git)
   cd PoE-Leveling-Helper
   py -m pip install -r requirements.txt
