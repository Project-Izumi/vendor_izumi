Project Izumi system assets

Lucky Star artwork is sourced from the web, with provenance in
media/ARTWORK-SOURCES.txt. No image-generation service is used.
media/startup.wav is the project owner's locally supplied 25.07-second excerpt
of Motteke! Sailor Fuku, received 2026-12-10. Its encoded fades and PCM samples
are retained byte-for-byte. Music/artwork rights remain with their respective
holders, separate from the software license. Included at the owner's request.

Regenerate from the Android source root (Python 3 and Pillow required):
  python3 vendor/izumi/tools/build_bootanimation.py \
    --font external/roboto-fonts/Roboto-Regular.ttf

Use --audio FILE.wav to replace the build-time audio asset. The validator accepts
signed 16-bit PCM mono/stereo at 44.1 or 48 kHz. Invalid assets fail packaging.
The ZIP contains one interruptible looping part and a single unmodified WAV.
No duration or exit delay is added to finish music. Native audio starts once;
after it ends, the visuals loop silently until Android signals boot completion.
The startup-sound Settings toggle is on by default and persists across reboots.
Factory reset restores the default and keeps these assets in the system image.

Audio routing, timing, shutdown and toggle persistence require d2vzw testing.
This repository does not establish that hardware playback works.
