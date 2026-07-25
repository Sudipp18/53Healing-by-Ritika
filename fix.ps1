$files = Get-ChildItem -Path .\ -Filter *.html -Recurse
foreach ($f in $files) {
    $c = Get-Content $f.FullName -Raw
    $newc = [regex]::Replace($c, '(&copy; 2026 Healing by Ritika\. All rights reserved\.\s*</p>)\s*</footer>', "`$1`n            </div>`n        </div>`n    </footer>")
    if ($newc -cne $c) {
        Set-Content $f.FullName $newc -Encoding UTF8
        Write-Host "Fixed $($f.Name)"
    }
}
