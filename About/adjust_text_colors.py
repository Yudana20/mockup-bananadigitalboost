import re

path = r'c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\about.html'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

hero_start = text.find('<!-- HERO / WHO WE ARE SECTION -->')
hero_end = text.find('<!-- OUR VALUES SECTION -->')
hero_content = text[hero_start:hero_end]

# Make the text below the 30% mark dark navy for readability on white background
hero_content = hero_content.replace('text-white mb-6', 'text-white mb-6 drop-shadow-md')
hero_content = hero_content.replace('text-slate-300 mb-12', 'text-slate-800 mb-12')
hero_content = hero_content.replace('text-white mb-2', 'text-primary mb-2')
hero_content = hero_content.replace('text-slate-300 text-sm leading-relaxed', 'text-slate-600 text-sm leading-relaxed')

text = text[:hero_start] + hero_content + text[hero_end:]

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Adjusted text colors for contrast")
