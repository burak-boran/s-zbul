#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sözbul - Türkçe Kelime Bulmaca
"""

import os
import random
import sys
import tkinter as tk
from tkinter import messagebox

# ----------------------------------------------------------------------
# Sabitler
# ----------------------------------------------------------------------

WORD_LENGTH = 5
MAX_GUESSES = 6

TR_ALPHABET = list("ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ")

COLOR_BG = "#121213"
COLOR_TILE_EMPTY = "#121213"
COLOR_TILE_BORDER = "#3a3a3c"
COLOR_TILE_FILLED_BORDER = "#565758"
COLOR_TEXT = "#ffffff"

COLOR_CORRECT = "#538d4e"   # yeşil - doğru harf, doğru yer
COLOR_PRESENT = "#b59f3b"   # sarı  - kelimede var, yanlış yer
COLOR_ABSENT = "#3a3a3c"    # gri   - kelimede yok
COLOR_KEY_DEFAULT = "#818384"

_TR_UPPER_MAP = str.maketrans({
    "i": "İ", "ı": "I",
    "ç": "Ç", "ğ": "Ğ", "ö": "Ö", "ş": "Ş", "ü": "Ü",
})


def turkish_upper(s: str) -> str:
    return s.translate(_TR_UPPER_MAP).upper()


def load_word_list(path: str):
    words = []
    if not os.path.exists(path):
        return words
    with open(path, encoding="utf-8") as f:
        for line in f:
            w = turkish_upper(line.strip())
            if len(w) == WORD_LENGTH:
                words.append(w)
    return words


# ----------------------------------------------------------------------
# Oyun mantığı
# ----------------------------------------------------------------------

def evaluate_guess(guess: str, secret: str):
    result = ["absent"] * WORD_LENGTH
    secret_chars = list(secret)

    for i in range(WORD_LENGTH):
        if guess[i] == secret_chars[i]:
            result[i] = "correct"
            secret_chars[i] = None

    for i in range(WORD_LENGTH):
        if result[i] == "correct":
            continue
        if guess[i] in secret_chars:
            result[i] = "present"
            secret_chars[secret_chars.index(guess[i])] = None

    return result


# ----------------------------------------------------------------------
# Arayüz
# ----------------------------------------------------------------------

class WordleApp(tk.Tk):
    def __init__(self, word_list):
        super().__init__()
        self.title("Sözbul")
        self.configure(bg=COLOR_BG)
        self.resizable(False, False)

        # PyInstaller geçici dizini kontrolü
        self.base_dir = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
        
        # Pencere sol üst ikonu
        icon_path = os.path.join(self.base_dir, "ikon.ico")
        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

        self.word_list = word_list
        self.valid_words = set(word_list)

        self.tiles = []
        self.key_buttons = {}
        self.current_row = 0
        self.current_col = 0
        self.game_over = False
        self.secret = ""

        self._build_ui()
        self.new_game()

        self.bind("<Key>", self._on_physical_key)

    def _build_ui(self):
        # Başlık ve Logo Frame'i
        header_frame = tk.Frame(self, bg=COLOR_BG)
        header_frame.grid(row=0, column=0, pady=(10, 0))

        # Başlık yanındaki Logo Görseli
        icon_path = os.path.join(self.base_dir, "ikon.ico")
        if os.path.exists(icon_path):
            try:
                # İkonu arayüzde göstermek için yükle
                self.logo_img = tk.PhotoImage(file=icon_path)
                logo_label = tk.Label(header_frame, image=self.logo_img, bg=COLOR_BG)
                logo_label.pack(side="left", padx=(0, 10))
            except Exception:
                pass

        title = tk.Label(
            header_frame, text="SÖZBUL", font=("Helvetica", 24, "bold"),
            bg=COLOR_BG, fg=COLOR_TEXT
        )
        title.pack(side="left")

        self.message_var = tk.StringVar(value="5 harfli kelimeyi 6 denemede bulmaya çalış!")
        self.message_label = tk.Label(
            self, textvariable=self.message_var, font=("Helvetica", 11),
            bg=COLOR_BG, fg="#d7dadc"
        )
        self.message_label.grid(row=1, column=0, pady=(4, 8))

        grid_frame = tk.Frame(self, bg=COLOR_BG)
        grid_frame.grid(row=2, column=0, padx=20, pady=10)

        for r in range(MAX_GUESSES):
            row_tiles = []
            for c in range(WORD_LENGTH):
                lbl = tk.Label(
                    grid_frame, text="", width=3, height=1,
                    font=("Helvetica", 22, "bold"),
                    bg=COLOR_TILE_EMPTY, fg=COLOR_TEXT,
                    highlightthickness=2, highlightbackground=COLOR_TILE_BORDER,
                    relief="flat",
                )
                lbl.grid(row=r, column=c, padx=4, pady=4, ipadx=6, ipady=6)
                row_tiles.append(lbl)
            self.tiles.append(row_tiles)

        keyboard_frame = tk.Frame(self, bg=COLOR_BG)
        keyboard_frame.grid(row=3, column=0, pady=(10, 5))

        rows = [
            "ABCÇDEFGĞH",
            "IİJKLMNOÖP",
            "RSŞTUÜVYZ",
        ]
        for r, row_letters in enumerate(rows):
            row_frame = tk.Frame(keyboard_frame, bg=COLOR_BG)
            row_frame.pack(pady=3)
            for ch in row_letters:
                btn = tk.Button(
                    row_frame, text=ch, width=3, height=2,
                    font=("Helvetica", 10, "bold"),
                    bg=COLOR_KEY_DEFAULT, fg=COLOR_TEXT,
                    activebackground="#9a9a9c", relief="flat",
                    command=lambda c=ch: self._add_letter(c),
                )
                btn.pack(side="left", padx=2)
                self.key_buttons[ch] = btn

        control_frame = tk.Frame(self, bg=COLOR_BG)
        control_frame.grid(row=4, column=0, pady=(5, 10))

        enter_btn = tk.Button(
            control_frame, text="GİR", width=8, height=2,
            font=("Helvetica", 10, "bold"), bg=COLOR_KEY_DEFAULT, fg=COLOR_TEXT,
            activebackground="#9a9a9c", relief="flat", command=self._submit_guess,
        )
        enter_btn.pack(side="left", padx=4)

        back_btn = tk.Button(
            control_frame, text="⌫ SİL", width=8, height=2,
            font=("Helvetica", 10, "bold"), bg=COLOR_KEY_DEFAULT, fg=COLOR_TEXT,
            activebackground="#9a9a9c", relief="flat", command=self._remove_letter,
        )
        back_btn.pack(side="left", padx=4)

        new_game_btn = tk.Button(
            control_frame, text="YENİ OYUN", width=10, height=2,
            font=("Helvetica", 10, "bold"), bg="#538d4e", fg=COLOR_TEXT,
            activebackground="#67a562", relief="flat", command=self.new_game,
        )
        new_game_btn.pack(side="left", padx=4)

    def new_game(self):
        self.secret = random.choice(self.word_list)
        self.current_row = 0
        self.current_col = 0
        self.game_over = False
        self.message_var.set("5 harfli kelimeyi 6 denemede bulmaya çalış!")

        for row in self.tiles:
            for tile in row:
                tile.config(text="", bg=COLOR_TILE_EMPTY,
                            highlightbackground=COLOR_TILE_BORDER)

        for btn in self.key_buttons.values():
            btn.config(bg=COLOR_KEY_DEFAULT)

    def _current_guess(self):
        return "".join(
            self.tiles[self.current_row][c].cget("text")
            for c in range(self.current_col)
        )

    def _add_letter(self, letter):
        if self.game_over or self.current_col >= WORD_LENGTH:
            return
        tile = self.tiles[self.current_row][self.current_col]
        tile.config(text=letter, highlightbackground=COLOR_TILE_FILLED_BORDER)
        self.current_col += 1

    def _remove_letter(self):
        if self.game_over or self.current_col == 0:
            return
        self.current_col -= 1
        tile = self.tiles[self.current_row][self.current_col]
        tile.config(text="", highlightbackground=COLOR_TILE_BORDER)

    def _submit_guess(self):
        if self.game_over:
            return
        if self.current_col != WORD_LENGTH:
            self.message_var.set("Yetersiz harf!")
            return

        guess = self._current_guess()

        if guess not in self.valid_words:
            self.message_var.set(f"'{guess}' listede yok!")
            self._shake_row(self.current_row)
            return

        result = evaluate_guess(guess, self.secret)

        for c in range(WORD_LENGTH):
            tile = self.tiles[self.current_row][c]
            letter = guess[c]
            status = result[c]
            color = {
                "correct": COLOR_CORRECT,
                "present": COLOR_PRESENT,
                "absent": COLOR_ABSENT,
            }[status]
            tile.config(bg=color, highlightbackground=color)

            key_btn = self.key_buttons.get(letter)
            if key_btn is not None:
                current_color = key_btn.cget("bg")
                priority = {COLOR_CORRECT: 3, COLOR_PRESENT: 2,
                            COLOR_ABSENT: 1, COLOR_KEY_DEFAULT: 0}
                if priority.get(color, 0) >= priority.get(current_color, 0):
                    key_btn.config(bg=color)

        if guess == self.secret:
            self.message_var.set(f"Tebrikler! Kelime: {self.secret} 🎉")
            self.game_over = True
            return

        self.current_row += 1
        self.current_col = 0

        if self.current_row == MAX_GUESSES:
            self.message_var.set(f"Kaybettin! Kelime: {self.secret}")
            self.game_over = True

    def _shake_row(self, row_index):
        tiles = self.tiles[row_index]
        for tile in tiles:
            tile.config(highlightbackground="#ff5555")
        self.after(300, lambda: [
            t.config(highlightbackground=COLOR_TILE_FILLED_BORDER if t.cget("text") else COLOR_TILE_BORDER)
            for t in tiles
        ])

    def _on_physical_key(self, event):
        if self.game_over:
            return

        if event.keysym == "Return":
            self._submit_guess()
            return
        if event.keysym in ("BackSpace", "Delete"):
            self._remove_letter()
            return

        ch = event.char
        if not ch:
            return
        upper_ch = turkish_upper(ch)
        if upper_ch in TR_ALPHABET:
            self._add_letter(upper_ch)


def main():
    if hasattr(sys, '_MEIPASS'):
        base_dir = sys._MEIPASS
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))

    word_list_path = os.path.join(base_dir, "kelimeler.txt")
    word_list = load_word_list(word_list_path)

    if not word_list:
        raise SystemExit("kelimeler.txt bulunamadı ya da boş!")

    app = WordleApp(word_list)
    app.mainloop()


if __name__ == "__main__":
    main()