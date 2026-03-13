import re

html_path = r'c:\Users\FOODSTOCKS\Downloads\stitch_banana_consulting_homepage\code.html'
with open(html_path, 'r', encoding='utf-8') as f:
    text = f.read()

container_str = 'class="flex flex-wrap justify-center items-center gap-8 md:gap-14 opacity-60 grayscale hover:grayscale-0 transition-all duration-500">'
start_idx = text.find(container_str)
if start_idx != -1:
    end_section_idx = text.find('</section>', start_idx)
    section_text = text[start_idx:end_section_idx]
    
    # find all img tags
    imgs = re.findall(r'<img[^>]+>', section_text)
    for img in imgs:
        id_match = re.search(r'id="([^"]+)"', img)
        alt_match = re.search(r'alt="([^"]+)"', img)
        img_id = id_match.group(1) if id_match else 'None'
        img_alt = alt_match.group(1) if alt_match else 'None'
        print(f"ID: {img_id}, ALT: {img_alt}")
else:
    print("Container not found")
