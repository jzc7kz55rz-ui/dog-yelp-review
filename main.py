import os

ENTRY = 'Five stars. The vet smelled like fear and biscuits, poked my butt, then gave me a treat for not biting him. Would let him poke me again — for biscuits.'
MAX_CHARS = 200  # the gate accepts 1..200 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
