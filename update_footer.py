import os
import glob
import re

def update_footer(directory, is_root):
    html_files = glob.glob(os.path.join(directory, '*.html'))
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        sitemap_link = 'sitemap.html' if is_root else '../sitemap.html'
        
        # Regex to find the Contact Us li item in Useful Links
        # We look for something like: <li><a href="contact.html"...>Contact Us</a></li>
        pattern = r'(<li><a href="[^"]*contact\.html"[^>]*>Contact\s*Us</a>\s*</li>)'
        
        replacement = r'\1\n                    <li><a href="' + sitemap_link + r'" class="text-sm hover:text-brand-primary transition-colors">Sitemap</a></li>'
        
        if 'Sitemap</a>' not in content:
            new_content = re.sub(pattern, replacement, content)
            if new_content != content:
                with open(file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Updated {file}")
            else:
                print(f"Failed to match pattern in {file}")
        else:
            print(f"Sitemap already in {file}")

update_footer('.', True)
update_footer('services', False)
