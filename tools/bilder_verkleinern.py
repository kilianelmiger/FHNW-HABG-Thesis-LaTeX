#!/usr/bin/env python3
# Make reduced copies of large bitmap images for the PDF.
#
# pdfLaTeX embeds every bitmap at full resolution, however small it is printed.
# With the switch smallimages in main.tex set to true, LaTeX writes every use of
# an image with its printed size to build/main.smallimages. This script reads
# that file and writes a reduced copy of each large PNG or JPG to build/klein/
# (same folder structure, same name), plus a stamp in build/klein/stand.tex.
# LaTeX embeds a copy only if its stamp matches the original (size and MD5 of the
# original, MD5 of the copy). Size and layout always come from the original.
# Originals are never changed, moved or deleted. The script writes and deletes
# only inside build/klein/ and refuses to work through symbolic links.
#
# Usage:  python3 tools/bilder_verkleinern.py [path/to/main.smallimages]
# latexmk calls it after each successful pdfLaTeX run, see .latexmkrc.
# Needs Python 3 and Pillow. Without Pillow it only prints a hint.
# The script always exits with code 0, so compiling never stops because of it.
#
# Licence: MIT, see LICENSE.

# ------------------------------------------------------------------ settings
DPI = 300              # target resolution of the copies, pixels per inch on paper
WORTHWHILE = 1.5       # reduce only if the original has at least this many times the needed pixels per side
JPEG_QUALITY = 90      # JPEG quality of the copies, 1 to 95
EXCLUDE = [            # files never reduced, paths as in main.tex, * and ? allowed
    "figures/logos/*",     # logos stay sharp at any zoom
    # "figures/screenshot_messprogramm.png",
]
DPI_PER_FILE = {       # higher target resolution for single files
    # "figures/plan_fein.png": 600,
}
# ------------------------------------------------------------------ end of settings

import fnmatch
import hashlib
import json
import math
import os
import stat
import sys
from pathlib import Path, PurePosixPath

PROJECT = Path(__file__).resolve().parent.parent
OUT_PARTS = ("build", "klein")      # must match preamble/smallimages.tex
DEFAULT_DATA = PROJECT / "build" / "main.smallimages"
STATE_NAME = "stand.json"
STAMP_NAME = "stand.tex"            # read by preamble/smallimages.tex
PT_PER_INCH = 72.27
CHANGED = "smallimages: Kopien geändert"   # .latexmkrc looks for this line
REBUILD_TOLERANCE = 0.10            # keep a copy that is up to 10 % larger than needed, never a smaller one
BITMAP_EXT = {".png", ".jpg", ".jpeg"}
UNSAFE_CHARS = set('\\{}%#~^$&"') | {chr(c) for c in range(32)} | {chr(127)}
DIR_FD = os.open in os.supports_dir_fd and os.stat in os.supports_dir_fd and hasattr(os, "O_NOFOLLOW")


DONE = []            # files written or deleted in this run, for honest error messages


class Unsafe(Exception):
    """A target in build/klein/ or a folder on the way to it is a link or of the wrong type."""


def say(text=""):
    print(text, flush=True)


def ceil(x):
    """Round up, ignoring the rounding noise of TeX sizes such as 1200.004 px."""
    return math.ceil(x - 0.05)


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest().upper()


# ------------------------------------------------------------------ safe output
class OutDir:
    """Folder below the project, opened step by step without following links.

    All writes and deletes go through the descriptor of the checked folder, so a
    link swapped in later cannot redirect them (where the system supports it).
    """

    def __init__(self, parts, create):
        self.parts = tuple(parts)
        self.fd = None
        self.path = PROJECT.joinpath(*self.parts)
        if DIR_FD:
            fd = os.open(PROJECT, os.O_RDONLY | os.O_DIRECTORY)
            try:
                for i, part in enumerate(self.parts):
                    try:
                        st = os.stat(part, dir_fd=fd, follow_symlinks=False)
                    except FileNotFoundError:
                        if not create:
                            os.close(fd)
                            return                      # self.fd stays None: folder missing
                        os.mkdir(part, dir_fd=fd)
                        st = os.stat(part, dir_fd=fd, follow_symlinks=False)
                    if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
                        raise Unsafe("/".join(self.parts[: i + 1]))
                    nfd = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                    os.close(fd)
                    fd = nfd
            except BaseException:
                os.close(fd)
                raise
            self.fd = fd
        else:                                     # fallback without dir_fd, not tested
            here = PROJECT
            for i, part in enumerate(self.parts):
                here = here / part
                if not os.path.lexists(here):
                    if not create:
                        self.path = None
                        return
                    os.mkdir(here)
                st = os.lstat(here)
                if stat.S_ISLNK(st.st_mode) or not stat.S_ISDIR(st.st_mode):
                    raise Unsafe("/".join(self.parts[: i + 1]))

    @property
    def exists(self):
        return self.fd is not None if DIR_FD else self.path is not None

    def close(self):
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None

    def _lstat(self, name):
        try:
            if DIR_FD:
                return os.stat(name, dir_fd=self.fd, follow_symlinks=False)
            return os.lstat(self.path / name)
        except FileNotFoundError:
            return None

    def write(self, name, writer):
        """Write a file atomically. writer(fileobject) fills it."""
        self.check(name)
        tmp = f".tmp_{os.urandom(8).hex()}"       # short, names may use the full length allowed
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
        fd = os.open(tmp, flags, 0o666, dir_fd=self.fd) if DIR_FD else os.open(self.path / tmp, flags, 0o666)
        try:
            with os.fdopen(fd, "wb") as f:
                writer(f)
            if DIR_FD:
                os.replace(tmp, name, src_dir_fd=self.fd, dst_dir_fd=self.fd)
            else:
                os.replace(self.path / tmp, self.path / name)
        except BaseException:
            try:
                if DIR_FD:
                    os.unlink(tmp, dir_fd=self.fd)
                else:
                    os.unlink(self.path / tmp)
            except FileNotFoundError:
                pass
            raise
        DONE.append("/".join(self.parts + (name,)))

    def check(self, name):
        """Raise Unsafe if name exists and is not a regular file."""
        st = self._lstat(name)
        if st is not None and not stat.S_ISREG(st.st_mode):
            raise Unsafe("/".join(self.parts + (name,)))

    def read(self, name):
        st = self._lstat(name)
        if st is None or not stat.S_ISREG(st.st_mode):
            return None
        if DIR_FD:
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=self.fd)
            with os.fdopen(fd, "rb") as f:
                return f.read()
        return (self.path / name).read_bytes()

    def remove(self, name):
        """Delete a regular file. Links and folders are left alone."""
        st = self._lstat(name)
        if st is None:
            return False
        if not stat.S_ISREG(st.st_mode):
            raise Unsafe("/".join(self.parts + (name,)))
        if DIR_FD:
            os.unlink(name, dir_fd=self.fd)
        else:
            os.unlink(self.path / name)
        DONE.append("/".join(self.parts + (name,)))
        return True

    def is_empty(self):
        return not (os.listdir(self.fd) if DIR_FD else os.listdir(self.path))


def copy_dir(rel, create):
    """OutDir for the folder of the copy of rel (a PurePosixPath)."""
    return OutDir(OUT_PARTS + rel.parent.parts, create)


def check_targets(rels):
    """Raise Unsafe before anything is written if one of the targets is a link."""
    targets = [(OUT_PARTS, STATE_NAME), (OUT_PARTS, STAMP_NAME)]
    targets += [(OUT_PARTS + rel.parent.parts, rel.name) for rel in rels]
    for parts, name in targets:
        d = OutDir(parts, create=False)
        try:
            if d.exists:
                d.check(name)
        finally:
            d.close()


def remove_copy(rel):
    """Delete the copy of rel and folders left empty below build/klein/."""
    d = copy_dir(rel, create=False)
    try:
        if not d.exists:
            return False
        removed = d.remove(rel.name)
    finally:
        d.close()
    parts = list(rel.parent.parts)
    while parts:
        d = OutDir(OUT_PARTS + tuple(parts), create=False)
        try:
            empty = d.exists and d.is_empty()
        finally:
            d.close()
        if not empty:
            break
        parent = OutDir(OUT_PARTS + tuple(parts[:-1]), create=False)
        try:
            if DIR_FD:
                os.rmdir(parts[-1], dir_fd=parent.fd)
            else:
                os.rmdir(parent.path / parts[-1])
        finally:
            parent.close()
        parts.pop()
    return removed


# ------------------------------------------------------------------ uses
def read_uses(path):
    """Read build/main.smallimages: one line per use, 'kind width height name'."""
    uses = []
    for line in path.read_bytes().split(b"\n"):
        line = line.rstrip(b"\r")
        if not line:
            continue
        parts = line.split(b" ", 3)
        if len(parts) != 4:
            continue
        kind = parts[0].decode("ascii", "replace")
        try:
            w = float(parts[1].decode("ascii").removesuffix("pt"))
            h = float(parts[2].decode("ascii").removesuffix("pt"))
        except ValueError:
            continue
        uses.append((kind, w, h, parts[3]))
    return uses


def normalize(raw):
    """Path of the original relative to the project, or None if it is not usable."""
    name = raw.decode("utf-8", "surrogateescape")
    if any(c in UNSAFE_CHARS for c in name):
        return None
    p = PurePosixPath(name)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        return None
    return PurePosixPath(*[x for x in p.parts if x != "."])


# ------------------------------------------------------------------ images
def png_header(path):
    """Bit depth and colour type from the PNG header, or None."""
    with open(path, "rb") as f:
        head = f.read(26)
    if len(head) < 26 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    return head[24], head[25]


def unsupported(path, im):
    """Reason why an image is left alone, or None."""
    if im.format == "PNG":
        head = png_header(path)
        if head is None:
            return "PNG-Kopf nicht lesbar"
        depth, ctype = head
        if ctype == 3:
            return "Palettenbild"
        if depth != 8:
            return f"{depth} Bit je Kanal"
        if im.mode not in ("L", "LA", "RGB", "RGBA"):
            return f"Farbmodus {im.mode}"
    elif im.format == "JPEG":
        if im.mode not in ("L", "RGB"):
            return f"Farbmodus {im.mode}"
    else:
        return f"Format {im.format}"
    return None


def write_copy(Image, src, rel, size):
    """Write the reduced copy. Returns (bytes, MD5) of the copy."""
    with Image.open(src) as im:
        fmt = im.format
        info = dict(im.info)
        sampling = None
        if fmt == "JPEG":
            from PIL import JpegImagePlugin
            sampling = JpegImagePlugin.get_sampling(im)
        small = im.resize(size, getattr(Image, "Resampling", Image).LANCZOS, reducing_gap=3.0)
    kwargs = {}
    if info.get("icc_profile"):
        kwargs["icc_profile"] = info["icc_profile"]
    if fmt == "PNG":
        if "transparency" in info and small.mode in ("L", "RGB"):
            kwargs["transparency"] = info["transparency"]
    else:
        kwargs["quality"] = JPEG_QUALITY
        if sampling in (0, 1, 2):
            kwargs["subsampling"] = sampling
    def writer(f):
        small.save(f, format=fmt, **kwargs)      # no exif: EXIF and GPS are dropped

    d = copy_dir(rel, create=True)
    try:
        d.write(rel.name, writer)
        data = d.read(rel.name)
    finally:
        d.close()
    return len(data), hashlib.md5(data).hexdigest().upper()


# ------------------------------------------------------------------ state
def load_state(out):
    try:
        data = out.read(STATE_NAME) if out.exists else None
        return json.loads(data.decode("utf-8")) if data else {}
    except (OSError, ValueError, Unsafe):
        return {}


def mb(n):
    return f"{n / 1e6:.1f} MB" if n >= 1e5 else f"{n / 1e3:.0f} kB"


# ------------------------------------------------------------------ main
def run(data_path):
    try:
        from PIL import Image
    except ImportError:
        say("smallimages: Pillow fehlt, es entstehen keine neuen Kopien.")
        say("  Installieren unter Ubuntu: sudo apt install python3-pil")
        return
    Image.MAX_IMAGE_PIXELS = None    # own files, very large photos are expected

    if not data_path.is_file():
        say(f"smallimages: {data_path} fehlt. Schalter smallimages in main.tex auf true stellen und kompilieren.")
        return
    uses = read_uses(data_path)
    draft = any(kind == "draft" for kind, *_ in uses)

    used, raws, skipped, rotated = {}, {}, set(), set()
    for kind, w, h, raw in uses:
        rel = normalize(raw)
        if kind == "use":
            key = rel if rel is not None else raw
            old = used.get(key, (0.0, 0.0))
            used[key] = (max(old[0], w), max(old[1], h))
            raws.setdefault(key, set()).add(raw)
        elif kind in ("skip", "attr", "bbox"):
            skipped.add(rel if rel is not None else raw)
        elif kind == "rot":
            rotated.add(rel if rel is not None else raw)

    out = OutDir(OUT_PARTS, create=False)
    try:
        state = load_state(out)
    finally:
        out.close()
    old_images = state.get("images", {})
    old_rels = [normalize(r.encode("utf-8", "surrogateescape")) for r in old_images]
    check_targets([r for r in [*used, *old_rels]
                   if isinstance(r, PurePosixPath) and r.suffix.lower() in BITMAP_EXT])
    settings = {"dpi": DPI, "worthwhile": WORTHWHILE, "quality": JPEG_QUALITY, "per_file": DPI_PER_FILE}
    new_images, rows, skipped_rows = {}, [], []
    changed = False
    total_orig = total_copy = 0

    for key in sorted(used, key=str):
        shown = key if isinstance(key, PurePosixPath) else key.decode("utf-8", "replace")
        try:
            if not isinstance(key, PurePosixPath):
                skipped_rows.append((str(shown), "Dateiname mit Sonderzeichen oder ausserhalb des Projektordners"))
                continue
            rel = key
            relstr = str(rel)
            if rel.suffix.lower() not in BITMAP_EXT:
                continue                                    # vector graphics and others: never touched
            if any(fnmatch.fnmatch(relstr, p) or fnmatch.fnmatch(rel.name, p) for p in EXCLUDE):
                skipped_rows.append((relstr, "Ausnahme"))
                continue
            src = PROJECT / relstr
            if not src.is_file():
                skipped_rows.append((relstr, "Original nicht gefunden"))
                continue
            req_w, req_h = used[key]
            dpi_target = DPI_PER_FILE.get(relstr, DPI)
            need = (max(1, ceil(req_w / PT_PER_INCH * dpi_target)),
                    max(1, ceil(req_h / PT_PER_INCH * dpi_target)))
            with Image.open(src) as im:
                reason = unsupported(src, im)
                orig_px = im.size
            if reason:
                skipped_rows.append((relstr, reason))
                continue
            scale = max(need[0] / orig_px[0], need[1] / orig_px[1])
            if scale * WORTHWHILE > 1:
                skipped_rows.append((relstr, f"lohnt nicht ({orig_px[0]}×{orig_px[1]} px, nötig {need[0]}×{need[1]})"))
                continue
            size = (max(1, ceil(orig_px[0] * scale)), max(1, ceil(orig_px[1] * scale)))
            orig_bytes = src.stat().st_size
            orig_md5 = md5_file(src)
            old = old_images.get(relstr)
            rebuild = (
                old is None
                or old.get("settings") != settings
                or old.get("orig_md5") != orig_md5
                or any(n > o or n < (1 - REBUILD_TOLERANCE) * o for n, o in zip(need, old.get("need", (1, 1))))
            )
            if not rebuild:                                 # copy still there and unchanged?
                d = copy_dir(rel, create=False)
                try:
                    data = d.read(rel.name) if d.exists else None
                finally:
                    d.close()
                rebuild = data is None or hashlib.md5(data).hexdigest().upper() != old.get("copy_md5")
            if rebuild:
                copy_bytes, copy_md5 = write_copy(Image, src, rel, size)
                entry = {"settings": settings, "orig_md5": orig_md5, "orig_bytes": orig_bytes,
                         "need": list(need), "copy": list(size), "copy_bytes": copy_bytes,
                         "copy_md5": copy_md5}
                changed = True
                status = "neu"
            else:
                entry = dict(old)
                status = "unverändert"
            # stamp keys: MD5 of each spelling of the name LaTeX used, e.g. with or without ./
            entry["keys"] = sorted(hashlib.md5(raw).hexdigest().upper() for raw in raws[key])
            new_images[relstr] = entry
            total_orig += orig_bytes
            total_copy += entry["copy_bytes"]
            rows.append((relstr, orig_px, tuple(entry["copy"]), orig_bytes, entry["copy_bytes"], status))
        except Unsafe:
            raise
        except Exception as exc:                            # one bad image must not stop the others
            skipped_rows.append((str(shown), f"Fehler: {exc!r}"))

    # Copies no longer used, no longer reduced or failed. In draft mode the
    # images drawn as frames are missing from the list, so their copies stay.
    seen = {str(k) for k in used} | {str(k) for k in skipped | rotated}
    removed = []
    for relstr in sorted(set(old_images) - set(new_images)):
        if draft and relstr not in seen:
            new_images[relstr] = old_images[relstr]
            continue
        rel = normalize(relstr.encode("utf-8", "surrogateescape"))
        if rel is not None and remove_copy(rel):
            removed.append(relstr)
        changed = True
    stamps = sorted({(k, e["orig_bytes"], e["orig_md5"], e["copy_md5"])
                     for e in new_images.values() for k in e.get("keys", [])})

    out = OutDir(OUT_PARTS, create=True)
    try:
        text = "% Written by tools/bilder_verkleinern.py. Do not edit.\n" + "".join(
            f"{k} {b} {m} {c}\n" for k, b, m, c in stamps)
        old_text = out.read(STAMP_NAME)
        if old_text is None or old_text.decode("utf-8", "replace") != text:
            out.write(STAMP_NAME, lambda f: f.write(text.encode("utf-8")))
            changed = True
        out.write(STATE_NAME, lambda f: f.write(json.dumps(
            {"images": new_images}, indent=1, ensure_ascii=False,
            sort_keys=True).encode("utf-8")))
    finally:
        out.close()

    say("smallimages: verkleinerte Kopien in build/klein/")
    if draft:
        say("  Entwurfsmodus: Bilder als Rahmen stehen nicht in der Liste, ihre Kopien bleiben.")
    for rel, opx, cpx, ob, cb, status in rows:
        say(f"  {rel}: {opx[0]}×{opx[1]} px, {mb(ob)} -> {cpx[0]}×{cpx[1]} px, {mb(cb)} ({status})")
    for rel, why in skipped_rows:
        say(f"  {rel}: Original, {why}")
    for rel in sorted(str(s) for s in skipped):
        say(f"  {rel}: mindestens einmal mit trim, clip, viewport, bb oder decode gesetzt, dort bleibt das Original")
    for rel in sorted(str(s) for s in rotated):
        say(f"  {rel}: mindestens einmal mit angle gedreht, dort bleibt das Original")
    for rel in removed:
        say(f"  {rel}: Kopie entfernt")
    if rows:
        say(f"  Summe: Originale {mb(total_orig)}, Kopien {mb(total_copy)} "
            f"(Dateigrössen, im PDF kann der Unterschied anders sein)")
    if changed:
        say(CHANGED)


def done_text():
    if not DONE:
        return "Es wurde nichts geschrieben und nichts gelöscht."
    return "Vorher geschrieben oder gelöscht: " + ", ".join(DONE)


def main():
    data_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DATA
    if not data_path.is_absolute():
        data_path = Path.cwd() / data_path
    try:
        run(data_path)
    except Unsafe as exc:
        say(f"smallimages: {exc} ist ein symbolischer Link oder hat den falschen Typ. "
            f"Aus Sicherheitsgründen bricht das Skript ab. {done_text()}")
    except Exception as exc:          # never stop the compilation
        say(f"smallimages: Fehler, das Skript bricht ab: {exc!r}. {done_text()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
