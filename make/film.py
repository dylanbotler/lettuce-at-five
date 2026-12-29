"""Pictures of the garden, drawn by the snail program itself.
   film.py still OUT.png SEED HOUR WIDTH P [P...]     frames at progress P, stacked
   film.py film OUT.mp4 SEED FROM_HOUR TO_HOUR WIDTH SECONDS
Needs ImageMagick for stills, and FFMPEG set for films."""
import importlib.machinery, importlib.util, math, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
loader = importlib.machinery.SourceFileLoader("snail", os.path.join(here, "..", "snail"))
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_loader("snail", loader)
snail = importlib.util.module_from_spec(spec)
loader.exec_module(snail)
H = 42


def raw(img):
    return bytes(min(255, max(0, int(v + .5))) for row in img for c in row for v in c)


kind, out, seed = sys.argv[1:4]
if kind == "still":
    hour, w, ps = float(sys.argv[4]), int(sys.argv[5]), [float(p) for p in sys.argv[6:]]
    g = snail.Garden(w, H, seed, hour)
    data = b""
    for i, p in enumerate(ps):
        late = max(0, p - 1)
        data += raw(g.frame(g.start + (g.end - g.start) * min(1, p) + 11 * late, wave=i * 1.4, eaten=late))
    subprocess.run(["convert", "-size", f"{w}x{H * len(ps)}", "-depth", "8", "rgb:-", "-scale", "800%", out],
                   input=data, check=True)
else:
    h0, h1, w, secs = float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
    fps, tail = 20, 9
    ff = subprocess.Popen([os.environ["FFMPEG"], "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{w}x{H}", "-r", str(fps), "-i", "-", "-vf", "scale=iw*10:ih*10:flags=neighbor",
                           "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    g = snail.Garden(w, H, seed, h0)
    n = int(secs * fps)
    for f in range(n + tail * fps):
        t, late = f / fps, max(0, (f - n) / fps)
        p = min(1, f / n)
        if f % 4 == 0 and f <= n:
            g.light(h0 + (h1 - h0) * p, g.moon)
        eaten = min(1, late / 6)
        hide = min(1, max(0, late - 6) / 1.2)
        ff.stdin.write(raw(g.frame(g.start + (g.end - g.start) * p + 11 * eaten, hide, t * 1.3, t % 5.3 < .18, eaten)))
    ff.stdin.close()
    sys.exit(ff.wait())
