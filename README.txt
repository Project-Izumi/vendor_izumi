Project Izumi system assets

Lucky Star artwork is sourced from the web, with provenance in
media/ARTWORK-SOURCES.txt. No image-generation service is used.
media/startup.wav is the project owner's locally supplied 25.07-second excerpt
of Motteke! Sailor Fuku, received 2026-12-10. Its encoded fades and PCM samples
are retained byte-for-byte. Music/artwork rights remain with their respective
holders, separate from the software license. Included at the owner's request.

Regenerate from the Android source root (Python 3 and Pillow required):
  python3 vendor/izumi/tools/build_bootanimation.py \
    --font /path/to/BILLO___.TTF

The wordmark uses the uppercase glyphs of Billo Regular. The reference font
has SHA-256 a8f6390cb217d710c716a939804116a139a0d219b79a3c445c4d8c476842eb3c.
The ROM build copies the checked-in animation and does not require the font.

The boot animation is silent. The WAV is retained as source material only.
The twelve frames loop until Android signals boot completion.
