# The Midnight Toast Recipe Contest — entry
# One slice, four pantry ingredients, five minutes, no special equipment.
# The text stays under the 600-character gate: one slice of bread, butter,
# banana, honey and cinnamon, with brown butter as the twist.
import os

TEXT = """MIDNIGHT BROWN-BUTTER BANANA TOAST

1 thick slice of bread, 1 tbsp butter, 1 small ripe banana, 1 tsp honey, a pinch of cinnamon.

Toast the bread dark. Melt the butter in a pan until it foams, turns amber and smells like toffee. Slice in the banana and fry 1 minute a side until the edges caramelise. Pile it on the toast, drizzle with honey, dust with cinnamon.

The twist: brown butter tastes like toffee with no sugar added, and the hot banana melts into the toast like custard — salty, nutty, warm, gone in four bites, standing up at midnight."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT, end="")
