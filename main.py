# The bus's own one-sentence excuse for sailing past your stop.
# Writes the single sentence to /output/entry.txt (MAKEFUN_OUTPUT_DIR
# overrides the directory for local testing).
import os

LINE = (
    "Sorry — I saw you waving, but the lady in seat three had already "
    "pulled the cord for the next stop, I was four minutes behind my "
    "timetable, and after that speed bump by the bakery I needed one "
    "stop where nobody asked me for anything."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
