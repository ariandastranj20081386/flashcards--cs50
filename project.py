import json
from pathlib import Path

def load_cards(path):
    p = Path(path)
    if not p.exists():
        return []
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)
def save_cards(path, cards):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cards, f, ensure_ascii=False, indent=2)
def add_card_interactive(path):
    cards = load_cards(path)
    print("Add a new flashcard (leave question empty to cancel).")
    q = input("Question: ").strip()
    if not q:
        print("Cancelled.")
        return
    a = input("Answer: ").strip()
    cards.append({"question": q, "answer": a})
    save_cards(path, cards)
    print("Saved.")
import random

def run_quiz(path, num=0, randomize=False):
    cards = load_cards(path)
    if not cards:
        print("No cards found. Use --add to create cards first.")
        return

    pool = cards.copy()
    if randomize:
        random.shuffle(pool)

    if num > 0:
        pool = pool[:num]
    score = 0
    for item in pool:
        q = item["question"]
        a = item["answer"]
        print("Question:", q)
        user = input("Your answer: ").strip()
        if user.lower() == 'q':
            break
        if user.lower() == a.lower():
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong. The right answer is: {a}\n")

    print(f"Final score: {score}/{len(pool)}")
import argparse

def main():
    parser = argparse.ArgumentParser(description="Simple Flashcards App")
    parser.add_argument("--file", "-f", default="cards.json", help="cards JSON file")
    parser.add_argument("--add", action="store_true", help="Add a new card")
    parser.add_argument("--random", action="store_true", help="Shuffle cards")
    parser.add_argument("--num", type=int, default=0, help="Number of questions (0 = all)")
    args = parser.parse_args()

    if args.add:
        add_card_interactive(args.file)
    else:
        run_quiz(args.file, num=args.num, randomize=args.random)

if __name__ == "__main__":
    main()