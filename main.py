"""Write the ENTRY text to /output/entry.txt as UTF-8."""

from pathlib import Path

ENTRY = (
    "Simmer 500ml water, 1 tbsp soy, 1 tsp white miso, 2 garlic cloves, 3 ginger slices 8 min; "
    "boil ramen 90 sec, add with sesame oil and a jammy egg; off heat swirl in 1 tsp butter for a silky broth."
)


def main():
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
