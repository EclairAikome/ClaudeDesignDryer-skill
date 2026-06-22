# Save clipboard PNG to file: .\save_clip.ps1 -Dest <path.png>
param([Parameter(Mandatory=$true)][string]$Dest)
$code = @"
Add-Type -AssemblyName System.Windows.Forms
`$d = [System.Windows.Forms.Clipboard]::GetData('PNG')
if (`$d -is [System.IO.Stream]) {
    `$bytes = New-Object byte[] `$d.Length
    [void]`$d.Read(`$bytes, 0, `$d.Length)
    [System.IO.File]::WriteAllBytes('$Dest', `$bytes)
    Write-Output "saved `$(`$bytes.Length) bytes -> $Dest"
} else {
    Write-Output "no PNG on clipboard"
}
"@
$rs = [runspacefactory]::CreateRunspace()
$rs.ApartmentState = 'STA'
$rs.Open()
$ps = [powershell]::Create()
$ps.Runspace = $rs
[void]$ps.AddScript($code)
$ps.Invoke() | Write-Output
$rs.Close()
