import os

ENTRY = (
    "In our defense, your coat pocket was warm, the front-door latch clicked "
    "at 7:42 a.m., and you taught us a shut door is a job well done."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
