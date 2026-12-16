import os

ENTRY = "My calendar and I broke up — it kept telling me my days were numbered."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200  # the gate's character cap
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
