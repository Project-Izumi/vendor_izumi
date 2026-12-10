#!/usr/bin/env python3
"""Generate an original test cue or validate a replaceable boot WAV asset.

No samples or melody from Motteke! Sailor Fuku are included.
"""
import argparse
import math
from pathlib import Path
import struct
import wave


def validate(path):
    data = Path(path).read_bytes()
    if len(data) < 12 or data[:4] != b'RIFF' or data[8:12] != b'WAVE':
        raise ValueError('Expected a RIFF/WAVE file')
    end = struct.unpack_from('<I', data, 4)[0] + 8
    if end != len(data):
        raise ValueError('RIFF length does not match file')
    offset, fmt, pcm = 12, None, None
    while offset < end:
        if end - offset < 8:
            raise ValueError('Truncated chunk header')
        tag, size = struct.unpack_from('<4sI', data, offset)
        offset += 8
        if size > end - offset:
            raise ValueError('Chunk exceeds file bounds')
        payload = data[offset:offset + size]
        if tag == b'fmt ':
            if fmt is not None or size != 16:
                raise ValueError('Expected one canonical PCM format chunk')
            fmt = struct.unpack('<HHIIHH', payload)
        elif tag == b'data':
            if pcm is not None or fmt is None:
                raise ValueError('Expected one data chunk after format')
            pcm = payload
        offset += size + (size & 1)
    if offset != end or fmt is None or not pcm:
        raise ValueError('Missing or malformed PCM chunks')
    encoding, channels, rate, byte_rate, align, bits = fmt
    if encoding != 1 or channels not in (1, 2) or bits != 16:
        raise ValueError('Boot audio must be signed 16-bit PCM, mono or stereo')
    if rate not in (44100, 48000) or align != channels * 2 or byte_rate != rate * align:
        raise ValueError('Unsupported or inconsistent PCM format')
    if len(pcm) % align:
        raise ValueError('Partial PCM frame')
    return {'channels': channels, 'rate': rate, 'seconds': len(pcm) / byte_rate}


def generate(path):
    rate = 48000
    samples = bytearray()
    # Three soft rising sine tones with silence between them; original test cue.
    for frequency in (440, 550, 660):
        for i in range(rate):
            t = i / rate
            envelope = min(t / .025, 1, max(0, (.65 - t) / .12))
            samples.extend(struct.pack('<h', round(4000 * envelope * math.sin(2 * math.pi * frequency * t))))
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'wb') as f:
        f.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
        f.writeframes(samples)
    return validate(path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('generate-test', 'validate'))
    parser.add_argument('path')
    args = parser.parse_args()
    try:
        print(generate(args.path) if args.action == 'generate-test' else validate(args.path))
    except (ValueError, OSError, wave.Error) as error:
        parser.exit(1, f'{error}\n')
