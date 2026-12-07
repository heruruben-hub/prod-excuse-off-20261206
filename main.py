import os

ENTRY = "I didn't break checkout; I just let the staging cron run its nightly cleanup on the payments database, and it deleted 40,000 orders right on schedule."

assert len(ENTRY) <= 180, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
