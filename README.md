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

### 1. Using with Gemini CLI (Recommended)
This tool is optimized for use within the Gemini CLI. Once the project is set up, you can simply ask the agent to analyze a video.

**Example Prompts:**
*   "Analyze the loot route in this video: `https://www.youtube.com/watch?v=...`"
*   "Extract the route and map it for: `https://youtu.be/...`"
*   "What are the best loot spots mentioned in this video? `URL`"

The agent will automatically:
1.  **Activate** the `arc-raider-map` skill.
2.  **Fetch** the video transcript and summary.
3.  **Identify** locations and map coordinates using OCR.
4.  **Generate** a visual map with a route overlay and summary.
5.  **Provide** a command to preview the result.

### 2. Manual Script Usage (For Developers)
You can also run the individual components manually:

**Fetch a Transcript:**
```bash
uv run --with youtube-transcript-api python3 .gemini/skills/arc-raider-map/scripts/get_transcript.py "VIDEO_URL"
```

**Find Locations on Map (OCR):**
```bash
.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/find_text.py .gemini/skills/arc-raider-map/maps/Dam_Battlegrounds.png "Control Tower" "Research"
```

**Generate Map Visualization:**
```bash
.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/visualize_route.py <MAP_PATH> <OUTPUT_PATH> '<JSON_DATA>'
```

**Smart Preview (MacOS):**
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
