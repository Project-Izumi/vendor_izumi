#!/usr/bin/env python3
"""Build Izumi's interruptible animation from existing art and a PCM WAV.

Requires Pillow. No generated character artwork; see media/ARTWORK-SOURCES.txt.
"""
import argparse
import io
import math
from pathlib import Path
import zipfile

from PIL import Image, ImageDraw, ImageFont
from startup_audio import validate


def build(root, font_path, audio, output):
    validate(audio)
    # Half-resolution textures keep the twelve-frame GPU footprint below 12 MiB.
    # Declare the panel-sized canvas; untrimmed frames draw at that size.
    # Texture storage stays half-resolution; audio is stored without changes.
    artwork = Image.open(root / 'media/konata.png').convert('RGB')
    artwork = artwork.resize((360, 640), Image.Resampling.LANCZOS)
    veil = Image.new('RGBA', artwork.size)
    draw = ImageDraw.Draw(veil)
    draw.rounded_rectangle((36, 42, 324, 170), radius=24, fill=(249, 249, 255, 245))
    title = ImageFont.truetype(str(font_path), 46)
    subtitle = ImageFont.truetype(str(font_path), 13)
    draw.text((180, 64), 'Izumi', font=title, anchor='mt', fill='#4C5E96')
    draw.text((180, 118), 'P R O J E C T   I Z U M I', font=subtitle,
              anchor='mt', fill='#586FA8')
    background = Image.alpha_composite(artwork.convert('RGBA'), veil).convert('RGB')
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix('.tmp')
    with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_STORED) as archive:
        def write(name, data):
            info = zipfile.ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
        # 'p' allows immediate exit. Zero repetitions means loop until boot ends.
        # The native callback plays audio on iteration zero only.
        write('desc.txt', b'720 1280 12\np 0 0 part0\n')
        write('part0/audio.wav', audio.read_bytes())
        for index in range(12):
            frame = background.copy()
            painter = ImageDraw.Draw(frame)
            for dot, color in enumerate(('#B5CFFF', '#F0B8D4', '#C9BCEB')):
                radius = 3 + round(2 * (1 + math.cos(2 * math.pi * index / 12 - dot * 2)))
                x = 160 + dot * 20
                painter.ellipse((x-radius, 149-radius, x+radius, 149+radius), fill=color)
            encoded = io.BytesIO()
            frame.save(encoded, format='PNG', optimize=True)
            write(f'part0/{index:04}.png', encoded.getvalue())
    temporary.replace(output)


if __name__ == '__main__':
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', type=Path, required=True,
                        help='Android external/roboto-fonts/Roboto-Regular.ttf')
    parser.add_argument('--audio', type=Path, default=root / 'media/startup.wav')
    parser.add_argument('--output', type=Path, default=root / 'media/bootanimation.zip')
    args = parser.parse_args()
    build(root, args.font, args.audio, args.output)
