import requests
import os
from time import sleep

# Create directory for images
os.makedirs("TWICE_Anniversary", exist_ok=True)

# Correct base URL
base_url = "https://www.gstatic.com/delight/animation-engine/oshi/twice/"

# Member names (capitalized as in the URL)
members = ['nayeon', 'jeongyeon', 'momo', 'sana', 'jihyo', 'mina', 'dahyun', 'chaeyoung', 'tzuyu']
types = ['flower', 'cake']

def download_image(url, filename):
    """Download an image from URL and save it"""
    try:
        response = requests.get(url)
        if response.status_code == 200:
            filepath = os.path.join("TWICE_Anniversary", filename)
            with open(filepath, 'wb') as f:
                f.write(response.content)
            print(f"✓ Downloaded: {filename}")
            return True
        else:
            print(f"✗ Failed: {filename} (Status: {response.status_code})")
            return False
    except Exception as e:
        print(f"✗ Error downloading {filename}: {e}")
        return False

# Download all member cards
success_count = 0
failed = []

for member in members:
    for card_type in types:
        filename = f"{member}_{card_type}.png"
        url = base_url + filename
        
        if download_image(url, filename):
            success_count += 1
        else:
            failed.append(filename)
        
        sleep(0.3)  # Small delay between requests

# Try group card (might be different naming)
group_names = ["card_group.png", "group.png", "Group.png", "TWICE.png"]
for name in group_names:
    if download_image(base_url + name, name):
        success_count += 1
        break

# Try overlay versions
print("\nTrying overlay versions...")
for member in members:
    for card_type in types:
        filename = f"overlay_{member}_{card_type}.png"
        url = base_url + filename
        download_image(url, filename)
        sleep(0.3)

# Try other possible files
other_files = ["confetti_left.png", "confetti_right.png", "background.png"]
for file in other_files:
    download_image(base_url + file, file)

# Summary
print(f"\n{'='*40}")
print(f"Successfully downloaded: {success_count} images")
if failed:
    print(f"Failed downloads: {', '.join(failed)}")
print(f"Images saved in: {os.path.abspath('TWICE_Anniversary')}")