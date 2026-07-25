import os
import glob
import re

def update_files(directory, is_root):
    html_files = glob.glob(os.path.join(directory, '*.html'))
    
    for file in html_files:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        modified = False
        
        # 1. Update copyright footer
        old_copyright = r'&copy; 2026 Healing by Ritika\. All rights reserved\.'
        new_copyright = r'&copy; 2026 Healing by Ritika. All rights reserved. | Developed by <a href="http://sudippalodhi.in" target="_blank" class="hover:text-brand-primary transition-colors">Sudip Palodhi</a>'
        
        # Only replace if not already replaced
        if 'Developed by' not in content:
            new_content = re.sub(old_copyright, new_copyright, content)
            if new_content != content:
                content = new_content
                modified = True
                
        # 2. Add favicon to <head>
        favicon_path = 'assets/images/logo ritika.jpeg' if is_root else '../assets/images/logo ritika.jpeg'
        favicon_tag = f'<link rel="icon" type="image/jpeg" href="{favicon_path}">'
        
        if favicon_tag not in content and '<head>' in content:
            # Find the closing </title> tag or similar to insert favicon tag
            if '</title>' in content:
                content = content.replace('</title>', f'</title>\n    {favicon_tag}')
                modified = True
            elif '<head>' in content:
                content = content.replace('<head>', f'<head>\n    {favicon_tag}')
                modified = True

        if modified:
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Updated {file}")
        else:
            print(f"No changes needed for {file}")

update_files('.', True)
update_files('services', False)
print("Done!")
