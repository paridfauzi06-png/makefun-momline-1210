import os

TEXT = "Udah makan belum — kalau belum, cerita apa pun ditunda sampai piringmu kosong."

MAX_CHARS = 200  # gate: UTF-8 text of 1 to 200 characters, single line
assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
assert TEXT.strip() and "\n" not in TEXT

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
