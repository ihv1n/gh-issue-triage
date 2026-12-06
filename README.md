# Better-Spotify

A Spotify-like music streaming interface in a dark minimalist style. Pure HTML/CSS/JS — no build step, no framework, no dependencies to install.

## Live preview

Open `index.html` directly in any modern browser.

## Design system

| Token | Value |
|-------|-------|
| Background | `#000000` (true black) |
| Surface / card | `#1A1A1A` |
| Sidebar muted | `#222222` |
| Secondary text | `#6B7280` |
| Border / divider | `#2D2D2D` |
| Foreground | `#FFFFFF` |
| Accent / hover | `#FFFFFF` |
| Destructive | `#EF4444` |

- No green, indigo, or blue — only black, grays, white
- Lucide icons (no emojis)
- Sharp corners (4px max)
- 200ms transitions on interactive states
- `:focus-visible` rings for keyboard navigation
- Responsive at 375px / 768px / 1024px / 1440px

## Structure

```
spotify-dark/
├── index.html        # Self-contained app (HTML + CSS + JS)
├── README.md
└── .gitignore
```

## Features

- **Left sidebar** — Logo, Home, Search, Your Library, Create Playlist, Liked Songs, Install App, user profile
- **Main** — "Good evening" greeting, recently played horizontal scroll, "Made for you" playlist grid
- **Bottom player** — Album art, track title/artist, prev/play/pause/next, seek bar, volume, queue, device
- **Keyboard** — Arrow keys seek on the progress bar; Enter/Space activate cards

## Make it a desktop app (.exe)

This is a web app. To distribute it as a Windows `.exe`, wrap it with one of these:

**Option 1: Tauri (recommended, small binary)**

```bash
# prerequisites: Rust + WebView2 runtime (included on Windows 10/11)
cargo install tauri-cli
cargo tauri init
cargo tauri build   # produces src-tauri/target/release/*.msi and .exe
```

**Option 2: Electron**

```bash
npm init -y
npm install electron --save-dev
# add a main.js that loads index.html, then `npx electron-packager . --platform=win32`
```

**Option 3: WebView2 (native Win32, smallest)**

Use Microsoft's WebView2 SDK to host `index.html` in a native window and compile with MSVC or MinGW.

No approach produces an `.exe` from inside this repo without installing the matching toolchain first.

## License

MIT

![Preview](assets/preview.png)