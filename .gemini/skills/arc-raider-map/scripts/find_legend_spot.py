from PIL import Image, ImageStat
import sys

def find_best_legend_spot(image_path, box_w, box_h):
    img = Image.open(image_path).convert('RGB')
    w, h = img.size
    
    # Search area: Right side (from 60% width to edge) and middle vertical (20% to 80%)
    start_x = int(w * 0.6)
    start_y = int(h * 0.2)
    end_x = w - box_w - 50
    end_y = int(h * 0.8) - box_h

    best_pos = None
    min_variance = float('inf')

    # Step size for scanning
    step = 50

    print(f"Scanning area: x[{start_x}:{end_x}], y[{start_y}:{end_y}] for box {box_w}x{box_h}")

    for x in range(start_x, end_x, step):
        for y in range(start_y, end_y, step):
            crop = img.crop((x, y, x + box_w, y + box_h))
            stat = ImageStat.Stat(crop)
            # sum of variances of R, G, B
            variance = sum(stat.var)
            
            if variance < min_variance:
                min_variance = variance
                best_pos = (x, y)

    return best_pos, min_variance

if __name__ == "__main__":
    import sys
    img_path = sys.argv[1] if len(sys.argv) > 1 else "Dam_Battlegrounds_Small.png"
    # Legend approx size: 400x400
    pos, var = find_best_legend_spot(img_path, 400, 400)
    print(f"Best Spot: {pos}, Variance: {var}")
