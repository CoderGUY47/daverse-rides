import os
import re

def fix_headers():
    source_file = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides\index.html'
    with open(source_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Master Head (Base)
    # Grab EXACTLY from <!-- Fonts to </head>
    master_head = re.search(r'<!-- Fonts:.*?</head>', content, re.DOTALL).group(0)
    # Remove the </head> from it just to insert easily
    master_head = master_head.replace('</head>', '').strip()
    
    # 3. Master Header (Top bar + Nav)
    master_header = re.search(r'<!-- Top Announcement Bar.*?<!-- Header -->.*?<header.*?>.*?</header>', content, re.DOTALL).group(0)

    # 4. Master Global Drawers (Chat, Menu, Cart)
    master_globals_raw = re.search(r'<!-- Sticky Chat Assistant.*?<script type="module" src="./js/script.js"></script>', content, re.DOTALL).group(0)
    master_globals = master_globals_raw.split('<script type="module" src="./js/script.js"></script>')[0].strip()

    # 5. Master Footer Script
    master_scripts_footer = """
    <script type="module" src="./js/script.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', function() {
            // Announcement Slider
            if (document.querySelector('.announcement-slider')) {
                new Swiper('.announcement-slider', {
                    loop: true,
                    speed: 800,
                    autoplay: { delay: 4000, disableOnInteraction: false },
                    navigation: { nextEl: '.ann-next', prevEl: '.ann-prev' },
                });
            }
            
            // Re-initialize Lucide
            if (typeof lucide !== 'undefined') lucide.createIcons();
        });
    </script>
    """

    directory = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides'
    html_files = [f for f in os.listdir(directory) if f.endswith('.html') and f != 'index.html']

    for filename in html_files:
        file_path = os.path.join(directory, filename)
        with open(file_path, 'r', encoding='utf-8') as f:
            file_content = f.read()

        # Extract title and meta
        title_match = re.search(r'<title>(.*?)</title>', file_content)
        title = title_match.group(1) if title_match else "Daverse Rides"
        meta = re.search(r'<meta charset="UTF-8">.*?<meta name="viewport".*?>', file_content, re.DOTALL)
        meta_str = meta.group(0) if meta else '<meta charset="UTF-8">\n    <meta name="viewport" content="width=device-width, initial-scale=1.0">'

        # Wipe old head stuff
        file_content = re.sub(r'<head>.*?</head>', '<head></head>', file_content, flags=re.DOTALL)
        
        # Build new head
        new_head = f"""<head>
    {meta_str}
    <title>{title}</title>
    <link rel="shortcut icon" href="./favicon.svg" type="image/svg+xml">
    
    {master_head}
</head>"""
        file_content = file_content.replace('<head></head>', new_head)

        # Body Header repair: replace old broken header logic
        # Clean current headers
        file_content = re.sub(r'<!-- Top Announcement Bar.*?<header.*?>.*?</header>', '', file_content, flags=re.DOTALL)
        file_content = re.sub(r'<header.*?>.*?</header>', '', file_content, flags=re.DOTALL)

        # Inject Master Header right after <body>
        # Sometimes there's class on body, so regex it
        file_content = re.sub(r'(<body.*?>)', r'\1\n' + master_header, file_content)

        # Globals Repair
        # Remove old stuff to avoid dupes
        file_content = re.sub(r'<!-- Sticky Chat Assistant.*?</html>', '</html>', file_content, flags=re.DOTALL)
        file_content = re.sub(r'<div id="cart-drawer".*?</html>', '</html>', file_content, flags=re.DOTALL)
        file_content = re.sub(r'<script.*?>.*?</script>.*?</html>', '</html>', file_content, flags=re.DOTALL)

        # Inject Globals and Footer Scripts right before </body> or </html>
        file_content = file_content.replace('</body>', '')
        file_content = file_content.replace('</html>', f'\n{master_globals}\n{master_scripts_footer}\n</body>\n</html>')
        
        # Cleanup multiple body tags if any
        file_content = file_content.replace('</body></body>', '</body>')

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(file_content)
        print(f"Fixed {filename}")

if __name__ == "__main__":
    fix_headers()
