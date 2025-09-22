#!/usr/bin/env python3
"""
stego_astropy_quantum.py

Text steganography with a "scientific camouflage" layer:
- Converts payload bytes into a plausible-looking astropy-style report (RA/Dec coordinates)
  and simple simulated qubit states (amplitudes) for each chunk, creating a scientific covertext.
- Also embeds the payload invisibly using zero-width Unicode characters (U+200B / U+200C).
- Decoder extracts invisible channel to recover exact original payload.
- NOTE: This script imports astropy and numpy at runtime. If not installed, install with:
    pip install astropy numpy

Usage (examples):
  python3 stego_astropy_quantum.py encode --host-file host.txt --in secret.bin --out stego.txt --bold
  python3 stego_astropy_quantum.py encode --host-text "Relatório:" --text "Segredo" --out stego.txt
  python3 stego_astropy_quantum.py decode --in stego.txt --out recovered.bin
"""

from __future__ import annotations
import argparse, os, math, sys
from typing import List

# zero-width characters
ZW_ZERO = '\u200B'   # represents '0'
ZW_ONE  = '\u200C'   # represents '1'

HEADER_BITS = 32  # payload length stored as 32-bit header

def bytes_to_bits(b: bytes) -> str:
    return ''.join(f'{byte:08b}' for byte in b)

def bits_to_bytes(bits: str) -> bytes:
    if len(bits) % 8 != 0:
        raise ValueError('bits length must be multiple of 8')
    out = bytearray()
    for i in range(0, len(bits), 8):
        out.append(int(bits[i:i+8], 2))
    return bytes(out)

def build_header(length_bytes: int) -> str:
    if length_bytes >= 2**HEADER_BITS:
        raise ValueError('payload too large for header')
    return f'{length_bytes:032b}'

def parse_header(bits: str) -> int:
    if len(bits) < HEADER_BITS:
        raise ValueError('not enough header bits')
    return int(bits[:HEADER_BITS], 2)

def payload_to_covertext(payload: bytes) -> str:
    """Convert payload bytes to a human-readable scientific covertext.
    Uses astropy-like RA/Dec formatting and simulated qubit states.
    """
    try:
        import numpy as np
        from astropy.coordinates import SkyCoord
        import astropy.units as u
    except Exception:
        np = None

    bits = bytes_to_bits(payload)
    groups = [bits[i:i+24] for i in range(0, len(bits), 24)]
    if len(groups[-1]) < 24:
        groups[-1] = groups[-1].ljust(24, '0')

    lines = []
    lines.append('=== Relatório preliminar de Observações Astro-Quânticas ===')
    lines.append('Fonte: Observatório Experimental - Lote de Medições Simuladas')
    lines.append('Resumo: coordenadas e estados quânticos gerados por conversão binária.\n')

    for gi, g in enumerate(groups):
        val = int(g, 2)
        ra_bits = (val >> 12) & 0xFFF
        dec_bits = val & 0xFFF
        ra_deg = (ra_bits / 4095.0) * 360.0
        dec_deg = (dec_bits / 4095.0) * 180.0 - 90.0

        lower_byte = int(g[-8:], 2)
        theta = (lower_byte / 255.0) * math.pi
        a = math.cos(theta/2.0)
        b = math.sin(theta/2.0)

        if np is not None:
            try:
                coord = SkyCoord(ra=ra_deg, dec=dec_deg, unit='deg', frame='icrs')
                ra_str = coord.ra.to_string(unit=u.degree, decimal=True)
                dec_str = coord.dec.to_string(unit=u.degree, decimal=True, alwayssign=True)
            except Exception:
                ra_str = f'{ra_deg:.6f} deg'
                dec_str = f'{dec_deg:+.6f} deg'
        else:
            ra_str = f'{ra_deg:.6f} deg'
            dec_str = f'{dec_deg:+.6f} deg'

        lines.append(f'Observation #{gi+1:04d}: RA={ra_str}, Dec={dec_str}')
        lines.append(f'  Simulated qubit state |ψ⟩ = {a:.4f}|0⟩ + {b:.4f}|1⟩   (theta={theta:.3f} rad)')
        lines.append('  Notes: sinal fraco; ruído dentro do esperado.\n')

    lines.append('=== Fim do relatório ===')
    return '\n'.join(lines)

def embed_zero_width(host_text: str, payload: bytes, bold: bool = True) -> str:
    payload_bits = bytes_to_bits(payload)
    header = build_header(len(payload))
    all_bits = header + payload_bits

    carriers = [i for i, ch in enumerate(host_text) if not ch.isspace()]
    if len(carriers) == 0:
        raise ValueError('host has no carrier characters')

    bits_per_carrier = math.ceil(len(all_bits) / len(carriers))
    out_chars = []
    bi = 0
    for i, ch in enumerate(host_text):
        out_chars.append(ch)
        if not ch.isspace() and bi < len(all_bits):
            slice_bits = all_bits[bi:bi+bits_per_carrier]
            for bit in slice_bits:
                out_chars.append(ZW_ONE if bit == '1' else ZW_ZERO)
            bi += len(slice_bits)
    encoded = ''.join(out_chars)

    if bold:
        word_bits = payload_bits
        words = encoded.split(' ')
        out_words = []
        wi = 0
        for w in words:
            if wi < len(word_bits) and any(not ch.isspace() for ch in w):
                if word_bits[wi] == '1':
                    for j, ch in enumerate(w):
                        if not ch.isspace():
                            w = w[:j] + '**' + ch + '**' + w[j+1:]
                            break
                wi += 1
            out_words.append(w)
        encoded = ' '.join(out_words)

    return encoded

def extract_zero_width(encoded_text: str) -> bytes:
    bits = []
    i = 0
    text = encoded_text
    while i < len(text):
        ch = text[i]
        if ch.isspace():
            i += 1
            continue
        j = i + 1
        while j < len(text) and text[j] in (ZW_ZERO, ZW_ONE):
            bits.append('0' if text[j] == ZW_ZERO else '1')
            j += 1
        i = j
    if len(bits) < HEADER_BITS:
        raise ValueError('not enough hidden bits (no header)')
    header_bits = ''.join(bits[:HEADER_BITS])
    payload_len = parse_header(header_bits)
    needed = payload_len * 8
    payload_bits = ''.join(bits[HEADER_BITS:HEADER_BITS + needed])
    if len(payload_bits) < needed:
        raise ValueError('hidden payload truncated or corrupted')
    return bits_to_bytes(payload_bits)

def cli_encode(args):
    if args.infile:
        with open(args.infile, 'rb') as f:
            payload = f.read()
    else:
        payload = (args.text or '').encode('utf-8')

    cover = payload_to_covertext(payload)

    if args.host_file:
        with open(args.host_file, 'r', encoding='utf-8') as f:
            host_text = f.read() + '\n\n' + cover
    elif args.host_text:
        host_text = args.host_text + '\n\n' + cover
    else:
        host_text = cover

    stego = embed_zero_width(host_text, payload, bold=args.bold)
    if args.out:
        with open(args.out, 'w', encoding='utf-8') as f:
            f.write(stego)
        print(f'Wrote stego text to {args.out}')
    else:
        print(stego)

def cli_decode(args):
    if args.infile:
        with open(args.infile, 'r', encoding='utf-8') as f:
            st = f.read()
    else:
        st = args.text or ''
    payload = extract_zero_width(st)
    if args.out:
        with open(args.out, 'wb') as f:
            f.write(payload)
        print(f'Wrote recovered payload to {args.out}')
    else:
        try:
            print(payload.decode('utf-8'))
        except Exception:
            import base64
            print(base64.b64encode(payload).decode('ascii'))

def main():
    p = argparse.ArgumentParser(description='Stego with astropy/numpy covertext (astro + qubit simulation).')
    sub = p.add_subparsers(dest='cmd')
    pe = sub.add_parser('encode', help='Embed payload into host text')
    pe.add_argument('--host-file', help='Host text file (UTF-8) to prepend before covertext')
    pe.add_argument('--host-text', help='Host text on command line (string)')
    pe.add_argument('--in', dest='infile', help='Payload file to embed')
    pe.add_argument('--text', help='Payload text (UTF-8) to embed if --in omitted')
    pe.add_argument('--out', help='Output stego text file path (UTF-8)')
    pe.add_argument('--bold', action='store_true', help='Add visible bold markers in covertext')

    pd = sub.add_parser('decode', help='Extract payload from stego text')
    pd.add_argument('--in', dest='infile', help='Stego text file to decode')
    pd.add_argument('--text', help='Stego text on command line')
    pd.add_argument('--out', help='Write recovered payload as binary file')

    args = p.parse_args()
    if args.cmd == 'encode':
        cli_encode(args)
    elif args.cmd == 'decode':
        cli_decode(args)
    else:
        p.print_help()

if __name__ == '__main__':
    main()
