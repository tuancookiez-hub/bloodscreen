"""Reads the method numbers and names of Windows' objects from the SDK headers with clang. A tool for the developer only.
python tools/com_table.py            writes tools/com.json (numbers with full signatures) and names.blood from tools/wanted.txt
python tools/com_table.py find TEXT  shows the methods whose signature has TEXT in it"""
import json, os, re, struct, subprocess, sys, uuid
HERE = os.path.dirname(os.path.abspath(__file__)); TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
L = r'E:\blood-tools\llvm\clang+llvm-21.1.8-x86_64-pc-windows-msvc\bin\clang.exe'
VS = r'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
HEAD = '''#define NOMINMAX
#include <windows.h>
#include <initguid.h>
#include <d3d11_4.h>
#include <dxgi1_6.h>
#include <d2d1_3.h>
#include <d2d1effects_2.h>
#include <dwrite_3.h>
#include <wincodec.h>
#include <mfapi.h>
#include <mfidl.h>
#include <mfreadwrite.h>
#include <mferror.h>
#include <codecapi.h>
#include <icodecapi.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <endpointvolume.h>
#include <functiondiscoverykeys_devpkey.h>
#include <windows.graphics.capture.h>
#include <windows.graphics.capture.interop.h>
#include <windows.graphics.directx.direct3d11.interop.h>
#include <objidl.h>
#include <stdio.h>
namespace gc = ABI::Windows::Graphics::Capture;
namespace gd = ABI::Windows::Graphics::DirectX::Direct3D11;
'''
FACES = '''IUnknown ID3D11Device ID3D11DeviceContext ID3D11Texture2D ID3D11Multithread IDXGIDevice1 IDXGIAdapter IDXGIFactory2 IDXGISwapChain2 IDXGISurface
ID2D1Factory1 ID2D1Device ID2D1DeviceContext5 ID2D1Bitmap1 ID2D1SolidColorBrush ID2D1Effect ID2D1PathGeometry1 ID2D1GeometrySink ID2D1RoundedRectangleGeometry ID2D1LinearGradientBrush ID2D1Image ID2D1BitmapBrush1
IDWriteFactory IDWriteFactory5 IDWriteFontSetBuilder1 IDWriteTextFormat IDWriteTextLayout IDWriteFontCollection IDWriteFontFamily IDWriteLocalizedStrings
IWICImagingFactory IWICBitmapDecoder IWICBitmapFrameDecode IWICFormatConverter IWICStream IWICBitmapEncoder IWICBitmapFrameEncode IWICBitmapScaler IWICMetadataQueryWriter IWICPalette IWICBitmap
IMFAttributes IMFMediaType IMFSample IMFMediaBuffer IMF2DBuffer2 IMFDXGIBuffer IMFDXGIDeviceManager IMFSourceReader IMFSinkWriter IMFVideoSampleAllocatorEx IMFMediaSource IMFActivate IMFSinkWriterEx ICodecAPI
IMMDeviceEnumerator IMMDeviceCollection IMMDevice IAudioClient IAudioCaptureClient IAudioRenderClient IAudioClock IPropertyStore IAudioMeterInformation
gc::IGraphicsCaptureItem gc::IDirect3D11CaptureFramePool gc::IDirect3D11CaptureFramePoolStatics2 gc::IDirect3D11CaptureFrame gc::IGraphicsCaptureSession gc::IGraphicsCaptureSession2 gc::IGraphicsCaptureSession3 IGraphicsCaptureItemInterop gd::IDirect3DSurface ::Windows::Graphics::DirectX::Direct3D11::IDirect3DDxgiInterfaceAccess ABI::Windows::Foundation::IClosable'''.split()
def env():
    out = subprocess.run(f'cmd /c ""{VS}" >nul 2>&1 && set"', capture_output=True, text=True).stdout
    return dict(l.split('=', 1) for l in out.splitlines() if '=' in l)
def build():
    e = env(); src = HEAD
    for i, f in enumerate(FACES): src += f'struct T{i} : {f} {{ T{i}(); }}; T{i}::T{i}() {{}}\n'
    p = os.path.join(TMP, 'v.cpp'); open(p, 'w').write(src)
    r = subprocess.run([L, '-std=c++17', '-fms-extensions', '-w', '-Xclang', '-fdump-vtable-layouts', '-c', p, '-o', os.path.join(TMP, 'v.obj')], capture_output=True, text=True, env=e)
    if r.returncode: print(r.stderr[:4000]); sys.exit(1)
    table = {}; cur = None
    for l in r.stdout.splitlines():
        m = re.match(r"VFTable for (.*) \((\d+) entr", l)
        if m:
            t = re.findall(r"'T(\d+)'", l); cur = FACES[int(t[-1])].split('::')[-1] if t else None
            if cur in table: cur = None
            elif cur: table[cur] = []
            continue
        m = re.match(r'\s*(\d+) \| (.*?)( \[pure\])?$', l)
        if m and cur:
            if not m[2].endswith(' RTTI'): table[cur].append(m[2])
        elif not l.strip(): cur = None
    json.dump(table, open(os.path.join(HERE, 'com.json'), 'w'), indent=0)
    return table, e
def main():
    if len(sys.argv) > 2 and sys.argv[1] == 'find':
        t = json.load(open(os.path.join(HERE, 'com.json')))
        for f, ms in t.items():
            for i, s in enumerate(ms):
                if sys.argv[2].lower() in (f + ' ' + s).lower(): print(f, i, s)
        return
    t, e = build(); print({k: len(v) for k, v in t.items()})
    want = [l.split('#')[0].split() for l in open(os.path.join(HERE, 'wanted.txt')) if l.split('#')[0].strip()]
    out = ['/// Method numbers and names of Windows\' objects. Made by tools/com_table.py from the Windows SDK.', 'namespace bloodscreen', '']
    guids = []
    for w in want:
        if w[0] == 'guid': guids.append((w[1], ' '.join(w[2:])))
        else:
            name, face, method = w[0], w[1], w[2]; pick = ' '.join(w[3:])
            hits = [i for i, s in enumerate(t[face]) if re.search(r'::' + method + r'\(', s) and (not pick or pick in s)]
            if len(hits) != 1: print('??', w, [t[face][h] for h in hits]); sys.exit(1)
            out.append(f'priv const {name}: u64 = {hits[0]}')
    src = HEAD + 'void p(const char*n, const GUID&g){ const unsigned long long*q=(const unsigned long long*)&g; printf("%s 0x%016llx 0x%016llx\\n",n,q[0],q[1]); }\nint main(){\n' + ''.join(f'p("{n}", {x});\n' for n, x in guids) + '}\n'
    p = os.path.join(TMP, 'g.cpp'); open(p, 'w').write(src); exe = os.path.join(TMP, 'g.exe')
    r = subprocess.run([L, '-std=c++17', '-fms-extensions', '-w', p, '-o', exe, '-lmfuuid', '-luuid', '-ldxguid', '-ld2d1', '-lwmcodecdspuuid', '-lstrmiids'], capture_output=True, text=True, env=e)
    if r.returncode: print(r.stderr[:3000]); sys.exit(1)
    for l in subprocess.run([exe], capture_output=True, text=True).stdout.splitlines():
        n, a, b = l.split(); out.append(f'priv const {n}: (u64, u64) = ({a}u64, {b}u64)')
    open(os.path.join(HERE, '..', 'names.blood'), 'w', newline='\n').write('\n'.join(out) + '\n'); print(len(out) - 3, 'names')
if __name__ == '__main__': main()
