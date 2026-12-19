"""Pre-quantize FLUX.2-klein-base-9B to ConvRot int8 so ai-toolkit can train on it with 32 GB of RAM.

ai-toolkit normally reads the whole 18 GB bf16 transformer into RAM and quantizes it there, which runs this PC
out of memory. This reads one tensor at a time (plain reads, no memory map), quantizes every Linear that
ai-toolkit's convrot8 backend accepts on the GPU, and writes a comfy-style checkpoint (".comfy_quant" markers,
format int8_tensorwise + convrot) that ai-toolkit imports directly (toolkit/util/comfy_quant_import.py).

Usage (ai-toolkit's venv python):
    E:/ai-toolkit/venv/Scripts/python.exe D:/pst-encounters/research/tools/mapgen/klein_int8.py SRC.safetensors OUT_DIR
Then point the training config's name_or_path at OUT_DIR.
"""
import json, os, sys, time

import torch

AITK = 'E:/ai-toolkit'
sys.path.insert(0, AITK)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aitk_nommap import _header, _read  # plain-read safetensors helpers
from safetensors.torch import save_file
from extensions_built_in.diffusion_models.flux2.src.model import Flux2
from extensions_built_in.diffusion_models.flux2.flux2_klein_model import Flux2Klein9BModel
from toolkit.util.convrot_quant import ConvRotInt8Quantizer, rotate, quantize_int8_rows


def main():
    src, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    params = Flux2Klein9BModel.get_flux2_params(None)
    model = Flux2.aitk_from_config(params)  # weights on meta: only the module layout is needed
    qz = ConvRotInt8Quantizer(256)
    linears = {n: m for n, m in model.named_modules()
               if isinstance(m, torch.nn.Linear) and qz.can_quantize(m)}
    h, meta, base = _header(src)
    dev = 'cuda'
    sd, nq, t0 = {}, 0, time.time()
    for k, v in sorted(h.items(), key=lambda kv: kv[1]['data_offsets'][0]):
        w = _read(src, base, v)
        pre = k[:-len('.weight')] if k.endswith('.weight') else None
        if pre in linears and w.ndim == 2:
            rot = qz._rot_for(w.shape[1])
            q = torch.empty(w.shape, dtype=torch.int8)
            s = torch.empty(w.shape[0], dtype=torch.float32)
            step = max(1, (256 << 20) // (w.shape[1] * 4))
            for i in range(0, w.shape[0], step):
                qc, sc = quantize_int8_rows(rotate(w[i:i + step].to(dev).float(), rot))
                q[i:i + step], s[i:i + step] = qc.cpu(), sc.cpu()
            conf = {'format': 'int8_tensorwise', 'convrot': True, 'convrot_groupsize': rot}
            sd[k] = q
            sd[pre + '.weight_scale'] = s
            sd[pre + '.comfy_quant'] = torch.tensor(list(json.dumps(conf).encode()), dtype=torch.uint8)
            nq += 1
        else:
            sd[k] = w.clone()
    name = Flux2Klein9BModel.flux2_te_filename
    save_file(sd, os.path.join(out_dir, name), metadata=meta)
    gb = sum(t.numel() * t.element_size() for t in sd.values()) / 1e9
    print(f'quantized {nq}/{len(linears)} linears, {len(sd)} tensors, {gb:.1f} GB, {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
