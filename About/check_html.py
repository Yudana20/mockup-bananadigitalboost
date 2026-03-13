import re
from textwrap import shorten

html_path = r'c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\about.html'
with open(html_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Let's see the structure right after </nav>
nav_idx = text.find('</nav>')
print("Text after nav:", shorten(text[nav_idx:nav_idx+500], 500))

auth_idx = text.find('<!-- HERO / WHO WE ARE SECTION -->')
print("Text at hero:", shorten(text[auth_idx-50:auth_idx+500], 500))

# Looking at the original code.html, right after </nav> there is usually a couple of closing divs.
# Let's check code.html logic
code_path = r'c:\Users\FOODSTOCKS\Downloads\stitch_banana_consulting_homepage\code.html'
with open(code_path, 'r', encoding='utf-8') as f:
    code_text = f.read()

nav_idx_code = code_text.find('</nav>')
print("Original text after nav:", shorten(code_text[nav_idx_code:nav_idx_code+500], 500))
