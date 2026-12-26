# SecureTube

> **Private local YouTube-style video player**
> Thumbnail cards, search, categories, "Up Next" queue, themes, and isolated website browsing.
> *All videos, thumbnails, and settings stay on your computer only — no accounts, tracking, or ads.*

---

**English** | [Русский](README_RU.md)

---

**Default password:** `giganiga67` *(formerly privplayer)*
> You can change it in: **Settings → Security → Password**

---

## Quick Start (Windows 10/11)

**Requirements:** Python 3.9–3.12 ([python.org](https://www.python.org/), make sure *Add Python to PATH* is checked).
*Internet is required only for the initial installation of dependencies.*

| What you need | What to run |
| :--- | :--- |
| **Just try it** (no build) | `run.bat` |
| **Build EXE**, install, create shortcuts | `build_exe.bat` |
| **Single `SecureTube.exe` file** (instead of a folder) | `build_exe.bat onefile` |
| **Shortcut** for an already installed app | `make_shortcut.bat` or *Settings → Desktop shortcut* |
| **Uninstall** (user data is kept) | `uninstall.bat` |

> **Note:** `build_exe.bat` builds the app and copies it to `%LOCALAPPDATA%\Programs\SecureTube` (the service `_internal` folder is hidden), creating shortcuts on the Desktop and in the Start menu. The default mode starts faster than `onefile`, which needs time to unpack on every launch.

---

## Extensions (Themes and Accents)

The **Extensions** section in the sidebar includes:
* **70+ themes:** dark, light, AMOLED, retro, brutalism (0px radius), "bubble" (24px radius), and more.
* **20+ accents:** recolor the interface on top of any selected theme.
* Applied instantly without restarting and saved automatically.
* Includes a dark/light filter and a "Random theme" button.

### Customization Features
* **Safety:** extensions are plain JSON files with no code. They only change colors and corner radii and have no access to videos or data.
* **Custom theme:** just specify 4 colors (`bg`, `text`, `accent`, `accent2`); the rest are derived automatically.
* **Management:** "Install from file", "Open folder", and "Refresh" buttons are on the "Management" tab.
* **Persistence:** your own files are stored in `%LOCALAPPDATA%\SecureTube\ext` and survive app updates.
* **Preview:** all themes are shown in `docs/themes_preview.png`.

---

## Sites: Safe Browsing

The **Sites** section in the sidebar lets you add websites via a catalog or by URL. They open in a built-in isolated browser (Chromium / QtWebEngine).

**Safe access architecture (MCP connectors):** each site is described by a manifest with explicit permissions (`extensions/sites/*.json`). When adding a site, the app asks you to confirm its permissions.

### Security Guarantees
* **Strict domain policy:** data is loaded only from approved domains. Third-party CDNs, ads, and trackers are blocked. The **Shield** button lets you manage blocks.
* **HTTPS only:** `http://` is automatically upgraded to `https://`. Blocked: `file:`, `javascript:`, `data:` schemes, credentials in URLs, non-standard ports, IP addresses, local networks (`localhost`, `192.168.*`), and homograph attacks.
* **Full isolation:** each session uses an in-memory isolated profile (cookies and cache are wiped on close). The tab closes when minimized or locked.
* **Leak protection:** camera, microphone, geolocation, notifications, downloads, WebGL, clipboard, and plugins are disabled. `DNT` and `Sec-GPC` headers are enabled by default.

---

## Core Features

* **Adding videos:** "＋ Add video" button, "Folder" button, or drag-and-drop files/folders. Duplicates are skipped automatically.
* **Cards:** thumbnail generation (~10% into the video), title, duration, date, and categories.
* **Library:** search, 7 sort options, category management, favorites.
* **Player:** click-to-seek, volume and playback speed (0.5x–2x), fullscreen with auto-hiding controls, playback queue, position memory.
* **Security:** password protection (scrypt), 24-hour lockout after 3 failed attempts, idle auto-lock, screen-capture protection.

### Keyboard Shortcuts

| Keys | Action |
| :--- | :--- |
| `Space` / `K` | Pause / Play |
| `←` / `→` | Seek ±5 sec |
| `J` / `L` | Seek ±10 sec |
| `↑` / `↓` | Volume |
| `M` | Mute / Unmute |
| `F` | Fullscreen |
| `N` / `P` | Next / Previous video |
| `0`–`9` | Jump to 0–90% of the video |
| `Q` | Playback queue |
| `Esc` | Back / Exit fullscreen |
| `Ctrl + O` | Add video |
| `Ctrl + F` | Search |
| `Ctrl + B` | Toggle sidebar |
| `Ctrl + L` | Lock the app |
| `Ctrl + H` | Hide from screen capture |

---

## Data Layout

All user data is stored separately from the executable files:

```text
%LOCALAPPDATA%\SecureTube\
├── core\
│   ├── kk.bin      # Master key (protected by Windows DPAPI)
│   ├── st.dat      # Login state (HMAC)
│   ├── lib.xt      # Encrypted library
│   └── cfg.xt      # Encrypted settings
├── cache\          # Encrypted thumbnails (<id>.xt)
└── media\          # Anonymized video copies (<id>.mp4)
```

---

## Protection Model

1. **Data encryption (AES-256-GCM):** the key is generated on first launch, unique to each PC, and protected by Windows DPAPI.
2. **Isolation:** moving the data folder to another PC or another user account makes the data unreadable.
3. **Media storage:** metadata, thumbnails, and settings are encrypted. Video files are stored in a hidden directory under random GUID names.
4. **Privacy:** the app itself makes no network requests and collects no analytics or telemetry.

---

## Test and Check Status

| Module | Tests | Status |
| :--- | :--- | :---: |
| Core, encryption, backups, passwords | `tests/test_core.py` (22 tests) |  PASSED |
| Extension validation and theming | `tests/test_extensions.py` (18 tests) |  PASSED |
| Site security and policy | `tests/test_sitepolicy.py` (27 tests) |  PASSED |
| Site store and catalog | `tests/test_sites_store.py` (12 tests) |  PASSED |
| Data migration (XXXtube → SecureTube) | `tests/test_core.py` (5 tests) |  PASSED |
| UI and Qt signals | `tests/smoke_ui.py` (21 checks) |  PASSED |
| Static code analysis | `tests/lint_names.py` |  PASSED |
