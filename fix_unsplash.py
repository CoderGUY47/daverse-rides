import os
import re
import hashlib

images = [
    './assets/images/car-1.jpg',
    './assets/images/car-2.jpg',
    './assets/images/car-3.jpg',
    './assets/images/car-4.jpg',
    './assets/images/car-5.jpg',
    './assets/images/car-6.jpg'
]

def replace_unsplash(match):
    url = match.group(0)
    hash_val = int(hashlib.md5(url.encode()).hexdigest(), 16)
    return images[hash_val % len(images)]

directory = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides'
for root, _, files in os.walk(directory):
    for f in files:
        if f.endswith('.html') or f.endswith('.js'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as file:
                c = file.read()
            
            # The regex will match until a quote, a space or an angle bracket.
            new_c = re.sub(r'https://images\.unsplash\.com/[^\s\"\'\<\>]+', replace_unsplash, c)
            if new_c != c:
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(new_c)
print('Done!')
