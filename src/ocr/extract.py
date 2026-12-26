"""OCR for two-column Official Bulletin pages (right column first).
Usage: python src/ocr/extract.py data/raw/BO_5184_ar.pdf 6 8
(page numbers are PDF pages, starting at 1)
"""
import os
import sys
from pathlib import Path

import cv2
import pymupdf
import numpy as np
import pytesseract

DPI = 300

# Windows: Tesseract is often not on PATH
WIN = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.path.exists(WIN):
    pytesseract.pytesseract.tesseract_cmd = WIN


def render(page):
    pix = page.get_pixmap(dpi=DPI, colorspace=pymupdf.csGRAY)
    img = np.frombuffer(pix.samples, np.uint8)
    return img.reshape(pix.height, pix.stride)[:, : pix.width]


def split_columns(img):
    h, w = img.shape
    body = img[int(h * 0.08) : int(h * 0.95), :]  # drop header and footer
    # the separator is the darkest vertical line near the middle
    left, right = int(w * 0.40), int(w * 0.60)
    dark = (body[:, left:right] < 160).sum(axis=0)
    x = left + int(dark.argmax())
    return body[:, x + 12 :], body[:, : x - 12]  # right first (Arabic)


def main(pdf, first, last):
    out = Path("data/processed")
    out.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(pdf)
    for n in range(first, last + 1):
        columns = split_columns(render(doc[n - 1]))
        text = "\n".join(
            pytesseract.image_to_string(c, lang="ara", config="--psm 6")
            for c in columns
        )
        (out / f"page_{n:03d}.txt").write_text(text, encoding="utf-8")
        print(f"page {n}: {len(text)} characters")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))