$files = Get-ChildItem -Path .\ -Filter *.html -Recurse
$utf8NoBom = New-Object System.Text.UTF8Encoding $false
foreach ($f in $files) {
    $content = [System.IO.File]::ReadAllText($f.FullName)
    [System.IO.File]::WriteAllText($f.FullName, $content, $utf8NoBom)
    Write-Host "Removed BOM from $($f.Name)"
}
