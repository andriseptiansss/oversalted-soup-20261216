# Save the Oversalted Soup — writes the entry text to /output.
import os

TEXT = """1. Ladle a third of the soup, about 1 litre, into a jug. Don't bin it. Fridge it, thin it 1:1 with water tomorrow.
2. Top the pot up with 1 litre hot water, stir, taste. Still harsh? Swap another mugful for water.
3. Stir in 120g rinsed red lentils and a chopped carrot. Simmer 12 minutes, lid half on, stir twice. Chuck in 150g frozen peas at minute 10.
4. Off the heat, stir in 1 tbsp lemon juice. Taste before anyone touches the salt.
Why it works: swapping salty liquid for water and unsalted bulk is the only fix that actually lowers the salt."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
