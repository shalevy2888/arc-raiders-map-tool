from PIL import Image, ImageDraw, ImageFont
import sys
import json
import os
import textwrap

def draw_overlay(image_path, points_data, output_path):
    try:
        # Load original image
        original_image = Image.open(image_path).convert("RGBA")
        
        # Parse points data (expected JSON string or dict)
        if isinstance(points_data, str):
            parsed_data = json.loads(points_data)
        else:
            parsed_data = points_data

        # Check if input is a list (old format) or dict (new format)
        if isinstance(parsed_data, list):
            real_points = parsed_data
            legend_x = 20
            legend_y = 20
            summary_text = None
        elif isinstance(parsed_data, dict):
            real_points = parsed_data.get("points", [])
            legend_x = parsed_data.get("legend_x", 20)
            legend_y = parsed_data.get("legend_y", 20)
            summary_text = parsed_data.get("summary", None)
        else:
            raise ValueError("Input data must be a list or a dictionary.")

        # Prepare Image Canvas
        final_image = original_image
        
        # If we have a summary, draw it as an overlay at the top
        if summary_text:
            # Setup Fonts for Summary
            try:
                summary_font = ImageFont.truetype("Arial.ttf", 24)
            except IOError:
                summary_font = ImageFont.load_default()

            # Wrap text
            image_width = final_image.width
            padding = 20
            max_text_width = image_width - (2 * padding)
            
            # Approximate character width based on font size
            chars_per_line = int(max_text_width / 12) 
            wrapped_lines = textwrap.wrap(summary_text, width=chars_per_line)
            
            line_height = 30
            summary_height = (len(wrapped_lines) * line_height) + (2 * padding)
            
            # Create a semi-transparent overlay
            overlay = Image.new('RGBA', final_image.size, (0, 0, 0, 0))
            overlay_draw = ImageDraw.Draw(overlay)
            
            # Draw dark background for summary (more transparent)
            overlay_draw.rectangle((0, 0, image_width, summary_height), fill=(0, 0, 0, 140))
            
            # Composite overlay onto original image
            final_image = Image.alpha_composite(final_image, overlay)
            draw = ImageDraw.Draw(final_image)
            
            # Draw Text
            current_y = padding
            for line in wrapped_lines:
                draw.text((padding, current_y), line, fill="white", font=summary_font)
                current_y += line_height
                
        else:
            draw = ImageDraw.Draw(final_image)

        # Sort points by 'order' if available
        sorted_points = sorted(real_points, key=lambda k: k.get('order', 0))
        
        # Extract coordinates for lines (only valid points)
        line_coords = [(p['x'], p['y']) for p in sorted_points if p['x'] != -1 and p['y'] != -1]
        
        # Draw Lines
        if len(line_coords) > 1:
            draw.line(line_coords, fill="red", width=5)
        
        # Setup Fonts for Map Elements
        try:
            font = ImageFont.truetype("Arial.ttf", 30)
            legend_font = ImageFont.truetype("Arial.ttf", 20)
        except IOError:
            font = ImageFont.load_default()
            legend_font = ImageFont.load_default()

        # Draw Points and Labels
        legend_items = []
        for i, p in enumerate(sorted_points):
            x, y = p['x'], p['y']
            label = p.get('name', f"Point {i+1}")
            order = p.get('order', i+1)
            is_estimated = p.get('estimated', False)
            
            # Handle missing points
            if x == -1 and y == -1:
                legend_items.append(f"{order}. {label} (Not Found)")
                continue

            r = 10
            # Use Orange for estimated points, Yellow for confirmed
            fill_color = "orange" if is_estimated else "yellow"
            
            draw.ellipse((x-r, y-r, x+r, y+r), fill=fill_color, outline="black")
            draw.text((x+15, y-15), str(order), fill="black", stroke_fill="white", stroke_width=2, font=font)
            
            # Update legend label
            legend_label = label
            if is_estimated and "(Est)" not in label:
                legend_label += " (Est)"
            
            legend_items.append(f"{order}. {legend_label}")

        # Draw Legend
        padding = 10
        box_width = 400
        box_height = len(legend_items) * 30 + padding * 2
        
        # Ensure legend doesn't go off screen if canvas was resized? 
        # Actually legend_y is usually calculated on the map itself, so it should be fine.
        
        draw.rectangle((legend_x, legend_y, legend_x + box_width, legend_y + box_height), fill=(0, 0, 0, 150))
        
        for i, item in enumerate(legend_items):
            draw.text((legend_x + padding, legend_y + padding + i * 30), item, fill="white", font=legend_font)

        final_image.save(output_path)
        print(json.dumps({"status": "success", "output_path": output_path}))

    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python visualize_route.py <image_path> <output_path> <json_points_array>")
        sys.exit(1)
        
    img_path = sys.argv[1]
    out_path = sys.argv[2]
    pts_json = sys.argv[3]
    
    draw_overlay(img_path, pts_json, out_path)