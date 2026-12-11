#!/usr/bin/env python
"""Download the public survey cutouts used by vlass_sn1979c.py and
sn1970g_archive.py.

The Quick Look (QL), Single Epoch (SE) and LoTSS cutouts are already stored in
data/cutouts/, so this script is only needed to (i) re-fetch them from the
archives and (ii) fetch the wider SN 1979C cutouts (24 MB, not stored) that
vlass_sn1979c.py --wide uses for its flux-scale cross-check.

    python fetch_cutouts.py            # wide SN 1979C cutouts only
    python fetch_cutouts.py --all      # everything, overwriting data/cutouts

VLASS images: NRAO, served by the CADC SODA cutout service.
LoTSS DR2: https://lofar-surveys.org
"""
import argparse
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'data' / 'cutouts'
CADC = 'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync'
SUF = 'image.pbcor.tt0'

SN1979C = dict(ra=185.74445, dec=15.797769, tile='T14t19.J122246+153000',
               epochs=[('1.2', 'v1'), ('2.2', 'v1'), ('3.2', 'v1')],
               se_epochs=['1.2', '2.2', '3.2'])
SN1970G = dict(ra=210.753667, dec=54.242528, tile='T24t15.J140324+543000',
               epochs=[('1.1', 'v2'), ('2.1', 'v1'), ('3.1', 'v1'), ('4.1', 'v1')],
               se_epochs=['2.1', '3.1'])


def names(t, kind):
    if kind == 'ql':
        for ep, ver in t['epochs']:
            for rms in ('', '.rms'):
                yield f"VLASS{ep}.ql.{t['tile']}.10.2048.{ver}.I.iter1.{SUF}{rms}.subim.fits"
    else:
        for ep in t['se_epochs']:
            for rms in ('', '.rms'):
                yield f"VLASS{ep}.se.{t['tile']}.06.2048.v1.I.iter3.{SUF}{rms}.subim.fits"


def get(url, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    print('fetching', out.relative_to(ROOT))
    with urllib.request.urlopen(url, timeout=300) as r:
        out.write_bytes(r.read())


def vlass(t, name, radius, out):
    q = urllib.parse.urlencode({'ID': 'nrao:VLASS/' + name,
                                'CIRCLE': f"{t['ra']} {t['dec']} {radius}"})
    get(CADC + '?' + q, out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--all', action='store_true',
                    help='also re-fetch the stored QL/SE/LoTSS cutouts')
    a = ap.parse_args()
    for n in names(SN1979C, 'ql'):
        if '.rms.' not in n:
            vlass(SN1979C, n, 0.2, ROOT / 'sn1979c' / 'wide' / ('wide_' + n))
    if a.all:
        for key, t in (('sn1979c', SN1979C), ('sn1970g', SN1970G)):
            for kind in ('ql', 'se'):
                for n in names(t, kind):
                    vlass(t, n, 0.03, ROOT / key / kind / ('cut_' + n))
        q = urllib.parse.urlencode({'pos': f"{SN1970G['ra']} {SN1970G['dec']}", 'size': 3})
        get('https://lofar-surveys.org/dr2-cutout.fits?' + q,
            ROOT / 'sn1970g' / 'lotss' / 'lotss_dr2_cut.fits')
