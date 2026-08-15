# ✨ DeskCanvas — macOS Desktop Visual Layout Designer

```
  ___  ____ ____ _  _ ____ ____ _  _ _  _ ____ ____
  |  \ |___ [__  |_/  |    |__| |\ | |  | |__| [__ 
  |__/ |___ ___] | \_ |___ |  | | \|  \/  |  | ___]
        macOS Aesthetic Desktop Layout Designer
```

> **DeskCanvas** is a macOS CLI application that transforms your Desktop folder icons into **beautiful, intentional visual shapes, constellations, and aesthetic layouts** (Star, Solar Orbit, Golden Ratio Spiral, Cardioid Heart, Diamond, Symmetrical Clusters, Center Showcase, etc.).

---

## 🎨 Not a "File Sorter" — A Desktop Layout Designer

Most desktop tools just throw files into folders or sort them alphabetically in a standard vertical grid. **DeskCanvas is fundamentally different:**

* 🌌 **Geometric & Aesthetic Shapes**: Arranges folder icons into stars, concentric planetary orbits, spirals, diamonds, parametric hearts, sine waves, pyramids, and celestial constellations.
* 🧠 **Smart Mathematical Engine**: Dynamically scales and centers layouts according to your exact screen resolution (Retina/4K/External displays), automatically accounting for Menu Bar and Dock margins.
* 🛡️ **Anti-Collision & Label Spacing**: Uses physics-based spring relaxation to keep folder names clear and prevent overlapping.
* ⭐ **Hero / Focus Folders**: Designates your primary projects (e.g., *LaunchLab*, *Astroboat*) as center anchors or star apexes, surrounded by supporting folders.
* 🖥️ **2D ASCII Terminal Blueprint**: Shows an authentic coordinate mini-map of your Desktop before you commit any changes.
* ⏪ **Instant 1-Command Undo**: Automatically snapshots previous coordinates to `~/.deskcanvas/history.json` before applying any changes so you can revert anytime with `deskcanvas undo`.
* 💾 **Saved Layout Presets**: Save and re-apply your favorite desktop designs for work, presentations, or creative flow.

---

## 🚀 Installation

### Requirements
* **macOS 12+** (Monterey, Ventura, Sonoma, Sequoia, Tahoe)
* **Python 3.9+**

### Install locally
```bash
git clone https://github.com/your-username/deskcanvas.git
cd deskcanvas

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install DeskCanvas
pip install -e .
```

---

## 🕹️ Quick Start & Interactive Wizard

Simply run:
```bash
deskcanvas
```
or
```bash
deskcanvas interactive
```

This launches the interactive wizard:
1. **Scans your Desktop** and detects visible folders and items.
2. **Filters items** (folders only, all items, custom count, or manual multi-selection).
3. **Selects a Focus / Hero folder** to anchor the center or apex.
4. **Picks an aesthetic vibe** (*Space, Premium Tech, Minimal Clean, Creative Studio, Geometric, Elegant*).
5. **Selects a layout design** or uses **Auto-beautify** (smart shape selection based on item density).
6. **Renders an ASCII 2D preview blueprint** in your terminal.
7. **Applies the layout** smoothly to macOS Finder or lets you pick another design.

---

## 📐 Layout Gallery

### 1. Shape-Based Layouts
| ID | Layout Name | Best For | Description |
|---|---|:---:|---|
| `star` | **Star / Starburst** | 5 – 25 items | Multi-pointed star with apex hero and radiating starburst halo |
| `orbit` | **Orbit / Solar System** | 4 – 28 items | Central sun anchor with orbiting planetary rings |
| `spiral` | **Spiral / Golden Ratio** | 6 – 35 items | Logarithmic Fibonacci / Vogel galaxy spiral |
| `diamond` | **Diamond / Rhombus** | 4 – 24 items | Crisp geometric rhombus with cardinal apexes |
| `heart` | **Heart / Cardioid** | 6 – 26 items | Parametric cardioid curve with balanced lobes |
| `wave` | **Wave / Harmonic Stream** | 5 – 25 items | Flowing sinusoidal dual-band harmonic wave |
| `pyramid` | **Pyramid / Triangle** | 3 – 28 items | Architectural stepped tiers with apex hero point |
| `constellation` | **Constellation / Cluster** | 6 – 32 items | Organic celestial asterism with major star nodes |

### 2. Structured Aesthetic Compositions
| ID | Layout Name | Best For | Description |
|---|---|:---:|---|
| `showcase` | **Center Showcase** | 4 – 24 items | Prominent center hero surrounded by satellite clusters |
| `symmetry` | **Symmetrical Clusters** | 4 – 28 items | Bilateral or 4-quadrant reflection symmetry |
| `corners` | **Balanced Corners / Framing** | 4 – 24 items | Frames desktop corners, keeping center wallpaper clear |
| `radial` | **Radial / Geometric Spokes** | 5 – 30 items | Geometric spoke rays emanating from anchor core |
| `minimal` | **Minimal / Zen Composition** | 3 – 16 items | Golden ratio alignment with generous negative breathing space |

---

## 🔮 Aesthetic Vibes

* 🚀 **Space / Galaxy**: Cosmic orbital planes, starbursts, and logarithmic spirals.
* ✨ **Premium Tech**: Polished showcases, balanced diamonds, and architectural symmetry.
* 🌿 **Minimal Clean**: Negative space balance, zen arcs, and corner framing.
* 🎨 **Creative Studio**: Parametric cardioids, harmonic sine streams, and fluid curves.
* 📐 **Clean Geometric**: Precise radial spokes, equilateral pyramids, and rhombuses.
* ⚖️ **Elegant Symmetry**: Symmetrical reflection wings and quad-quadrant clusters.

---

## 🛠️ CLI Commands & Examples

### 1. Preview Layouts (Terminal Dry-Run)
Preview without modifying anything on your Desktop:
```bash
# Preview star layout with Space vibe
deskcanvas preview star --vibe space

# Preview planetary orbit with a hero anchor
deskcanvas preview orbit --highlight "PROJECTS(MAIN)"

# Preview auto-beautified layout for folders only
deskcanvas preview auto --folders-only
```

### 2. Apply Layouts
```bash
# Apply dynamic auto-beautify
deskcanvas arrange auto

# Apply spiral layout with Creative vibe
deskcanvas arrange spiral --vibe creative

# Arrange only folders into a center showcase with a focus project
deskcanvas arrange showcase --folders-only --highlight "Astroboat"

# Dry run mode
deskcanvas arrange diamond --dry-run
```

### 3. Undo & Restore History
DeskCanvas automatically takes a snapshot of your Desktop icon positions before any modification:
```bash
# Instantly revert Desktop to previous positions
deskcanvas undo

# View snapshot history
deskcanvas history

# Restore a specific snapshot
deskcanvas restore snap_20260815_161850_a1b2
```

### 4. Saved Layout Presets
```bash
# Save a reusable layout preset
deskcanvas save-layout cosmic_orbit --layout orbit --vibe "Space / Galaxy" --highlight "LaunchLab"

# List all saved presets
deskcanvas list-presets

# Apply saved preset
deskcanvas apply-layout cosmic_orbit
```

### 5. Diagnostics & Permissions
```bash
deskcanvas doctor
```

---

## 🔐 macOS Permissions

DeskCanvas interacts with macOS Finder using Apple Events via AppleScript (`osascript`).

The first time you run DeskCanvas, macOS will ask for permission:
> **"Terminal / iTerm / VSCode would like to control Finder"**

Click **Allow**.

If permissions are ever disabled:
1. Open **System Settings**.
2. Go to **Privacy & Security** -> **Automation**.
3. Locate your Terminal app (or IDE) and toggle **Finder** to **ON**.

---

## 📂 Project Architecture

```text
deskcanvas/
├── cli/
│   ├── main.py              # Typer CLI application & command dispatch
│   ├── interactive.py       # Questionary interactive wizard
│   └── display.py           # Rich terminal styling & banners
├── layout_engine/
│   ├── base.py              # BaseLayout class & lifecycle
│   ├── registry.py          # Central registry of all layouts
│   ├── dynamic_picker.py    # Auto-beautify intelligence
│   ├── shapes/              # Mathematical shape generators
│   │   ├── star.py, circle.py, spiral.py, diamond.py,
│   │   ├── heart.py, wave.py, pyramid.py, orbit.py, constellation.py
│   └── aesthetics/          # Structured aesthetic compositions
│       ├── symmetry.py, showcase.py, corners.py, radial.py, minimal.py
├── macos/
│   ├── finder.py            # Finder AppleScript scanning & batch positioning
│   ├── screen.py            # Screen resolution & safe margin detection
│   └── permissions.py       # Permission checking & diagnostics
├── preview/
│   ├── ascii_canvas.py      # 2D ASCII mini-desktop map renderer
│   └── summary.py           # Layout metadata and role breakdown
├── history/
│   ├── manager.py           # Snapshot storage in ~/.deskcanvas/history.json
│   └── undo.py              # Undo / restore execution engine
├── templates/
│   └── manager.py           # Preset manager in ~/.deskcanvas/saved_layouts.json
├── models/
│   └── types.py             # Core dataclasses (Point, DesktopItem, Snapshot, etc.)
└── utils/
    └── geometry.py          # Scaling, centering, collision avoidance
```

---

## 🧪 Testing

Run the full pytest suite:
```bash
pytest -v
```

---

## 📜 License
MIT License. Built with ❤️ for macOS aesthetic connoisseurs.
