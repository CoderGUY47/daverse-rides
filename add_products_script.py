import os
import re

directory = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides'

for fname in os.listdir(directory):
    if not fname.endswith('.html'):
        continue
    
    fpath = os.path.join(directory, fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # If the file uses script.js but doesn't yet load products.js before it as a plain script
    script_module_line = '<script type="module" src="./js/script.js"></script>'
    products_plain = '<script src="./js/products.js"></script>'
    
    if script_module_line in content and products_plain not in content:
        # Inject products.js plain script right before script.js
        content = content.replace(
            script_module_line,
            products_plain + '\n    ' + script_module_line
        )
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Updated: {fname}')
    elif products_plain in content:
        print(f'Already has products.js: {fname}')
    else:
        print(f'No script.js found, skipped: {fname}')

print('Done!')
