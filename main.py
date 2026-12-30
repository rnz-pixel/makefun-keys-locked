# Keys-locked one-sentence excuse: the keys obeyed June's own log, so June knocks.
import os

SENTENCE = "June, your 7:02 text said \"never drunk, never Marco\"; at 7:04 you arrived as both, so I obeyed the log — guest rules."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
