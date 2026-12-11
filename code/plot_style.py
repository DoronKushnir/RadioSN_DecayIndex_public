"""Shared matplotlib style: figure fonts matched to the MNRAS body text.

mnras.cls + newtx sets the paper in Times; STIX is the closest
Times-compatible family that also ships a matching math font.
"""
import matplotlib


def use_paper_fonts():
    matplotlib.rcParams.update({
        'font.family': 'serif',
        'font.serif': ['STIXGeneral', 'STIX Two Text', 'Times New Roman',
                       'Times'],
        'mathtext.fontset': 'stix',
        'pdf.fonttype': 42,
    })
