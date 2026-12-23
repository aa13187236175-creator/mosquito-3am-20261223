import os

# The mosquito signs its work: time, room detail, bite spot.
CONFESSION = "3:07 a.m., behind your left ear by the cracked window: I booked the tasting menu."
MAX_CHARS = 100


def deliver() -> None:
    assert 1 <= len(CONFESSION) <= MAX_CHARS
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    deliver()
