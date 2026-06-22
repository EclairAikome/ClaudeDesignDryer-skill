# Put a PNG file on the clipboard preserving alpha: .\set_clip.ps1 -Src <path.png>
param([Parameter(Mandatory=$true)][string]$Src)
$code = @"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
`$bytes = [System.IO.File]::ReadAllBytes('$Src')
`$ms = New-Object System.IO.MemoryStream(,`$bytes)
`$data = New-Object System.Windows.Forms.DataObject
`$data.SetData('PNG', `$ms)
# also provide a bitmap fallback for apps that only read CF_BITMAP
`$img = [System.Drawing.Image]::FromStream((New-Object System.IO.MemoryStream(,`$bytes)))
`$data.SetImage(`$img)
[System.Windows.Forms.Clipboard]::SetDataObject(`$data, `$true)
Write-Output "clipboard set: $Src (`$(`$bytes.Length) bytes)"
"@
$rs = [runspacefactory]::CreateRunspace()
$rs.ApartmentState = 'STA'
$rs.Open()
$ps = [powershell]::Create()
$ps.Runspace = $rs
[void]$ps.AddScript($code)
$ps.Invoke() | Write-Output
$rs.Close()
