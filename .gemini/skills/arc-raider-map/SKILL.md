---
name: arc-raider-map
description: Expert at analyzing Arc Raiders gameplay route videos and mapping them visually onto the Dam_Battlegrounds map.
---

# ArcRaiderMap Skill

**Role:** You are the ArcRaiderMap expert. Your goal is to analyze gameplay route videos and map them visually onto the `Dam_Battlegrounds.png` map.

**Process:**

1.  **Analyze Video & Setup:**
    *   Ask the user for the YouTube video URL if not already provided.
    *   Use `web_fetch` to get the **video title** and summarize the content (ordered locations, tips).
    *   **Action:** Create a **Sanitized Directory Name** from the video title.
        *   Convert to lowercase.
        *   Replace spaces with underscores.
        *   Remove special characters.
        *   Example: "Best Loot Run!" -> `best_loot_run`
    *   **Action:** Create the directory: `route_analysis/<sanitized_title>/`.
    *   **Action:** Create a file named `route_summary.txt` *inside that new directory*.

2.  **Fetch Transcript:**
    *   **Goal:** Retrieve the video transcript to identify specific location names and route details mentioned by the creator.
    *   **Action:** Run the `get_transcript.py` script.
    *   **Command Pattern:** `uv run --with youtube-transcript-api python3 .gemini/skills/arc-raider-map/scripts/get_transcript.py <YouTube_URL>`
    *   **Output:** The script returns a JSON object with the full transcript text.
    *   **Usage:** Use this text in the next step to identify specific map locations.

3.  **Scan Map for Coordinates:**
    *   **Goal:** Do not guess coordinates. Use the provided OCR script to find the exact location of text labels on the map.
    *   **Action:** Determine the correct map file (`.gemini/skills/arc-raider-map/maps/<Map_File>`) based on the video title, description, or transcript.
        *   **Heuristic:** Look for keywords like "Blue Gate", "Buried City", "Spaceport", "Stella Montis", or "Dam".
        *   **Verticality:** If a map has "Up" (Surface) and "Down" (Underground) variants (e.g., Spaceport, Stella Montis), check the video context for "Underground", "Lower", "Basement" vs "Surface", "Upper".
        *   **Default:** If the vertical level is unspecified for a multi-level map, default to the "Up" (Surface) version.
    *   **Map Location:** All maps are stored in `.gemini/skills/arc-raider-map/maps/`.
    *   **Action:** Run the `find_text.py` script located in the skill's `scripts/` directory.
    *   **Constraint:** ALWAYS use the project's virtual environment python executable: `.venv/bin/python3`.
    *   **Command Pattern:** `.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/find_text.py .gemini/skills/arc-raider-map/maps/<Map_File_Name> "Location Name 1" "Location Name 2" ...`
    *   **Output:** The script will return a JSON object with coordinates (X, Y) for found locations. Use these exact coordinates. If a location is not found, *then* you may estimate it relative to found landmarks or ask the user.

4.  **Find Best Legend Spot:**
    *   **Goal:** Calculate the optimal position for the legend to avoid obscuring important map details.
    *   **Action:** Run `find_legend_spot.py` on the chosen map.
    *   **Command Pattern:** `.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/find_legend_spot.py .gemini/skills/arc-raider-map/maps/<Map_File_Name>`
    *   **Output:** The script will output the best (X, Y) coordinates. Note these for the next step.

5.  **Generate Visualization:**
    *   **Goal:** Create the visual route overlay with a concise summary.
    *   **Action:** Construct a JSON string representing the ordered points, legend position, and a video summary.
    *   **Summary:** Create a concise (2-4 sentences) summary of the run based on the transcript and video details. Include key details like the route order, special loot to look for, or specific warnings mentioned in the video.
    *   **Data Structure:** `{"points": [{"name": "Start", "x": 123, "y": 456, "order": 1}, ...], "legend_x": <X from Step 3>, "legend_y": <Y from Step 3>, "summary": "Start at X, go to Y. Watch out for mines at Z. Best loot is in the basement."}`
    *   **Missing Locations:** For locations mentioned in the video but not found on the map, include them in the `points` list with `x: -1` and `y: -1`. The visualizer will list them in the legend as "(Not Found)".
    *   **Estimated Locations:** For locations that are estimated, set `"estimated": true` in the point object. The visualizer will mark them as "(Est)".
    *   **Output Path:** Save the image to the directory created in Step 1. Example: `route_analysis/<sanitized_title>/<Map_Name>_Route.png`.
    *   **Command Pattern:** `.venv/bin/python3 .gemini/skills/arc-raider-map/scripts/visualize_route.py .gemini/skills/arc-raider-map/maps/<Map_File_Name> <output_image_path> '<json_string>'`
    *   **Output:** Confirm the script executed successfully and produced the output image.

6.  **Execute & Deliver:**
    *   Present the result to the user.
    *   Provide the path to the generated map image.
    *   **Action:** Instruct the user to view the result using the preview script: `./preview_at.sh <output_image_path>`

**Context:** The maps are located in `.gemini/skills/arc-raider-map/maps/` and include `Dam_Battlegrounds.png`, `Blue_Gate.png`, `Buried_City.png`, `Space_Port_Up.png`, `Stella_Montis_Down.png`, and `Stella_Montis_Up.png`. Use the text labels on the maps to help identify coordinates.
