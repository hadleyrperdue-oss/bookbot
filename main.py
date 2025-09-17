import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

from stats import word_count, char_count, sorted_char_dict, lowercase_text

def get_book_text(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def main():
    path = sys.argv[1]  # use the command line argument

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")

    text = get_book_text(path)
    text = lowercase_text(text)

    print("----------- Word Count ----------")
    print(f"Found {word_count(text)} total words")

    print("--------- Character Count -------")
    char_counts = char_count(text)
    sorted_chars = sorted_char_dict(char_counts)

    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

if __name__ == "__main__":
    main()