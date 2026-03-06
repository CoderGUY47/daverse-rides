import os
import re

path = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides\explore.html'
with open(path, 'r', encoding='utf-8') as f:
    c = f.read()

start_marker = r'<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">'
end_marker = r'<!-- Pagination -->'
# We want to replace from start_marker down to the end of the Pagination container

# Find indices
idx1 = c.find(start_marker)
idx2 = c.find(end_marker)

if idx1 != -1 and idx2 != -1:
    # We need to find the ending </div> of the pagination container
    # Let's just find the closing tag after Pagination
    post_pagination = c.find('</div>', idx2) + 6 # the inner div
    post_pagination2 = c.find('</div>', post_pagination) + 6 # the main pagination container div
    
    new_grid = '''<div id="explore-product-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8"></div>
                    
                    <!-- Pagination -->
                    <div id="explore-pagination-container" class="mt-16 flex items-center justify-center gap-2"></div>'''
    
    c = c[:idx1] + new_grid + c[post_pagination2:]
    
    if 'src="./js/explore.js"' not in c:
        c = c.replace('</body>', '    <script type="module" src="./js/explore.js"></script>\n</body>')
        
    with open(path, 'w', encoding='utf-8') as f:
        f.write(c)
    print('explore.html container injected!')
else:
    print('Failed to match')
