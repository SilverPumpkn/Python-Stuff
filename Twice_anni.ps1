# --- Twice_anni.ps1 ---
$baseUrl = "https://www.gstatic.com/delight/animation-engine/oshi/twice"
$names = "nayeon","jeongyeon","momo","sana","jihyo","mina","dahyun","chaeyoung","tzuyu"
$variant = "flower","cake"

foreach ($name in $names) {
    foreach ($var in $variant) {
        $filename = "$name" + "_" + "$var" + ".png"
        $url = "$baseUrl/$filename"
        Write-Host "Trying: $url"
        try {
            Invoke-WebRequest -Uri $url -OutFile $filename -ErrorAction Stop
            Write-Host "✅ Downloaded $filename"
        } catch {
            Write-Host "❌ Not found: $filename"
        }
    }
}
