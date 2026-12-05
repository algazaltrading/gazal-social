#!/usr/bin/env python3
"""Minimal HEIC -> JPG: parse HEIF grid, decode HEVC tiles with ffmpeg, stitch with PIL.
usage: heic2jpg.py in.heic out.jpg [maxside]"""
import struct, sys, subprocess, tempfile, os, io
from PIL import Image

def boxes(b, off, end):
    while off < end:
        size, typ = struct.unpack('>I4s', b[off:off+8]); hdr = 8
        if size == 1: size = struct.unpack('>Q', b[off+8:off+16])[0]; hdr = 16
        elif size == 0: size = end - off
        yield typ.decode('latin1'), off + hdr, off + size
        off += size

def main(src, dst, maxside=None):
    b = open(src, 'rb').read()
    meta = next((s, e) for t, s, e in boxes(b, 0, len(b)) if t == 'meta')
    ms = meta[0] + 4
    idat = None; items = {}; iloc = {}; props = []; assoc = {}; refs = {}; primary = None
    for t, s, e in boxes(b, ms, meta[1]):
        if t == 'pitm':
            v = b[s]; primary = struct.unpack('>H' if v == 0 else '>I', b[s+4:s+6 if v == 0 else s+8])[0]
        elif t == 'iinf':
            v = b[s]; p = s + 4; n = struct.unpack('>H' if v == 0 else '>I', b[p:p+(2 if v == 0 else 4)])[0]; p += 2 if v == 0 else 4
            for tt, ss, ee in boxes(b, p, e):
                iv = b[ss]
                if iv >= 2:
                    if iv == 2: iid = struct.unpack('>H', b[ss+4:ss+6])[0]; q = ss + 8
                    else: iid = struct.unpack('>I', b[ss+4:ss+8])[0]; q = ss + 10
                    items[iid] = b[q:q+4].decode('latin1')
        elif t == 'iloc':
            v = b[s]; p = s + 4
            o = b[p] >> 4; l = b[p] & 15; bo = b[p+1] >> 4; isz = (b[p+1] & 15) if v in (1, 2) else 0; p += 2
            if v < 2: n = struct.unpack('>H', b[p:p+2])[0]; p += 2
            else: n = struct.unpack('>I', b[p:p+4])[0]; p += 4
            rd = lambda p, k: (int.from_bytes(b[p:p+k], 'big') if k else 0, p + k)
            for _ in range(n):
                if v < 2: iid = struct.unpack('>H', b[p:p+2])[0]; p += 2
                else: iid = struct.unpack('>I', b[p:p+4])[0]; p += 4
                cm = 0
                if v in (1, 2): cm = struct.unpack('>H', b[p:p+2])[0] & 15; p += 2
                p += 2
                base, p = rd(p, bo)
                ec = struct.unpack('>H', b[p:p+2])[0]; p += 2
                ext = []
                for _ in range(ec):
                    if v in (1, 2) and isz: _, p = rd(p, isz)
                    eo, p = rd(p, o); el, p = rd(p, l)
                    ext.append((base + eo, el))
                iloc[iid] = (cm, ext)
        elif t == 'idat':
            idat = (s, e)
        elif t == 'iref':
            v = b[s]; w = 2 if v == 0 else 4
            for tt, ss, ee in boxes(b, s + 4, e):
                f = int.from_bytes(b[ss:ss+w], 'big'); c = struct.unpack('>H', b[ss+w:ss+w+2])[0]
                to = [int.from_bytes(b[ss+w+2+i*w:ss+w+2+(i+1)*w], 'big') for i in range(c)]
                refs.setdefault((tt, f), []).extend(to)
        elif t == 'iprp':
            for tt, ss, ee in boxes(b, s, e):
                if tt == 'ipco':
                    for pt, ps, pe in boxes(b, ss, ee): props.append((pt, ps, pe))
                elif tt == 'ipma':
                    v = b[ss]; fl = int.from_bytes(b[ss+1:ss+4], 'big'); p = ss + 4
                    n = struct.unpack('>I', b[p:p+4])[0]; p += 4
                    for _ in range(n):
                        if v < 1: iid = struct.unpack('>H', b[p:p+2])[0]; p += 2
                        else: iid = struct.unpack('>I', b[p:p+4])[0]; p += 4
                        c = b[p]; p += 1; lst = []
                        for _ in range(c):
                            if fl & 1: x = struct.unpack('>H', b[p:p+2])[0] & 0x7fff; p += 2
                            else: x = b[p] & 0x7f; p += 1
                            lst.append(x)
                        assoc[iid] = lst
    def data(iid):
        cm, ext = iloc[iid]
        src = b if cm == 0 else b[idat[0]:idat[1]]
        return b''.join(src[o:o+l] for o, l in ext)
    def prop(iid, name):
        for x in assoc.get(iid, []):
            if x and props[x-1][0] == name: return props[x-1]
    def hvcc_nals(iid):
        _, s, e = prop(iid, 'hvcC'); p = s + 22; n = b[p]; p += 1; out = b''
        for _ in range(n):
            p += 1; k = struct.unpack('>H', b[p:p+2])[0]; p += 2
            for _ in range(k):
                ln = struct.unpack('>H', b[p:p+2])[0]; p += 2; out += b'\0\0\0\1' + b[p:p+ln]; p += ln
        return out
    def annexb(d):
        out = b''; p = 0
        while p < len(d):
            ln = struct.unpack('>I', d[p:p+4])[0]; out += b'\0\0\0\1' + d[p+4:p+4+ln]; p += 4 + ln
        return out
    def decode(iid):
        with tempfile.TemporaryDirectory() as td:
            fn = os.path.join(td, 't.hevc'); open(fn, 'wb').write(hvcc_nals(iid) + annexb(data(iid)))
            png = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
            return Image.open(io.BytesIO(png)).convert('RGB')
    if items[primary] == 'grid':
        g = data(primary); rows = g[2] + 1; cols = g[3] + 1
        w, h = (struct.unpack('>HH', g[4:8]) if not (g[1] & 1) else struct.unpack('>II', g[4:12]))
        tiles = refs[('dimg', primary)]
        first = decode(tiles[0]); tw, th = first.size
        img = Image.new('RGB', (cols * tw, rows * th))
        for i, t in enumerate(tiles):
            im = first if i == 0 else decode(t)
            img.paste(im, ((i % cols) * tw, (i // cols) * th))
        img = img.crop((0, 0, w, h))
    else:
        img = decode(primary)
    ir = prop(primary, 'irot')
    if ir:
        a = b[ir[1]] & 3
        img = img.rotate(90 * a, expand=True)
    im_ = prop(primary, 'imir')
    if im_:
        img = img.transpose(Image.FLIP_TOP_BOTTOM if (b[im_[1]] & 1) == 0 else Image.FLIP_LEFT_RIGHT)
    if maxside:
        img.thumbnail((maxside, maxside))
    img.save(dst, quality=92)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
