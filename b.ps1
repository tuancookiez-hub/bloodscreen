# Runs Blood 0.0.25 with the compiler tools: powershell -File b.ps1 check | test | dist
# BLOOD_BIN and LLVM_HOME say where yours are. Without them the folders of the author's PC are used.
$Words = $args
$vs = 'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools'
cmd /c "`"$vs\VC\Auxiliary\Build\vcvars64.bat`" >nul 2>&1 && set" | ForEach-Object {
  if ($_ -match '^(PATH|INCLUDE|LIB|LIBPATH|WindowsSdkDir|WindowsSDKVersion|VCToolsInstallDir)=(.*)$') { Set-Item "env:$($matches[1])" $matches[2] }
}
$L = if ($env:LLVM_HOME) { $env:LLVM_HOME } else { (Get-ChildItem 'E:\blood-tools\llvm' -Directory | Select-Object -First 1).FullName }
$B = if ($env:BLOOD_BIN) { $env:BLOOD_BIN } else { 'E:\blood-tools\blood-0.0.25\x\bin' }
$env:PATH = "$B;$L\bin;$env:PATH"
$env:BLOOD_CC = "$L\bin\clang.exe"
Remove-Item env:BLOOD_STD_STORE -ErrorAction SilentlyContinue
Set-Location $PSScriptRoot
# The compiler's own runtime goes into the program, because VCRUNTIME140.dll is not on every PC. Blood asks for the shared one by name, so a folder
# that is looked at first has the one to build in under those names.
$own = Join-Path ([IO.Path]::GetTempPath()) 'bloodscreen_runtime'
New-Item -ItemType Directory -Force $own | Out-Null
foreach ($pair in 'msvcrt=libcmt', 'vcruntime=libvcruntime', 'ucrt=libucrt') {
  $asked, $built = $pair.Split('=')
  $lib = $env:LIB.Split(';') | Where-Object { $_ } | ForEach-Object { [IO.Path]::Combine($_.Trim(), "$built.lib") } | Where-Object { [IO.File]::Exists($_) } | Select-Object -First 1
  if (-not $lib) { Write-Output "There is no $built.lib in the build tools"; exit 1 }
  [IO.File]::Copy($lib, [IO.Path]::Combine($own, "$asked.lib"), $true)
}
$env:LIB = "$own;$env:LIB"
# `b.ps1 dist`: the finished program with what belongs beside it, and dist\Bloodscreen.zip to hand out. It has backgrounds of its own and only the plain
# pointers, because some of OpenScreen's show characters of other companies. The plain ones come from tools\make_assets.py.
if ($Words[0] -eq 'dist') {
  $to = 'dist\Bloodscreen'
  if (-not (Test-Path assets\cursors\default\arrow.png)) { Write-Output 'Run tools\make_assets.py first'; exit 1 }
  if (Test-Path $to) { Remove-Item -Recurse $to }
  New-Item -ItemType Directory -Force $to\assets\cursors | Out-Null
  & blood build --release -o raw.exe
  if ($LASTEXITCODE -ne 0) { exit 1 }
  & .\raw.exe seal assets\bloodscreen.ico $to\Bloodscreen.exe
  if ($LASTEXITCODE -ne 0) { exit 1 }
  $needs = & "$L\bin\llvm-readobj.exe" --coff-imports $to\Bloodscreen.exe | Select-String '^\s+Name: (\S+\.dll)' | ForEach-Object { $_.Matches[0].Groups[1].Value }
  $bad = $needs | Where-Object { $_ -match '^(vcruntime|msvcp|ucrtbase|api-ms-win-crt)' }
  if (-not $needs -or $bad) { Write-Output "Not fit to hand out, it needs: $($bad -join ', ')"; exit 1 }
  Copy-Item assets\*.ico, assets\*.cur $to\assets
  # The speech model stays out: the program fetches it when captions are first asked for.
  Copy-Item -Recurse assets\words $to\assets
  Copy-Item -Recurse assets\cursors\default $to\assets\cursors
  python tools\make_wallpapers.py $to\assets
  if ($LASTEXITCODE -ne 0) { exit 1 }
  Copy-Item LICENSE, THIRD_PARTY_NOTICES.md $to
  & "$env:SystemRoot\System32\tar.exe" -a -c -f dist\Bloodscreen.zip -C dist Bloodscreen
  if ($LASTEXITCODE -ne 0) { exit 1 }
  Get-FileHash dist\Bloodscreen.zip | Select-Object -ExpandProperty Hash
  exit 0
}
& blood @Words
exit $LASTEXITCODE
