#!/usr/bin/env python3
"""Emit the Lock-Look formula; self-checks the 1,000-character gate.

The entry is a character-consistency recipe for short AI video: a locked
character sheet, a reusable shot template, seed/reference locking, a single
reused voice profile, and a finishing pass. Keeping the whole formula under
MAX_CHARS forces every block to stay terse enough to paste into a prompt.
"""
import sys
from pathlib import Path

MAX_CHARS = 1000
DEFAULT_DEST = Path("/output/entry.txt")

BLOCKS = (
    'LOCK-LOOK: Pip,9yo fox-eared courier(original).',
    '1 SHEET front/3-4/profile,expr/poses. Anchors verbatim:copper bob/teal ribbon,amber eyes,3 left-cheek freckles,mustard coat,indigo shorts,red boots,head:body1:3.5,#D96C33/#14707A. ref.png;never redesign.',
    "2 SHOT '[anchors][action+emotion][place/time][shot/lens/move][soft key left][flat 2D storybook,16:9]' NEG 'extra fingers,morph face,outfit/colour swap,text,watermark'. 4-6s/action.",
    '3 LOCK fixed seed;ref.png char-ref high weight;LoRA/adapter if any;wardrobe/props/bg fixed/scene;start at prior last frame;cut on motion,hold eyeline/direction;log seed/prompt.',
    '4 VOICE one profile:bright child alto,quick,slight lisp;clone once,reuse. Lines<=12 words;record first,phoneme lip-sync,0.3s tail. Ambience-24dB,music-18dB ducked,SFX on action only.',
    '5 FINISH take>inpaint hands/face>deflicker>interpolate12>24fps>2x upscale last;1080p H.264/24fps,AAC48kHz,-14LUFS. FIX drift:raise ref,shorten;flicker:less motion;voice:reuse;lips:re-time,regen mouth.',
)


def assemble() -> str:
    """Join the blocks and enforce the entry gate before anything is written."""
    text = "\n".join(BLOCKS)
    assert text.strip() and len(text) <= MAX_CHARS, f"gate: {len(text)} chars"
    assert all(line.strip() for line in text.splitlines())
    return text


def main(argv: list[str]) -> int:
    dest = Path(argv[1]) if len(argv) > 1 else DEFAULT_DEST
    text = assemble()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    # Report headroom on stderr so stdout/the file stay exactly the entry.
    print(f"wrote {dest}: {len(text)}/{MAX_CHARS} chars", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
