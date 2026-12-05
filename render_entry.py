#!/usr/bin/env python3
"""Render the front page for THE WORLD TODAY, Friday 4 December 2026.

Draws a broadsheet-style front page with Pillow and DejaVu fonts only.
No image model is used: model-generated text garbles, and a newspaper
lives or dies by exact text. Rendering is deterministic: the same
script, fonts and text always produce the same PNG bytes.

Usage: python3 render_entry.py [output-path]
Default output is entry.png next to this script.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (139, 26, 26)
GREY = (96, 92, 80)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, lh, align="left", width=None):
    for line in lines:
        lx = x
        if align == "center":
            lx = x + (width - draw.textlength(line, font=fnt)) / 2
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, x1, y, w=1, fill=INK):
    draw.rectangle([x0, y, x1, y + w - 1], fill=fill)


def story(draw, x, w, y, kicker, headline, deck, max_head_lines=2,
          max_deck_lines=4):
    """One story block: red kicker, serif headline, sans deck."""
    kick_f = font(SANS_B, 18)
    head_f = font(SERIF_B, 26)
    deck_f = font(SANS, 19)
    draw.text((x, y), kicker, font=kick_f, fill=RED)
    y += 26
    head_lines = wrap(draw, headline, head_f, w)
    if len(head_lines) > max_head_lines:
        raise SystemExit(
            "headline too long (%d lines): %r" % (len(head_lines), headline))
    y = draw_lines(draw, head_lines, x, y, head_f, INK, 32)
    y += 6
    deck_lines = wrap(draw, deck, deck_f, w)
    if len(deck_lines) > max_deck_lines:
        raise SystemExit(
            "deck too long (%d lines): %r" % (len(deck_lines), deck))
    draw_lines(draw, deck_lines, x, y, deck_f, INK, 24)
    return y


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Double border frame.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

    # Masthead.
    mast_f = font(SERIF_B, 80)
    masthead = "THE WORLD TODAY"
    mx = (W - d.textlength(masthead, font=mast_f)) / 2
    d.text((mx, 34), masthead, font=mast_f, fill=INK)
    rule(d, 40, 984, 130, 3)
    rule(d, 40, 984, 137, 1)

    # Dateline strip.
    date_f = font(SANS_B, 24)
    side_f = font(SANS, 18)
    dateline = "FRIDAY, 4 DECEMBER 2026"
    dx = (W - d.textlength(dateline, font=date_f)) / 2
    d.text((dx, 148), dateline, font=date_f, fill=INK)
    d.text((40, 152), "VOL. I — No. 1", font=side_f, fill=GREY)
    right = "FIVE STORIES • ONE DAY"
    d.text((984 - d.textlength(right, font=side_f), 152), right,
           font=side_f, fill=GREY)
    rule(d, 40, 984, 184, 1)

    # Lead story: blast at Russia's Sarov nuclear centre.
    d.text((40, 198), "RUSSIA — SAROV", font=font(SANS_B, 20), fill=RED)
    lead_head_f = font(SERIF_B, 46)
    lead_lines = wrap(d, "BLAST AT RUSSIA'S NUCLEAR ARMS CENTRE KILLS FIVE",
                      lead_head_f, 944)
    if len(lead_lines) > 2:
        raise SystemExit("lead headline too long: %r" % (lead_lines,))
    y = draw_lines(d, lead_lines, 40, 224, lead_head_f, INK, 54)
    lead_deck_f = font(SANS, 21)
    lead_deck = (
        "A fire erupted at the Federal Nuclear Centre in Sarov, one of "
        "Russia's most sensitive weapons research sites. Officials say "
        "radiation levels are normal and there is no threat to the public.")
    deck_lines = wrap(d, lead_deck, lead_deck_f, 944)
    if len(deck_lines) > 3:
        raise SystemExit("lead deck too long: %r" % (deck_lines,))
    draw_lines(d, deck_lines, 40, y + 8, lead_deck_f, INK, 27)
    rule(d, 40, 984, 432, 2)

    # Middle row: Hormuz (left), Papua (right).
    col_w = 452
    story(d, 40, col_w, 446, "MIDDLE EAST — STRAIT OF HORMUZ",
          "IRAN SAYS THREE TANKERS HIT MINES IN HORMUZ",
          "The Revolutionary Guards say the tankers exploded and caught "
          "fire overnight; two more vessels turned back to the Gulf. "
          "Reuters could not verify the claim.")
    story(d, 532, col_w, 446, "INDONESIA — PAPUA",
          "PAPUA UNREST DEATH TOLL RISES TO 62",
          "Police say 62 people have died — 39 of them in Wamena — and 69 "
          "were injured after days of unrest that followed the Dec. 1 "
          "independence anniversary.")
    d.line([512, 446, 512, 642], fill=INK, width=1)
    rule(d, 40, 984, 656, 2)

    # Bottom row: fake transcript (left), Gonzalez returns (right).
    story(d, 40, col_w, 670, "RUSSIA — EUROPE",
          "MOSCOW SUMMONS ENVOYS OVER 'FAKE' TRANSCRIPT",
          "Russia summoned the British and French ambassadors after the "
          "Kremlin read out a purported call between PM Burnham and "
          "President Macron; London and Paris call it fake.")
    story(d, 532, col_w, 670, "VENEZUELA — CARACAS",
          "GONZÁLEZ RETURNS TO VENEZUELA AFTER EXILE",
          "The opposition leader widely seen as the winner of the 2024 "
          "election landed in Caracas after more than two years in Spain, "
          "greeted by María Corina Machado.")
    d.line([512, 670, 512, 866], fill=INK, width=1)
    rule(d, 40, 984, 880, 2)

    # Footer.
    foot_f = font(SANS, 15)
    foot = "Sources: Associated Press • Reuters • NPR — full citations in README.md"
    fx = (W - d.textlength(foot, font=foot_f)) / 2
    d.text((fx, 894), foot, font=foot_f, fill=GREY)
    tag_f = font(SANS_B, 14)
    tag = "THE WORLD TODAY  •  FRIDAY, 4 DECEMBER 2026"
    tx = (W - d.textlength(tag, font=tag_f)) / 2
    d.text((tx, 918), tag, font=tag_f, fill=GREY)

    img.save(out, format="PNG", optimize=True)
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
