$ErrorActionPreference = "Stop"
$csc = Join-Path $env:WINDIR 'Microsoft.NET/Framework64/v4.0.30319/csc.exe'
$game = Get-ChildItem -LiteralPath outputs\v6 -Filter '*漫游.html' | Select-Object -First 1
& $csc /nologo /target:winexe /optimize+ /out:outputs\v6\BUPT-Summer-v6.exe "/resource:$($game.FullName),campus.html" work\Launcher6.cs
if ($LASTEXITCODE) {throw 'Compilation failed'}




