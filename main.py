import os

ENTRY = """MIDNIGHT CHILLI-CRISP PEANUT NOODLES
For 1 tired cook | 10 min | creamy, spicy, tangy

INGREDIENTS
100g noodles (ramen/spaghetti/udon)
60g frozen peas; 1 egg (+1 tsp oil)
2 tbsp peanut butter; 1 tbsp soy sauce
2 tsp rice vinegar/lemon; 1 tsp honey/sugar
1 tsp sesame oil
1-2 tsp chilli crisp + extra; 1 garlic clove, grated
1 tbsp crushed peanuts/sesame seeds

METHOD
1. Whisk everything except noodles, peas, egg, peanuts in serving bowl.
2. Boil noodles 1 min shy of packet time, peas in last 60 sec. Reserve 80ml water; drain.
3. Meanwhile fry egg in hot oil: lacy crisp edges, runny yolk.
4. Whisk 3-4 tbsp hot noodle water into sauce spoon by spoon until glossy and pourable. Toss noodles and peas through 30 sec; adjust soy/vinegar.
5. Top with egg, peanuts, extra chilli crisp, herbs if lurking. Break yolk over it; eat now.

PRO TIP: Sauce tightens as it cools, so serve it looser than looks right; hot water revives it.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
