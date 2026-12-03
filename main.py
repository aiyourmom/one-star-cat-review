import os

# One-star review, written by the cat. Gate: 1-130 chars, ~20 words.
# Criteria (competition.yaml, in order): K1 one-star cat verdict on the WFH
# setup ("One star." + grievance), K2 real comic idea (standing desk steals
# the cat's sunbeam/chair/dignity, revenge punch on the keyboard), K3 feline
# voice (sunbeam, chair, dignity), K4 concrete detail (standing desk,
# keyboard, chair), K5 every word earns its place, closing line lands.
TEXT = "One star. He bought a standing desk, then stood on my sunbeam, my chair, and my dignity. The keyboard is mine now."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
