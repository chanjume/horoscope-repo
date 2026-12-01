import os

LINE = "Leo: Mercury squares your deploy pipeline at 2:47am, so the intern who merged on Friday will page you, and you will answer, 'I told you so,' in your sleep."

assert 1 <= len(LINE) <= 159, f"entry length {len(LINE)} out of range"
assert "\n" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"wrote {len(LINE)} characters to /output/entry.txt")
print("entry is a single line, no trailing newline")
