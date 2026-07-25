$files = Get-ChildItem -Path .\ -Filter *.html -Recurse

foreach ($file in $files) {
    $content = Get-Content -Path $file.FullName -Raw
    
    # Check if Sitemap is already present
    if ($content -notmatch 'Sitemap</a>') {
        
        # Determine relative link based on directory
        $sitemap_link = 'sitemap.html'
        if ($file.DirectoryName -match 'services$') {
            $sitemap_link = '../sitemap.html'
        }
        
        # Regex to find the Contact Us li item
        # Looking for: <li><a href="*contact.html"*>Contact Us</a>*</li>
        $pattern = '(?s)(<li><a href="[^"]*contact\.html"[^>]*>Contact\s*Us</a>\s*</li>)'
        $replacement = "$1`n                    <li><a href=`"$sitemap_link`" class=`"text-sm hover:text-brand-primary transition-colors`">Sitemap</a></li>"
        
        $new_content = [regex]::Replace($content, $pattern, $replacement)
        
        if ($new_content -cne $content) {
            Set-Content -Path $file.FullName -Value $new_content -Encoding UTF8
            Write-Host "Updated $($file.FullName)"
        } else {
            Write-Host "Pattern not matched in $($file.FullName)"
        }
    } else {
        Write-Host "Sitemap already in $($file.FullName)"
    }
}
