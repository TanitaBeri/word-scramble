#!/usr/bin/env python3
import random
import time

WORDS = [
    ("python", "a popular programming language"),
    ("scramble", "to mix things up chaotically"),
    ("keyboard", "what you type on"),
    ("penguin", "a flightless Antarctic bird"),
    ("volcano", "a mountain that erupts"),
    ("lantern", "a portable light source"),
    ("blanket", "keeps you warm at night"),
    ("compass", "helps you find north"),
    ("dolphin", "a clever ocean mammal"),
    ("captain", "leads a ship or team"),
    ("harvest", "gathering crops from fields"),
    ("journey", "a long trip or travel"),
    ("crystal", "a clear mineral structure"),
    ("thunder", "the sound lightning makes"),
    ("cabinet", "a storage furniture piece"),
    ("mystery", "something unexplained or secret"),
    ("lantern", "a portable light source"),
    ("freckle", "a small skin spot"),
    ("chimney", "smoke escapes through this"),
    ("satchel", "a bag worn over the shoulder"),
]

COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "cyan": "\033[96m",
    "dim": "\033[2m",
}

def c(color, text):
    return f"{COLORS[color]}{text}{COLORS['reset']}"

def scramble(word):
    letters = list(word)
    while True:
        random.shuffle(letters)
        scrambled = "".join(letters)
        if scrambled != word:
            return scrambled

def display_header(score, streak, round_num, total):
    print("\n" + "─" * 40)
    print(c("bold", f"  WORD SCRAMBLE") +
          c("dim", f"   Round {round_num}/{total}"))
    print(f"  Score: {c('yellow', str(score))}   "
          f"Streak: {c('cyan', '🔥 ' + str(streak) if streak >= 2 else str(streak))}")
    print("─" * 40)

def play_round(word, hint, round_num, total, score, streak):
    display_header(score, streak, round_num, total)

    jumbled = scramble(word)
    max_attempts = 3
    points = 3
    hint_used = False

    print(f"\n  Scrambled: {c('bold', c('blue', jumbled.upper()))}")
    print(c("dim", f"  ({len(word)} letters)\n"))

    for attempt in range(1, max_attempts + 1):
        remaining = max_attempts - attempt + 1
        prompt = f"  [{remaining} {'attempt' if remaining == 1 else 'attempts'} left] "
        if not hint_used:
            prompt += c("dim", "(type 'hint' for -1pt) ")
        prompt += "→ "

        try:
            guess = input(prompt).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n\n  Thanks for playing!")
            return score, streak, True  # quit flag

        if guess == "hint" and not hint_used:
            hint_used = True
            points = max(points - 1, 1)
            print(c("dim", f"  Hint: {hint}\n"))
            continue

        if guess == word:
            bonus = 1 if streak >= 2 else 0
            earned = points + bonus
            score += earned
            streak += 1
            msg = c("green", f"  ✓ Correct! +{earned} point{'s' if earned != 1 else ''}")
            if bonus:
                msg += c("cyan", "  (streak bonus!)")
            print(msg)
            time.sleep(0.8)
            return score, streak, False

        print(c("red", f"  ✗ Nope. Try again.\n"))

    print(c("yellow", f"  Out of attempts! The word was: {c('bold', word)}"))
    streak = 0
    time.sleep(1.0)
    return score, streak, False

def main():
    print(c("bold", "\n  🔀 WORD SCRAMBLE"))
    print(c("dim", "  Unscramble the word before you run out of attempts."))
    print(c("dim", "  Earn up to 3 pts per word. Streak of 2+ earns a bonus.\n"))

    rounds = 7
    pool = random.sample(WORDS, rounds)
    score = 0
    streak = 0
    quit_early = False

    for i, (word, hint) in enumerate(pool, 1):
        score, streak, quit_early = play_round(word, hint, i, rounds, score, streak)
        if quit_early:
            break

    if not quit_early:
        print("\n" + "═" * 40)
        print(c("bold", "  GAME OVER"))
        max_score = rounds * 3 + (rounds - 1)  # approx max with all bonuses
        pct = score / (rounds * 3) * 100
        rank = "🏆 Word Wizard" if pct >= 80 else "⭐ Sharp" if pct >= 50 else "📚 Keep practicing"
        print(f"  Final score: {c('yellow', str(score))} / {rounds * 3}")
        print(f"  Rank: {c('cyan', rank)}")
        print("═" * 40 + "\n")

        try:
            again = input("  Play again? (y/n) → ").strip().lower()
            if again == "y":
                main()
        except (EOFError, KeyboardInterrupt):
            pass

if __name__ == "__main__":
    main()
