import os

ENTRY = "★★★★☆ He bunny-hopped the whole way into my throne room, then expected my monologue to be scared of him. I rehearsed that speech in lava. Lava."

MAX_CHARS = 199
PRIMARY_TARGET = "/output/entry.txt"
FALLBACK_TARGET = os.path.join("output", "entry.txt")

assert 1 <= len(ENTRY) <= MAX_CHARS


def write_best_effort(target):
    try:
        parent = os.path.dirname(target)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except Exception:
        pass


def main():
    write_best_effort(PRIMARY_TARGET)
    write_best_effort(FALLBACK_TARGET)
    print(ENTRY)

if __name__ == "__main__":
    main()
