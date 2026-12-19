"""Run ai-toolkit with safetensors read by plain file reads instead of memory maps.

On this PC, reading the 18 GB FLUX.2-klein-base-9B file (and the Qwen3-8B shards) through a memory map
crashes Python with an access violation, while ordinary reads of the same file are fine (sha256 matches).
This launcher replaces safetensors' load_file and safe_open with plain-read versions, then runs ai-toolkit.

Usage (with ai-toolkit's venv python, cwd E:/ai-toolkit):
    venv/Scripts/python.exe D:/pst-encounters/research/tools/mapgen/aitk_nommap.py CONFIG.yaml
"""
import json, os, runpy, struct, sys

import torch
import safetensors, safetensors.torch

AITK = 'E:/ai-toolkit'
DT = {'BF16': torch.bfloat16, 'F16': torch.float16, 'F32': torch.float32, 'F64': torch.float64,
      'I64': torch.int64, 'I32': torch.int32, 'I16': torch.int16, 'I8': torch.int8, 'U8': torch.uint8,
      'BOOL': torch.bool, 'F8_E4M3': torch.float8_e4m3fn, 'F8_E5M2': torch.float8_e5m2}


def _header(p):
    with open(p, 'rb') as fh:
        n = struct.unpack('<Q', fh.read(8))[0]
        h = json.loads(fh.read(n))
    meta = h.pop('__metadata__', None)
    return h, meta, 8 + n


def _read(p, base, v):
    a, b = v['data_offsets']
    t = torch.empty(b - a, dtype=torch.uint8)
    if b > a:
        with open(p, 'rb') as fh:
            fh.seek(base + a)
            fh.readinto(memoryview(t.numpy()))
    return t.view(DT[v['dtype']]).reshape(v['shape'])


def load_file(filename, device='cpu'):
    h, _, base = _header(filename)
    sd = {}
    with open(filename, 'rb') as fh:
        for k, v in sorted(h.items(), key=lambda kv: kv[1]['data_offsets'][0]):
            a, b = v['data_offsets']
            t = torch.empty(b - a, dtype=torch.uint8)
            fh.seek(base + a)
            fh.readinto(memoryview(t.numpy()))
            t = t.view(DT[v['dtype']]).reshape(v['shape'])
            sd[k] = t if str(device) == 'cpu' else t.to(device)
    return sd


class _Slice:
    """Lazy tensor: read from disk only when indexed (what transformers does to materialize)."""

    def __init__(self, f, k):
        self.f, self.k = f, k

    def get_dtype(self):
        return self.f.h[self.k]['dtype']

    def get_shape(self):
        return list(self.f.h[self.k]['shape'])

    def __getitem__(self, idx):
        return self.f.get_tensor(self.k)[idx]


class safe_open:
    def __init__(self, filename, framework='pt', device='cpu'):
        self.p, self.device = str(filename), device
        self.h, self.meta, self.base = _header(self.p)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def keys(self):
        return list(self.h.keys())

    def offset_keys(self):
        return sorted(self.h, key=lambda k: self.h[k]['data_offsets'][0])

    def metadata(self):
        return self.meta

    def get_tensor(self, k):
        t = _read(self.p, self.base, self.h[k])
        return t if str(self.device) == 'cpu' else t.to(self.device)

    def get_slice(self, k):
        return _Slice(self, k)


safetensors.safe_open = safe_open
safetensors.torch.safe_open = safe_open
safetensors.torch.load_file = load_file

def _free_after_load():
    """flux2_model.load_model keeps its own reference to the transformer state dict until it returns, so the
    CPU copy (9-18 GB) stays alive while the text encoder loads. Empty that dict once the model is built."""
    from extensions_built_in.diffusion_models.flux2.src.model import Flux2
    orig = Flux2.load_from_state_dict.__func__

    def load_from_state_dict(cls, state_dict, *a, **kw):
        model = orig(cls, state_dict, *a, **kw)
        state_dict.clear()
        return model
    Flux2.load_from_state_dict = classmethod(load_from_state_dict)


if __name__ == '__main__':
    os.chdir(AITK)
    sys.path.insert(0, AITK)
    _free_after_load()
    sys.argv = [f'{AITK}/run.py'] + sys.argv[1:]
    runpy.run_path(f'{AITK}/run.py', run_name='__main__')
