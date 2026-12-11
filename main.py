import os

# Revised angle: a tortoise witness who will outlive everyone in the room.
entry = (
    "Sorry I'm late — I got stuck behind a man walking a tortoise, and "
    "overtaking felt rude; besides, that witness will outlive us all and testify."
)

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
