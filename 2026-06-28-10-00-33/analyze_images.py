"""Analyze character images for validity, dimensions, and color profile.
Cross-reference with expected breed appearance from HTML data."""
import json, os, sys
from pathlib import Path
from PIL import Image, ImageStat
from collections import Counter

IMAGES_DIR = Path(r"C:\Users\newsfx\WorkBuddy\2026-06-28-10-00-33\images")

# Breed appearance descriptions from HTML (simplified color keywords)
BREED_COLORS = {
    "heeler": {"primary": ["蓝灰色", "蓝色", "灰色", "灰"], "secondary": ["白色", "棕褐"]},
    "kelpie": {"primary": ["红色", "棕红", "栗色", "黑棕"], "secondary": ["棕褐", "黑"]},
    "labrador": {"primary": ["黄色", "金色", "巧克力色", "棕"], "secondary": ["黑"]},
    "poodle": {"primary": ["白色", "灰白", "奶油"], "secondary": []},
    "bordercollie": {"primary": ["黑白", "黑", "白色"], "secondary": ["黑色"]},
    "dachshund": {"primary": ["棕褐", "红棕", "巧克力"], "secondary": []},
    "chowchow": {"primary": ["棕褐", "红棕", "奶油"], "secondary": ["蓬松"]},
    "beagle": {"primary": ["棕褐", "白色", "黑白棕"], "secondary": ["黑"]},
    "bulldog": {"primary": ["白色", "浅棕", "虎斑"], "secondary": []},
    "goldenretriever": {"primary": ["金色", "奶油", "浅黄"], "secondary": []},
    "dalmatian": {"primary": ["白色", "黑白斑点"], "secondary": ["黑"]},
    "shetland": {"primary": ["棕褐", "貂色", "黑"], "secondary": ["白色"]},
    "collie": {"primary": ["棕白", "貂色", "白色"], "secondary": []},
    "pomeranian": {"primary": ["橙色", "奶油", "红棕"], "secondary": ["蓬松"]},
    "cocker": {"primary": ["金色", "棕", "黑"], "secondary": []},
    "cavoodle": {"primary": ["奶油", "棕褐", "卷毛"], "secondary": []},
    "australianshepherd": {"primary": ["蓝灰", "红棕", "黑白"], "secondary": ["白色"]},
    "terrier": {"primary": ["棕褐", "红色", "灰"], "secondary": []},
    "husky": {"primary": ["灰白", "黑白", "银灰"], "secondary": ["蓝色眼睛"]},
    "rottweiler": {"primary": ["黑色", "棕褐色斑"], "secondary": ["棕褐"]},
    "dingo": {"primary": ["姜黄", "棕黄", "沙色"], "secondary": ["立耳"]},
    "foxhound": {"primary": ["黑白棕", "棕褐", "白色"], "secondary": ["黑"]},
    "maltese": {"primary": ["白色", "纯白", "奶油白"], "secondary": ["长毛"]},
    "jackrussell": {"primary": ["白色", "棕斑", "黑白"], "secondary": ["棕褐"]},
    "irishwolfhound": {"primary": ["灰色", "斑纹", "沙色"], "secondary": ["高大"]},
    "englishsetter": {"primary": ["白色", "斑点", "棕白"], "secondary": ["长毛"]},
    "cavalier": {"primary": ["红棕白", "黑色棕褐"], "secondary": []},
}

def get_dominant_colors(img, n=5):
    """Get dominant colors from image using quantized palette."""
    # Resize to speed up
    small = img.resize((100, 100)).convert('RGB')
    # Quantize to 16 colors
    quantized = small.quantize(colors=16, method=Image.Quantize.MEDIANCUT)
    # Get palette
    palette = quantized.getpalette()
    # Count pixel occurrences
    pixels = list(quantized.getdata())
    counts = Counter(pixels)
    
    colors = []
    for idx, count in counts.most_common(n):
        if idx < 16:
            r, g, b = palette[idx*3:idx*3+3]
            colors.append({
                "rgb": (r, g, b),
                "hex": f"#{r:02x}{g:02x}{b:02x}",
                "pct": round(count / len(pixels) * 100, 1)
            })
    return colors

def classify_color(r, g, b):
    """Classify RGB into Chinese color name."""
    if max(r,g,b) - min(r,g,b) < 30:
        if r > 200: return "白色/浅灰"
        if r > 128: return "灰色"
        return "深灰色/黑色"
    
    if r > g and r > b:
        if r > 200 and g > 150: return "橙色/金黄"
        if r > 180: return "红色/棕红"
        if r > 130 and g < 100: return "棕褐色"
        return "暖棕色"
    elif g > r and g > b:
        return "绿色系"
    elif b > r and b > g:
        if b > 180 and r > 150: return "蓝灰色"
        return "蓝色系"
    elif r > 150 and g > 120 and b < 100:
        return "金色/奶油"
    elif r < 80 and g < 80 and b < 80:
        return "深色/黑色"
    
    # Check saturation
    total = r + g + b
    if total > 600: return "浅色/白色系"
    if total > 400: return "中浅色"
    if total > 200: return "中等色调"
    return "深色调"

def main():
    results = []
    
    # Get all PNG files
    png_files = sorted(IMAGES_DIR.glob("*.png"))
    
    for png_path in png_files:
        char_id = png_path.stem.lower()
        file_size = png_path.stat().st_size
        
        try:
            img = Image.open(png_path)
            w, h = img.size
            mode = img.mode
            is_valid = True
            error = None
            
            # Get dominant colors
            try:
                if mode in ('RGBA', 'LA'):
                    # Check if mostly transparent
                    alpha = img.split()[-1]
                    alpha_pixels = list(alpha.getdata())
                    opaque_pct = sum(1 for a in alpha_pixels if a > 128) / len(alpha_pixels) * 100
                else:
                    opaque_pct = 100.0
                
                colors = get_dominant_colors(img, n=5)
                top_colors_cn = [classify_color(c['rgb'][0], c['rgb'][1], c['rgb'][2]) for c in colors[:3]]
            except Exception as e:
                colors = []
                top_colors_cn = []
                opaque_pct = 100.0
            
            # Aspect ratio check
            aspect = w / h if h > 0 else 0
            is_portrait = 0.5 < aspect < 2.0  # Roughly square or portrait
            
        except Exception as e:
            w, h = 0, 0
            mode = "ERROR"
            is_valid = False
            error = str(e)
            colors = []
            top_colors_cn = []
            aspect = 0
            is_portrait = False
            opaque_pct = 0
        
        results.append({
            "id": char_id,
            "file": png_path.name,
            "size_kb": round(file_size / 1024, 1),
            "valid": is_valid,
            "error": error,
            "w": w, "h": h,
            "mode": mode,
            "aspect": round(aspect, 2),
            "is_portrait": is_portrait,
            "opaque_pct": round(opaque_pct, 1),
            "dominant_colors": colors[:3],
            "color_class": top_colors_cn,
        })
    
    # === ANALYSIS ===
    print("=" * 80)
    print("IMAGE ANALYSIS REPORT")
    print("=" * 80)
    
    # Summary stats
    total = len(results)
    valid_count = sum(1 for r in results if r["valid"])
    invalid_count = total - valid_count
    
    print(f"\nTotal images: {total} | Valid: {valid_count} | Invalid: {invalid_count}")
    
    # Invalid files
    if invalid_count > 0:
        print("\n--- CORRUPTED/INVALID FILES ---")
        for r in results:
            if not r["valid"]:
                print(f"  [X] {r['file']}: {r['error']}")
    
    # Very small files (potential low quality / wrong image)
    print("\n--- SIZE ANALYSIS ---")
    sizes = [(r["id"], r["size_kb"], r["w"], r["h"]) for r in results if r["valid"]]
    sizes.sort(key=lambda x: x[1])
    
    avg_size = sum(s[1] for s in sizes) / len(sizes) if sizes else 0
    print(f"Average size: {avg_size:.1f} KB")
    
    # Flag unusually small images (< 30 KB)
    small_images = [s for s in sizes if s[1] < 30]
    if small_images:
        print(f"\n[!] Unusually small images (< 30 KB) -- might be low-res or incorrect:")
        for s in small_images:
            print(f"    {s[0]}: {s[1]} KB ({s[2]}x{s[3]})")
    
    # Flag very large images (> 500 KB) 
    large_images = [s for s in sizes if s[1] > 500]
    if large_images:
        print(f"\n📦 Very large images (> 500 KB):")
        for s in large_images:
            print(f"    {s[0]}: {s[1]} KB ({s[2]}x{s[3]})")
    
    # Portraits (should be roughly portrait orientation for character images)
    print("\n--- ASPECT RATIO CHECK ---")
    landscape = [r for r in results if r["valid"] and r["aspect"] > 1.5]
    if landscape:
        print("Landscape (wide) images — unusual for character portraits:")
        for r in landscape:
            print(f"  {r['id']}: {r['w']}x{r['h']} (aspect {r['aspect']})")
    
    # Color profile
    print("\n--- COLOR PROFILE (Top dominant colors) ---")
    for r in results:
        if r["valid"] and r["dominant_colors"]:
            color_str = " → ".join(
                f"{c['hex']}[{c['pct']}%]" for c in r["dominant_colors"]
            )
            class_str = ", ".join(r["color_class"])
            print(f"  {r['id']:20s} | {color_str:40s} | {class_str}")
    
    # Duplicate detection
    print("\n--- DUPLICATE DETECTION (same byte size) ---")
    size_groups = {}
    for r in results:
        sz = r["size_kb"]
        if sz not in size_groups:
            size_groups[sz] = []
        size_groups[sz].append(r["id"])
    
    for sz, ids in size_groups.items():
        if len(ids) > 1:
            print(f"  Same size ({sz} KB): {', '.join(ids)}")
    
    # === FLAGGED ISSUES ===
    print("\n" + "=" * 80)
    print("FLAGGED POTENTIAL ISSUES (needs human review)")
    print("=" * 80)
    
    issues = []
    
    # 1. Same size = possible duplicate
    for sz, ids in size_groups.items():
        if len(ids) > 1:
            for i in range(len(ids)):
                for j in range(i+1, len(ids)):
                    issues.append(f"[!] Possible duplicate: {ids[i]} and {ids[j]} (both {sz} KB)")
    
    # Print all issues
    if issues:
        for issue in issues:
            print(f"  {issue}")
    else:
        print("  No automated issues detected.")
    
    print("\n[NOTE] Visual verification requires human review.")
    print("    Open http://localhost:8001/bluey-dogs-world.html in a browser")
    print("    and check that each character card shows the correct dog.")
    
    # Save JSON for further use
    out_path = IMAGES_DIR.parent / "image_analysis.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\nDetailed JSON saved to: {out_path}")

if __name__ == "__main__":
    main()
