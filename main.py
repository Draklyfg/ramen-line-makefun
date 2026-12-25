"""ramen-line: writes the one-line ramen recipe entry."""

import os

# Draft ran 210 chars locally; final pass must land at 175-198 with
# broth, noodle timing, tare, toppings and one trick all named.
BOWL_LINE = (
    "Simmer chicken stock 15 min with ginger, garlic, shiitake; "
    "whisk in 2 tbsp miso, sesame oil as tare; cook fresh thin "
    "ramen 90 sec; top with 6-min egg, scallions, corn; drizzle "
    "black garlic oil last."
)


def serve() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(BOWL_LINE)


if __name__ == "__main__":
    serve()
