import easyocr
import sys
import json
import os
import warnings
import contextlib

# Suppress UserWarnings (like the MPS pin_memory warning)
warnings.filterwarnings("ignore", category=UserWarning)

# Function to suppress stdout/stderr
@contextlib.contextmanager
def suppress_output():
    with open(os.devnull, 'w') as devnull:
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        sys.stdout = devnull
        sys.stderr = devnull
        try:
            yield
        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr

# Initialize reader (will download model on first run if needed)
# Using 'en' for English.
with suppress_output():
    reader = easyocr.Reader(['en'], gpu=False) # Set gpu=True if CUDA is available

def find_text_coords(image_path, target_texts):
    """
    Scans the image for text and returns coordinates for matching target texts.
    """
    if not os.path.exists(image_path):
        return {"error": f"File not found: {image_path}"}

    results = reader.readtext(image_path)
    
    found_locations = {}
    
    # Normalize targets for comparison
    normalized_targets = {t.lower(): t for t in target_texts}
    
    for (bbox, text, prob) in results:
        # bbox is [[x_min, y_min], [x_max, y_min], [x_max, y_max], [x_min, y_max]]
        current_text = text.lower().strip()
        
        # Check for exact match or partial match
        matched_key = None
        for target in normalized_targets:
            if target in current_text or current_text in target:
                 # Simple heuristic: if significant overlap
                 matched_key = normalized_targets[target]
                 break
        
        if matched_key:
            # Calculate center point
            (tl, tr, br, bl) = bbox
            center_x = int((tl[0] + br[0]) / 2)
            center_y = int((tl[1] + br[1]) / 2)
            
            found_locations[matched_key] = {
                "x": center_x,
                "y": center_y,
                "confidence": float(prob),
                "matched_text": text
            }

    return found_locations

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(json.dumps({"error": "Usage: python find_text.py <image_path> <text1> <text2> ..."}))
        sys.exit(1)

    image_path = sys.argv[1]
    targets = sys.argv[2:]
    
    coords = find_text_coords(image_path, targets)
    print(json.dumps(coords, indent=2))
