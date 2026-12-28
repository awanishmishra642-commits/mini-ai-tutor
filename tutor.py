"""Mini AI Tutor - a small command-line teaching agent.

Flow: pick a topic -> ELI5 explanation -> detailed explanation ->
3 quiz questions with instant feedback -> final score.

The explanations and questions come from topics.py (mock logic, as the
assignment allows). Keeping data separate from flow means a real LLM API
could later replace the data source without changing this file's flow.
"""

from topics import TOPICS


def pick_topic():
    """Ask the user for a topic and return its data, or None to quit."""
    print("\nAvailable topics:")
    for name in TOPICS:
        print(f"  - {TOPICS[name]['title']}")
    choice = input("\nType a topic name (or 'quit'): ").strip().lower()
    if choice == "quit":
        return None
    if not choice:
        print("Please type a topic name from the list.")
        return pick_topic()
    # Accept partial names too, e.g. "photo" for photosynthesis.
    for name, data in TOPICS.items():
        if choice in name or name in choice:
            return data
    print("Sorry, I don't know that topic yet. Try one from the list.")
    return pick_topic()


def explain(topic):
    """Show the simple explanation first, then the detailed one."""
    print(f"\n=== {topic['title']} ===")
    print("\nSimple version (ELI5):")
    print(topic["eli5"])
    input("\nPress Enter for the detailed explanation...")
    print("\nDetailed explanation:")
    for point in topic["detail"]:
        print(f"  * {point}")


def run_quiz(topic):
    """Ask 3 questions one by one, give feedback, return the score."""
    print("\n--- Quiz time (3 questions) ---")
    score = 0
    for i, q in enumerate(topic["quiz"], start=1):
        print(f"\nQ{i}. {q['question']}")
        for j, option in enumerate(q["options"], start=1):
            print(f"  {j}. {option}")
        answer = input("Your answer (1-3): ").strip()
        # Compare by option number; anything else counts as wrong.
        picked = q["options"][int(answer) - 1] if answer in ("1", "2", "3") else None
        if picked == q["answer"]:
            score += 1
            print(f"Correct! {q['why']}")
        else:
            print(f"Not quite. Correct answer: {q['answer']}. {q['why']}")
    return score


def main():
    print("Welcome to Mini AI Tutor!")
    while True:
        topic = pick_topic()
        if topic is None:
            print("Bye! Keep learning.")
            break
        explain(topic)
        score = run_quiz(topic)
        print(f"\nFinal score: {score}/3")
        if score == 3:
            print("Perfect score - you have got this topic down.")
        elif score >= 1:
            print("Good start - one more read of the detail points and you will nail it.")
        else:
            print("No worries - learning starts with trying. Read the ELI5 once more.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        # Ctrl+D / Ctrl+C should exit cleanly, not crash with a traceback.
        print("\nBye! Keep learning.")
