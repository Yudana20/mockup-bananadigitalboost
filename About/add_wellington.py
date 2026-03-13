import base64
import re

img_path = r'C:\Users\FOODSTOCKS\.gemini\antigravity\brain\a3a0bb86-b09f-48a4-a92e-d6cd51c6fa8a\media__1771920042919.png'
with open(img_path, 'rb') as f:
    img_b64 = base64.b64encode(f.read()).decode('utf-8')

html_path = r'c:\Users\FOODSTOCKS\Downloads\stitch_banana_consulting_homepage\code.html'
with open(html_path, 'r', encoding='utf-8') as f:
    text = f.read()

# find section start
container_str = 'class="flex flex-wrap justify-center items-center gap-8 md:gap-14 opacity-60 grayscale hover:grayscale-0 transition-all duration-500">'

start_idx = text.find(container_str)
if start_idx != -1:
    end_section_idx = text.find('</section>', start_idx)
    # find the closing div of the max-w-7xl container
    first_div_close = text.rfind('</div>', start_idx, end_section_idx)
    # find the closing div of the flex container
    second_div_close = text.rfind('</div>', start_idx, first_div_close)
    
    if second_div_close != -1:
        insert_pos = second_div_close
        
        img_tag = f'\n                    <img id="trusted-logo-wellington" alt="Wellington College Jakarta"\n                        src="data:image/png;base64,{img_b64}"\n                        class="h-[50px] w-auto object-contain" />\n                '
        
        new_text = text[:insert_pos] + img_tag + text[insert_pos:]
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(new_text)
        print("Success")
    else:
        print("Could not find insertion point")
else:
    print("Container not found")
