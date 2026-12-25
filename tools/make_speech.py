
"""Turns OpenScreen's Whisper tiny model into assets/speech/whisper-tiny.bin, which speech.blood reads.
python tools/make_speech.py PATH_TO_OPENSCREEN      needs onnx and numpy. A tool for the developer only."""
import json, os, struct, sys
import numpy as np, onnx
from onnx import numpy_helper as nh
SRC = os.path.join(sys.argv[1], 'caption-assets', 'models', 'Xenova', 'whisper-tiny')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'speech'); os.makedirs(OUT, exist_ok=True)
def load(name):
    top = onnx.load(os.path.join(SRC, 'onnx', name)).graph; graphs = [top]; init = {}; mat = {}
    for g in graphs:
        for n in g.node:
            for a in n.attribute:
                if a.g.node: graphs.append(a.g)
    for g in graphs:
        for t in g.initializer: init[t.name] = t
    for g in graphs:
        for n in g.node:
            if n.op_type in ('MatMulInteger', 'ConvInteger'): mat.setdefault(n.name, n.input[1])
    return init, mat
o = open(os.path.join(OUT, 'whisper-tiny.bin'), 'wb'); o.write(b'BSSPEECH')
def floats(a): o.write(np.asarray(a, np.float32).tobytes())
def small(init, name):
    base = name[:-len('_quantized')]; q = nh.to_array(init[name]).astype(np.int32); s = nh.to_array(init[base + '_scale']).reshape(-1); z = nh.to_array(init[base + '_zero_point']).astype(np.int32).reshape(-1)
    assert len(s) == 1, (name, len(s))
    if init[name].data_type == 3: q += 128; z = z + 128
    o.write(struct.pack('<ff', s[0], z[0])); o.write(q.astype(np.uint8).tobytes())
def mel():
    f = np.linspace(0, 8000, 201)
    def to_mel(h): h = np.asarray(h, float); return np.where(h >= 1000, 15 + np.log(np.maximum(h, 1e-9) / 1000) * 27 / np.log(6.4), h * 3 / 200)
    def to_hz(m): return np.where(m >= 15, 1000 * np.exp(np.log(6.4) / 27 * (m - 15)), 200 * m / 3)
    p = to_hz(np.linspace(to_mel(0), to_mel(8000), 82)); d = np.diff(p); s = p[:, None] - f[None]
    w = np.maximum(0, np.minimum(-s[:-2] / d[:-1, None], s[2:] / d[1:, None])); return w * (2 / (p[2:82] - p[:80]))[:, None]
floats(mel())
init, mat = load('encoder_model_quantized.onnx')
def find(mat, *parts):
    hits = {v for k, v in mat.items() if all(p in k for p in parts)}; assert len(hits) == 1, (parts, hits); return hits.pop()
def norm(init, n): floats(nh.to_array(init[n + '.weight' + TAIL])); floats(nh.to_array(init[n + '.bias' + TAIL]))
def linear(init, mat, path, name, bias=True):
    small(init, find(mat, path))
    if bias: floats(nh.to_array(init[name + '.bias' + TAIL]))
TAIL = ''
for c in ('conv1', 'conv2'): small(init, c + '.weight_quantized'); floats(nh.to_array(init[c + '.bias']))
floats(nh.to_array(init['embed_positions.weight']))
def attention(init, mat, l, a, pre=''):
    for p in 'qkv': linear(init, mat, f'layers.{l}/{a}/{p}_proj/', f'{pre}layers.{l}.{a}.{p}_proj', p != 'k')
    linear(init, mat, f'layers.{l}/{a}/out_proj/', f'{pre}layers.{l}.{a}.out_proj')
def feed(init, mat, l, pre=''):
    norm(init, f'{pre}layers.{l}.final_layer_norm')
    for f in ('fc1', 'fc2'): linear(init, mat, f'layers.{l}/{f}/', f'{pre}layers.{l}.{f}')
for l in range(4): norm(init, f'layers.{l}.self_attn_layer_norm'); attention(init, mat, l, 'self_attn'); feed(init, mat, l)
norm(init, 'layer_norm')
init, mat = load('decoder_model_merged_quantized.onnx'); TAIL = '_merged_0'; D = 'model.decoder.'
small(init, D + 'embed_tokens.weight_merged_0_quantized'); floats(nh.to_array(init[D + 'embed_positions.weight_merged_0']))
for l in range(4):
    for a in ('self_attn', 'encoder_attn'): norm(init, f'{D}layers.{l}.{a}_layer_norm'); attention(init, mat, l, a, D)
    feed(init, mat, l, D)
norm(init, D + 'layer_norm')
gen = json.load(open(os.path.join(SRC, 'generation_config.json'))); s = [t for t in gen['suppress_tokens'] if t >= 0]
o.write(struct.pack(f'<I{len(s)}I', len(s), *s))
bs = list(range(33, 127)) + list(range(161, 173)) + list(range(174, 256)); cs = bs[:]; n = 0
for b in range(256):
    if b not in bs: bs.append(b); cs.append(256 + n); n += 1
back = {chr(c): b for b, c in zip(bs, cs)}
v = json.load(open(os.path.join(SRC, 'vocab.json'), encoding='utf8')); words = [b''] * 50257
for w, i in v.items():
    if i < 50257: words[i] = bytes(back[c] for c in w)
for w in words: o.write(bytes([len(w)]) + w)
print(o.tell(), 'bytes')
