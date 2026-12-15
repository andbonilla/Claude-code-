"""Format variations of Andrea's L'Occitane motion. Her animation is never altered,
only placed in new frames.

  feed   SRC OUT W H         the full motion in W x H: the art sharp in the centre, with the
                              same art enlarged and blurred behind it (as in the Cuba Libre pieces)
  wide   SRC OUT GAP COLOR   16:9 triptych: Tuscania | Sigue la ruta | Santa Elena entering one
                              after the other, left to right, like the route
"""
import subprocess, sys
import numpy as np, cv2

FPS = 30
DEC = 'scale=in_color_matrix=bt709:in_range=tv'
ENC = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
       '-movflags', '+faststart', '-an']


def reader(src, w, h, ss=None, dur=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None: cmd += ['-ss', str(ss)]
    cmd += ['-i', src]
    if dur is not None: cmd += ['-t', str(dur)]
    cmd += ['-vf', f'{DEC},scale={w}:{h}:flags=lanczos,format=rgb24', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


def writer(out, w, h):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p'] + ENC + [out]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def feed(src, out, W, H):
    # band of the 1080x1920 frame that holds every element of all three scenes
    y0, y1 = 100, 1820
    s = H / (y1 - y0)
    fw = int(round(1080 * s)) // 2 * 2
    fh = int(round(1920 * s))
    x = (W - fw) // 2
    top = int(round(y0 * s))
    # feathered edges so the sharp art melts into the blurred one
    side = (W - fw) // 2
    feather = max(40, int(side * 0.45))
    sigma = 9 if side < 150 else 16      # wider sides -> softer, calmer blur
    ramp = np.clip(np.minimum(np.arange(fw), np.arange(fw)[::-1]) / feather, 0, 1)
    ramp = (ramp * ramp * (3 - 2 * ramp)).astype(np.float32)[None, :, None]
    # background: the frame scaled to cover W x H, blurred (computed at 1/4 size)
    bs = max(W / 1080, H / 1920) * 1.06
    bw, bh = int(1080 * bs), int(1920 * bs)
    w = writer(out, W, H)
    for f in reader(src, fw, fh):
        small = cv2.resize(f, (bw // 4, bh // 4), interpolation=cv2.INTER_AREA)
        small = cv2.GaussianBlur(small, (0, 0), sigma)
        bg = cv2.resize(small, (bw, bh), interpolation=cv2.INTER_CUBIC)
        bg = bg[(bh - H) // 2:(bh - H) // 2 + H, (bw - W) // 2:(bw - W) // 2 + W].astype(np.float32)
        fg = f[top:top + H].astype(np.float32)
        reg = bg[:, x:x + fw]
        bg[:, x:x + fw] = reg + (fg - reg) * ramp
        w.stdin.write(np.clip(bg, 0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait()


def wide(src, out, gap, color):
    W, H = 1920, 1080
    col = np.array([int(color[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    pw = (W - 2 * gap) // 3
    ph = int(round(1920 * pw / 1080)) // 2 * 2
    top = (ph - H) // 2
    # (source start, source end, entry time in the 16:9)
    segs = [(0.0, 7.0, 0.0), (8.5, 14.7, 1.5), (16.5, 23.0, 3.0)]
    total = max(e - s + t for s, e, t in segs) + 1.5
    N = int(round(total * FPS))
    fade = int(0.5 * FPS)
    rd = [reader(src, pw, ph, s, e - s) for s, e, t in segs]
    last = [None] * 3
    # waiting background = the sky of the first frame (its right edge, as a smooth vertical gradient)
    first = next(reader(src, pw, ph, 0.0, 0.1))[top:top + H, -12:].mean(axis=1).astype(np.float32)
    ys = np.arange(H, dtype=np.float32); n = H // 2          # fit the sky only (upper half), no hills
    fit = np.stack([np.polyval(np.polyfit(ys[:n], first[:n, c], 1), np.minimum(ys, n)) for c in range(3)], 1)
    sky = np.repeat(fit[:, None, :].astype(np.float32), W, axis=1)
    sky += np.random.default_rng(7).normal(0, 1.3, (H, W, 1)).astype(np.float32)   # fine paper grain, no banding
    w = writer(out, W, H)
    for i in range(N):
        canvas = sky.copy()
        for k, (s, e, t) in enumerate(segs):
            start = int(round(t * FPS))
            if i < start: continue
            if last[k] is None or i - start < int(round((e - s) * FPS)):
                f = next(rd[k], None)
                if f is not None: last[k] = f
            f = last[k][top:top + H].astype(np.float32)
            a = min(1.0, (i - start + 1) / fade)
            a = a * a * (3 - 2 * a)
            x = k * (pw + gap)
            canvas[:, x:x + pw] = canvas[:, x:x + pw] * (1 - a) + f * a
        w.stdin.write(np.clip(canvas, 0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait()


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'feed': feed(sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    if mode == 'wide': wide(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5])
