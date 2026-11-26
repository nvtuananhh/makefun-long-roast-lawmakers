import os

# The roast: a congressman who drafted the law governing every algorithm
# in America still has to ask his staff to turn a Word file into a PDF.
# Setup = the lawmaker's authority; turn = the filename FINAL_final_v7
# and the ask; punch lands on the last few words: "make it a PDF".
ENTRY = "The congressman who drafted the law governing every algorithm in America still emails his staff a Word document titled FINAL_final_v7 and asks them to make it a PDF."

assert 1 <= len(ENTRY) <= 320, "entry must be 1-320 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
