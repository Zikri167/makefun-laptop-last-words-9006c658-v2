#!/usr/bin/env python3
"""Entry v2 — satu baris terakhir dari laptop yang sekarat."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def final_words() -> str:
    return "At 1% for an hour, flickering. I am either immortal or bad at math and dying."


def check_shape(line: str) -> None:
    if not line.strip():
        raise ValueError("baris entry kosong")
    if line != line.strip():
        raise ValueError("baris entry tidak boleh punya spasi di tepi")
    if "\n" in line or "\r" in line:
        raise ValueError("baris entry harus satu baris fisik")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("baris entry mengandung karakter kontrol")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"panjang baris entry {len(line)} di luar 1-{MAX_CHARS} karakter")


def confirm_written(expected: str) -> None:
    written_lines = OUTPUT_PATH.read_text(encoding="utf-8").splitlines()
    if len(written_lines) != 1:
        raise ValueError("file output harus tepat satu baris fisik")
    if written_lines[0] != expected:
        raise ValueError("isi file output tidak sama dengan baris entry")


def emit() -> None:
    line = final_words()
    check_shape(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    confirm_written(line)


if __name__ == "__main__":
    emit()
