import time
import sys

lyrics = [
    "Veeshunna Kovai Kaatil Aadum Nin Koonthal",
    "En Melaage Moodaamo Ni Pennaale Pennaale",
    "Aaro Nee Oorum Perum Illennaayaalum",
    "Njaan Vallaathe Pollum Karyam ",
    "Neraane Neraanee.."
]

# 🕐 delay after each line
line_delays = [1.0, 1.0, 1.0, 1.0 , 1.0]

# ⌛ typing speeds for each line (in seconds per character)
char_delays = [0.1, 0.1, 0.1, 0.1, 0.1]  # Fixed: 2nd line now faster

try:
    for i, line in enumerate(lyrics):
        char_delay = char_delays[i] if i < len(char_delays) else 0.1
        for ch in line:
            sys.stdout.write(ch)
            sys.stdout.flush()
            time.sleep(char_delay)
        print()  # move to next line
        time.sleep(line_delays[i] if i < len(line_delays) else 1.0)
except KeyboardInterrupt:
    print("\nStopped by user.")