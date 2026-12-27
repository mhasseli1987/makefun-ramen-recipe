"""Write the ramen recipe entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "Simmer 500ml water, 1 tbsp soy, 1 tsp white miso, 2 garlic cloves, 3 ginger slices 8 min; boil ramen 90 sec, add with sesame oil and a jammy egg; off heat swirl in 1 tsp butter for a silky broth."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    print(f"Writing to {OUTPUT_PATH}")
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
