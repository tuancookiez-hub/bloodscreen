# Runs Blood 0.0.23 with the compiler tools: powershell -File b.ps1 check | test | build -o raw.exe
# BLOOD_BIN and LLVM_HOME say where yours are. Without them the folders of the author's PC are used.
$Words = $args
$vs = 'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools'
cmd /c "`"$vs\VC\Auxiliary\Build\vcvars64.bat`" >nul 2>&1 && set" | ForEach-Object {
  if ($_ -match '^(PATH|INCLUDE|LIB|LIBPATH|WindowsSdkDir|WindowsSDKVersion|VCToolsInstallDir)=(.*)$') { Set-Item "env:$($matches[1])" $matches[2] }
}
$L = if ($env:LLVM_HOME) { $env:LLVM_HOME } else { (Get-ChildItem 'E:\blood-tools\llvm' -Directory | Select-Object -First 1).FullName }
$B = if ($env:BLOOD_BIN) { $env:BLOOD_BIN } else { 'E:\blood-tools\blood-0.0.23\x\bin' }
$env:PATH = "$B;$L\bin;$env:PATH"
$env:BLOOD_CC = "$L\bin\clang.exe"
Remove-Item env:BLOOD_STD_STORE -ErrorAction SilentlyContinue
Set-Location $PSScriptRoot
& blood @Words
exit $LASTEXITCODE
