$ErrorActionPreference = "Stop"

function Update-Files {
    param(
        [string]$Directory,
        [bool]$IsRoot
    )

    $files = Get-ChildItem -Path $Directory -Filter "*.html"

    foreach ($file in $files) {
        $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
        $modified = $false

        # 1. Update copyright footer
        $oldCopyright = "&copy; 2026 Healing by Ritika. All rights reserved."
        $newCopyright = "&copy; 2026 Healing by Ritika. All rights reserved. | Developed by <a href=`"http://sudippalodhi.in`" target=`"_blank`" class=`"hover:text-brand-primary transition-colors`">Sudip Palodhi</a>"

        if ($content -notmatch "Developed by") {
            $newContent = $content.Replace($oldCopyright, $newCopyright)
            if ($newContent -cne $content) {
                $content = $newContent
                $modified = $true
            }
        }

        # 2. Add favicon to <head>
        $faviconPath = if ($IsRoot) { "assets/images/logo ritika.jpeg" } else { "../assets/images/logo ritika.jpeg" }
        $faviconTag = "<link rel=`"icon`" type=`"image/jpeg`" href=`"$faviconPath`">"

        if ($content -notmatch '<link rel="icon"') {
            if ($content -match "</title>") {
                $content = $content -replace "</title>", ("</title>`n    " + $faviconTag)
                $modified = $true
            } elseif ($content -match "<head>") {
                $content = $content -replace "<head>", ("<head>`n    " + $faviconTag)
                $modified = $true
            }
        }

        if ($modified) {
            Set-Content -Path $file.FullName -Value $content -Encoding UTF8
            Write-Host "Updated $($file.FullName)"
        } else {
            Write-Host "No changes needed for $($file.FullName)"
        }
    }
}

Update-Files -Directory "." -IsRoot $true
Update-Files -Directory "services" -IsRoot $false
Write-Host "Done!"
