# Arc Raiders Map Tool & Route Visualizer

This project is a specialized toolset for analyzing **Arc Raiders** gameplay videos, extracting route information, and visualizing them onto high-quality game maps.

It features an intelligent CLI agent skill that can automatically fetch video transcripts, identify key locations using OCR (Optical Character Recognition) on map images, and generate visual route overlays with concise summaries.

## Features

*   **Video Analysis:** Fetches and processes YouTube video transcripts to understand gameplay guides.
*   **Map OCR:** Uses `easyocr` to automatically find precise coordinates of locations (e.g., "Medical Lab", "Control Tower") on the game map.
*   **Route Visualization:** Generates a PNG overlay connecting visited points in order, complete with a generated legend and a summary overlay.
*   **Smart Preview:** Includes a MacOS preview script (`preview_at.sh`) that remembers window position/size for efficient viewing.

## Structure

*   `.gemini/skills/arc-raider-map/`: Contains the core skill logic.
    *   `maps/`: High-resolution game maps (Dam Battlegrounds, Buried City, etc.).
    *   `scripts/`: Python scripts for OCR, legend placement, visualization, and transcript fetching.
*   `preview_at.sh`: Helper script to open images in MacOS Preview at specific coordinates.

## Setup

### Prerequisites
*   Python 3.12+
*   `uv` (Recommended for dependency management) or `pip`

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/shalevy2888/arc-raiders-map-tool.git
    cd arc-raiders-map-tool
    ```

2.  **Install Dependencies:**
    Using `uv` (creates a virtual environment automatically):
    ```bash
    uv venv
    uv pip install -r requirements.txt
    ```
    
    Or using standard `pip`:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

## Usage

### 1. The Skill (Automated)
This tool is designed to be used by an AI agent (like Gemini) via the `arc-raider-map` skill. The agent follows the instructions in `SKILL.md` to:
1.  Analyze a video URL.
2.  Fetch the transcript.
3.  Find location coordinates.
4.  Generate the map.

### 2. Manual Script Usage
You can also run the individual scripts manually:

**Fetch a Transcript:**
```bash
uv run --with youtube-transcript-api python3 .gemini/skills/arc-raider-map/scripts/get_transcript.py "VIDEO_URL"
```

**Find Locations on Map:**
```bash
.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/find_text.py .gemini/skills/arc-raider-map/maps/Dam_Battlegrounds.png "Control Tower" "Research"
```

**Visualize Route:**
```bash
.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/visualize_route.py <MAP_PATH> <OUTPUT_PATH> '<JSON_DATA>'
```

**Preview Result:**
```bash
./preview_at.sh <IMAGE_PATH>
```

## Maps Included
*   Dam Battlegrounds
*   Buried City
*   Blue Gate
*   Space Port (Up)
*   Stella Montis (Up/Down)

## License
[MIT](LICENSE)
