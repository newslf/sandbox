"""Cross-reference HTML character IDs with image files — fixed."""
import re, os, json
from pathlib import Path

html_path = Path(r"C:\Users\newsfx\WorkBuddy\2026-06-28-10-00-33\bluey-dogs-world.html")
images_dir = Path(r"C:\Users\newsfx\WorkBuddy\2026-06-28-10-00-33\images")

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Find const characters = [...]; block
char_block = re.search(r'const characters = \[(.*?)\];', html, re.DOTALL)
if not char_block:
    print("ERROR: Cannot find characters array")
    exit(1)

char_text = char_block.group(1)

# Extract each character object by finding { ... } pairs with id field
# Use a character-by-character approach for nested braces
char_entries = []
depth = 0
start = -1
for i, ch in enumerate(char_text):
    if ch == '{':
        if depth == 0:
            start = i
        depth += 1
    elif ch == '}':
        depth -= 1
        if depth == 0 and start >= 0:
            char_entries.append(char_text[start:i+1])
            start = -1

# Extract id and nameCn from each entry
html_chars = {}
for entry in char_entries:
    id_match = re.search(r'id:"(\w+)"', entry)
    name_match = re.search(r'name:"([^"]+)"', entry)
    namecn_match = re.search(r'nameCn:"([^"]+)"', entry)
    if id_match:
        cid = id_match.group(1)
        html_chars[cid] = {
            "name": name_match.group(1) if name_match else "?",
            "nameCn": namecn_match.group(1) if namecn_match else "?",
        }

print(f"Characters in HTML: {len(html_chars)}")

# List image files
image_files = {p.stem.lower(): p.name for p in images_dir.glob("*.png")}
print(f"Image files: {len(image_files)}")

# Missing images
missing = [cid for cid in html_chars if cid not in image_files]
if missing:
    print(f"\n!!! MISSING IMAGES ({len(missing)}):")
    for cid in missing:
        c = html_chars[cid]
        print(f"  {cid}.png -> {c['name']} ({c['nameCn']})")
else:
    print("\nOK: All characters have matching image files.")

# Orphan images
orphan = [img_id for img_id in image_files if img_id not in html_chars]
if orphan:
    print(f"\n??? ORPHAN IMAGES ({len(orphan)}):")
    for img_id in orphan:
        sz = os.path.getsize(images_dir / image_files[img_id]) / 1024
        print(f"  {image_files[img_id]} ({sz:.1f} KB)")
else:
    print("\nOK: No orphan images.")

print(f"\n--- SUMMARY ---")
print(f"HTML characters:     {len(html_chars)}")
print(f"Image PNG files:     {len(image_files)}")
print(f"Matched:             {len(html_chars) - len(missing)}")
print(f"Orphan (no char):    {len(orphan)}")
print(f"Missing (no image):  {len(missing)}")
