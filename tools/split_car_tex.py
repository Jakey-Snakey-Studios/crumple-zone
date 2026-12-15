"""Move the pictures embedded in each car file (assets/cars/*.json) into shared files.

Most cars use the same paint, glass and light atlases, but every car file carried its own
base64 copy: 62 MB of pictures (83 MB as text) for 8.4 MB of unique ones. This writes each
unique picture once to assets/cars/tex/<hash>.<ext> and points the car files at it
(uri "tex/<hash>.<ext>", resolved against assets/cars/ by loadModel). Safe to run again.

Usage: python -I tools/split_car_tex.py
"""
import base64, glob, hashlib, json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "cars")
TEX = os.path.join(ROOT, "tex")
os.makedirs(TEX, exist_ok=True)


def kind(raw):
    if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP":
        return "webp", "image/webp"
    if raw[:3] == b"\xff\xd8\xff":
        return "jpg", "image/jpeg"
    if raw[:8] == b"\x89PNG\r\n\x1a\n":
        return "png", "image/png"
    raise ValueError("unknown picture format")


before = after = moved = 0
written = set()
for f in sorted(glob.glob(os.path.join(ROOT, "*.json"))):
    before += os.path.getsize(f)
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    changed = False
    for img in d.get("images", []):
        uri = img.get("uri", "")
        if not uri.startswith("data:"):
            continue
        raw = base64.b64decode(uri.split(",", 1)[1])
        ext, mime = kind(raw)
        name = hashlib.sha1(raw).hexdigest()[:16] + "." + ext
        path = os.path.join(TEX, name)
        if name not in written and not os.path.exists(path):
            with open(path, "wb") as out:
                out.write(raw)
        written.add(name)
        img["uri"] = "tex/" + name
        img["mimeType"] = mime
        moved += 1
        changed = True
    if changed:
        with open(f, "w", encoding="utf-8") as fh:
            json.dump(d, fh, separators=(",", ":"))
    after += os.path.getsize(f)

tex_bytes = sum(os.path.getsize(os.path.join(TEX, n)) for n in os.listdir(TEX))
print(f"pictures moved: {moved}, unique files: {len(os.listdir(TEX))}")
print(f"car files: {before/2**20:.1f} MB -> {after/2**20:.1f} MB, plus shared pictures {tex_bytes/2**20:.1f} MB")
