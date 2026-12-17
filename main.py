import os

RECIPE = """Iced Matcha Latte
Sift 4g ceremonial matcha into a bowl. Add 60g water at 75°C and whisk fast in a W motion for 20 seconds until glossy and foamy, with no clumps.
Fill a glass with 120g ice, add 170g cold whole milk and 12g honey syrup, and stir once. Pour the matcha slowly over a spoon's back so it layers green over white.
Tip: 75°C keeps umami sweet, not bitter; the 4g:170g ratio stays vivid after ice melts. Stir just before drinking."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
