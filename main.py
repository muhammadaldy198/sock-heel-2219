import os

LINE = "3:21, I waited in the sock on your bedroom floor and bit the heel that found me first."


def main():
    assert 1 <= len(LINE) <= 100
    assert "\n" not in LINE
    assert "3:21" in LINE and "heel" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
