"""Small client for a local ComfyUI server plus graph builders for the map experiments.

Server: started by hand on 127.0.0.1:8199 with input E:/pst-mapgen/in and output E:/pst-mapgen/out.
"""
import json, time, sys, urllib.request, urllib.error

URL = 'http://127.0.0.1:8199'


def n(cls, **inputs):
    return {'class_type': cls, 'inputs': inputs}


def post(graph):
    req = urllib.request.Request(URL + '/prompt', json.dumps({'prompt': graph}).encode(),
                                 {'Content-Type': 'application/json'})
    try:
        return json.load(urllib.request.urlopen(req))['prompt_id']
    except urllib.error.HTTPError as e:
        print(e.read().decode()[:3000]); raise


def wait(pid, t0=None, quiet=False):
    t0 = t0 or time.time()
    while True:
        h = json.load(urllib.request.urlopen(f'{URL}/history/{pid}'))
        if pid in h:
            st = h[pid]['status']
            if st['status_str'] != 'success':
                print('ERROR', repr([m for m in st['messages'] if 'error' in m[0]])[:2500])
            files = [x['filename'] for o in h[pid]['outputs'].values() for x in o.get('images', [])]
            if not quiet:
                print('%.0fs' % (time.time() - t0), files, flush=True)
            return files
        time.sleep(2)


def run(graph):
    t = time.time()
    return wait(post(graph), t)


# ---------------------------------------------------------------- FLUX.2 klein 4B

def klein(name, prompt, W, H, seed, refs=(), init=None, denoise=1.0, steps=4, loras=(),
          unet='flux-2-klein-4b.safetensors', cfg=1.0, neg=None):
    """Text-to-image or multi-reference edit with FLUX.2 klein.

    refs: input image names used as reference latents (image 1, image 2 ...).
    init: input image for img2img (encoded as the starting latent, partial denoise).
    loras: [(file, strength)].
    """
    # klein 9B pairs with Qwen3 8B, the 4B with Qwen3 4B. GGUF files (Q4 quants) load through ComfyUI-GGUF.
    if unet.endswith('.gguf'):
        u = n('UnetLoaderGGUF', unet_name=unet)
    else:
        u = n('UNETLoader', unet_name=unet, weight_dtype='default')
    if '9b' in unet.lower():
        c = n('CLIPLoaderGGUF', clip_name='Qwen3-8B-Q4_K_M.gguf', type='flux2')
    else:
        c = n('CLIPLoader', clip_name='qwen_3_4b.safetensors', type='flux2', device='default')
    g = {
        'u': u,
        'c': c,
        'v': n('VAELoader', vae_name='flux2-vae.safetensors'),
        'p0': n('CLIPTextEncode', clip=['c', 0], text=prompt),
    }
    model = ['u', 0]
    for i, (f, s) in enumerate(loras):
        g[f'l{i}'] = n('LoraLoaderModelOnly', model=model, lora_name=f, strength_model=s)
        model = [f'l{i}', 0]
    cond = ['p0', 0]
    for i, r in enumerate(refs):
        g[f'ri{i}'] = n('LoadImage', image=r)
        g[f'rs{i}'] = n('ImageScaleToTotalPixels', image=[f'ri{i}', 0], upscale_method='lanczos', megapixels=1.0,
                        resolution_steps=16)
        g[f're{i}'] = n('VAEEncode', pixels=[f'rs{i}', 0], vae=['v', 0])
        g[f'rl{i}'] = n('ReferenceLatent', conditioning=cond, latent=[f're{i}', 0])
        cond = [f'rl{i}', 0]
    if neg:
        g['n0'] = n('CLIPTextEncode', clip=['c', 0], text=neg)
        ncond = ['n0', 0]
        for i, r in enumerate(refs):
            g[f'nl{i}'] = n('ReferenceLatent', conditioning=ncond, latent=[f're{i}', 0])
            ncond = [f'nl{i}', 0]
    else:
        g['n0'] = n('ConditioningZeroOut', conditioning=cond)
        ncond = ['n0', 0]
    if init:
        g['ii'] = n('LoadImage', image=init)
        g['lat'] = n('VAEEncode', pixels=['ii', 0], vae=['v', 0])
    else:
        g['lat'] = n('EmptyFlux2LatentImage', width=W, height=H, batch_size=1)
    full = steps if denoise >= 1 else max(steps, round(steps / denoise))
    g['sch'] = n('Flux2Scheduler', steps=full, width=W, height=H)
    sig = ['sch', 0]
    if denoise < 1:
        g['split'] = n('SplitSigmasDenoise', sigmas=['sch', 0], denoise=denoise)
        sig = ['split', 1]
    g.update({
        'g': n('CFGGuider', model=model, positive=cond, negative=ncond, cfg=cfg),
        'ks': n('KSamplerSelect', sampler_name='euler'),
        'no': n('RandomNoise', noise_seed=seed),
        's': n('SamplerCustomAdvanced', noise=['no', 0], guider=['g', 0], sampler=['ks', 0], sigmas=sig,
               latent_image=['lat', 0]),
        'd': n('VAEDecode', samples=['s', 0], vae=['v', 0]),
        'o': n('SaveImage', images=['d', 0], filename_prefix=name),
    })
    return g


# ---------------------------------------------------------------- Krea 2 turbo

def krea(name, prompt, W, H, seed, refs=(), init=None, denoise=1.0, loras=(), steps=8):
    g = {
        'u': n('UNETLoader', unet_name='krea2_turbo_fp8_scaled.safetensors', weight_dtype='default'),
        'c': n('CLIPLoader', clip_name='qwen3vl_4b_fp8_scaled.safetensors', type='krea2', device='default'),
        'v': n('VAELoader', vae_name='qwen_image_vae.safetensors'),
    }
    model = ['u', 0]
    for i, (f, s) in enumerate(loras):
        g[f'l{i}'] = n('LoraLoaderModelOnly', model=model, lora_name=f, strength_model=s)
        model = [f'l{i}', 0]
    g['m'] = n('ModelSamplingFlux', model=model, max_shift=1.15, base_shift=.5, width=W, height=H)
    if refs:
        e = n('TextEncodeQwenImageEditPlus', clip=['c', 0], vae=['v', 0], prompt=prompt)
        for i, r in enumerate(refs):
            g[f'r{i}'] = n('LoadImage', image=r)
            e['inputs'][f'image{i + 1}'] = [f'r{i}', 0]
        g['e'] = e
        g['p'] = n('FluxKontextMultiReferenceLatentMethod', conditioning=['e', 0],
                   reference_latents_method='index_timestep_zero')
    else:
        g['p'] = n('CLIPTextEncode', clip=['c', 0], text=prompt)
    g['neg'] = n('ConditioningZeroOut', conditioning=['p', 0])
    if init:
        g['i'] = n('LoadImage', image=init)
        g['l'] = n('VAEEncode', pixels=['i', 0], vae=['v', 0])
    else:
        g['l'] = n('EmptyLatentImage', width=W, height=H, batch_size=1)
    g['s'] = n('KSampler', model=['m', 0], seed=seed, steps=steps if denoise == 1 else max(steps, round(steps / denoise)),
               cfg=1, sampler_name='euler', scheduler='simple', positive=['p', 0], negative=['neg', 0],
               latent_image=['l', 0], denoise=denoise)
    g['d'] = n('VAEDecode', samples=['s', 0], vae=['v', 0])
    g['o'] = n('SaveImage', images=['d', 0], filename_prefix=name)
    return g


def sheet(files, out, cols=3, w=640, h=480, labels=None):
    """Contact sheet of output images (paths)."""
    from PIL import Image, ImageDraw
    rows = (len(files) + cols - 1) // cols
    s = Image.new('RGB', (cols * (w + 6), rows * (h + 6)), (0, 0, 0))
    d = ImageDraw.Draw(s)
    for i, f in enumerate(files):
        im = Image.open(f).convert('RGB').resize((w, h))
        x, y = (i % cols) * (w + 6), (i // cols) * (h + 6)
        s.paste(im, (x, y))
        if labels:
            d.rectangle((x, y, x + 8 * len(labels[i]) + 8, y + 16), fill=(0, 0, 0))
            d.text((x + 4, y + 2), labels[i], fill=(255, 255, 0))
    s.save(out)
