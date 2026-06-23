$path = '9주차/lecture_stt/2026-1 신호및시스템9주차-2교시.txt'
$content = Get-Content -Path $path -Raw
$total = $content.Length
Write-Output "TOTAL_CHARS=$total"
$chunk = 14000
$start = [int]$args[0]
$end = [Math]::Min($start + $chunk, $total)
Write-Output "---CHUNK_START_$start---"
Write-Output $content.Substring($start, $end - $start)
Write-Output "---CHUNK_END_$end---"
