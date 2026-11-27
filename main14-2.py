import urllib.request
import urllib.parse
import re
import random
import os

url = "https://www.python.org/?hl=RU"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
req = urllib.request.Request(url, headers=headers)
html = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")

img_links = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html, re.IGNORECASE)

valid_imgs = []
for link in img_links:
    full_url = urllib.parse.urljoin(url, link)
    clean_path = urllib.parse.urlparse(full_url).path.lower()
    if clean_path.endswith((".png", ".jpg", ".jpeg")):
        valid_imgs.append(full_url)

valid_imgs = list(set(valid_imgs))
selected_imgs = random.sample(valid_imgs, min(4, len(valid_imgs)))

os.makedirs("downloaded_images", exist_ok=True)

for idx, img_url in enumerate(selected_imgs, start=1):
    clean_path = urllib.parse.urlparse(img_url).path
    _, ext = os.path.splitext(clean_path)
    filename = os.path.join("downloaded_images", f"software_img_{idx}{ext}")
    
    img_req = urllib.request.Request(img_url, headers=headers)
    with urllib.request.urlopen(img_req) as response, open(filename, "wb") as out_file:
        out_file.write(response.read())
        
    print(f"Завантажено: {filename} ({img_url})")
