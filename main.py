import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

ENTRY = (
    "Forget dough. Press 400 g chicken mince, 2 eggs and 120 g cottage cheese "
    "into a tray, bake 12 minutes at 220\u00b0C until the edges crisp and the "
    "middle turns golden and firm. That's your base \u2014 no flour, no rise, no waiting. "
    "Ladle on tomato sauce, scatter 150 g mozzarella, mushrooms and "
    "peppers, bake 8 more minutes until the cheese bubbles and browns. A whole "
    "kilo of it packs over 120 g of protein, because the crust itself is the "
    "protein. It eats like chicken parmigiana wearing a pizza's clothes "
    "\u2014 crisp, cheesy, saucy, and gone in one sitting."
)

assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} out of range"
assert ENTRY.strip(), "entry must not be blank"

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
