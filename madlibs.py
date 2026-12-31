"""
Mad Libs: a small interactive word game.

The player supplies words without seeing the story first. The program
inserts those words into a template and prints the finished story.
"""

from __future__ import annotations


STORIES = {
    "1": {
        "title": "A Day in the Cloud",
        "prompts": [
            ("adjective", "Describe the weather"),
            ("place", "Name a place"),
            ("noun", "Name an object"),
            ("verb", "An action ending in -ing"),
            ("technology", "Name a technology"),
            ("emotion", "Name an emotion"),
        ],
        "template": (
            "Today was a {adjective} day at {place}. I carried my {noun} "
            "while {verb} through the office. Suddenly, {technology} "
            "started behaving strangely. Everyone felt {emotion}, but "
            "we worked together and fixed the problem!"
        ),
    },
    "2": {
        "title": "The Unexpected Adventure",
        "prompts": [
            ("name", "Enter a person's name"),
            ("animal", "Name an animal"),
            ("adjective", "Give an adjective"),
            ("food", "Name a food"),
            ("verb", "Give a verb"),
            ("number", "Enter a number"),
        ],
        "template": (
            "{name} found a {adjective} {animal} outside the house. "
            "It was carrying {food} and asked me to {verb} for "
            "{number} minutes. It was the strangest adventure ever!"
        ),
    },
}


def get_word(label: str, hint: str) -> str:
    """Ask until the player enters a non-empty word or phrase."""
    while True:
        answer = input(f"{hint} ({label}): ").strip()
        if answer:
            return answer
        print("Please enter a word or phrase; it cannot be empty.")


def create_story(story: dict) -> str:
    """Collect the required words and fill the selected story template."""
    print(f"\nStory: {story['title']}")
    print("Fill in the blanks without looking at the final story.\n")

    answers = {}
    for label, hint in story["prompts"]:
        answers[label] = get_word(label, hint)

    return story["template"].format(**answers)


def choose_story() -> dict | None:
    """Display available stories and return the player's selection."""
    print("\nChoose your Mad Libs story:")
    for key, story in STORIES.items():
        print(f"  {key}. {story['title']}")
    print("  Q. Quit")

    while True:
        choice = input("Your choice: ").strip().lower()
        if choice == "q":
            return None
        if choice in STORIES:
            return STORIES[choice]
        print("Invalid choice. Select a listed number or Q.")


def main() -> None:
    """Run the game until the player chooses to quit."""
    print("=" * 42)
    print("          PYTHON MAD LIBS")
    print("=" * 42)
    print("Create a funny story by supplying random words!")

    while True:
        story = choose_story()
        if story is None:
            print("Thanks for playing Mad Libs. Goodbye!")
            break

        print("\n" + "-" * 42)
        print(create_story(story))
        print("-" * 42)

        again = input("\nWould you like to play another story? (y/n): ")
        if again.strip().lower() not in {"y", "yes"}:
            print("Thanks for playing Mad Libs. Goodbye!")
            break


if __name__ == "__main__":
    main()
