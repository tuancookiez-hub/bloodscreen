#!/bin/sh
# Builds and packs Bloodscreen on Linux or macOS: sh tools/pack.sh linux|mac NAME. The result is dist/NAME.
set -eu
system=$1; name=$2
python3 tools/assemble.py "$system"
rm -rf dist; mkdir -p dist
# What belongs beside the program. The speech model stays out: the program fetches it when captions are first asked for. The backgrounds and plain pointers
# are those of the Windows download, unpacked in $EXTRAS.
mkdir dist/assets
cp -R assets/words assets/fonts dist/assets/
for folder in wallpapers thumbs cursors; do cp -R "${EXTRAS:-assets}/$folder" dist/assets/; done
(cd "build/$system" && blood check --all-errors && blood build --release -o ../bloodscreen)
if [ "$system" = mac ]; then
    app=dist/Bloodscreen.app/Contents
    mkdir -p "$app/MacOS" "$app/Resources"
    cp build/bloodscreen "$app/MacOS/bloodscreen"
    cp -R dist/assets "$app/Resources/assets"
    cp LICENSE THIRD_PARTY_NOTICES.md "$app/Resources/"
    ln -s ../Resources/assets "$app/MacOS/assets"
    version=$(sed -n 's/.*version: "\(.*\)".*/\1/p' package.blood | head -1)
    cat > "$app/Info.plist" <<END
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>CFBundleName</key><string>Bloodscreen</string>
<key>CFBundleIdentifier</key><string>app.tuandev.bloodscreen</string>
<key>CFBundleExecutable</key><string>bloodscreen</string>
<key>CFBundlePackageType</key><string>APPL</string>
<key>CFBundleShortVersionString</key><string>$version</string>
<key>CFBundleVersion</key><string>$version</string>
<key>LSMinimumSystemVersion</key><string>15.0</string>
<key>NSHighResolutionCapable</key><true/>
<key>NSMicrophoneUsageDescription</key><string>To record your voice with the screen.</string>
<key>NSCameraUsageDescription</key><string>To record your webcam with the screen.</string>
</dict></plist>
END
    # Signed for nobody: enough to run, but the Mac asks once whether it may be opened.
    codesign --force --sign - dist/Bloodscreen.app
    (cd dist && ditto -c -k --keepParent Bloodscreen.app "$name")
else
    mkdir dist/bloodscreen
    cp build/bloodscreen dist/bloodscreen/
    cp -R dist/assets LICENSE THIRD_PARTY_NOTICES.md dist/bloodscreen/
    tar czf "dist/$name" -C dist bloodscreen
fi
ls -la "dist/$name"
