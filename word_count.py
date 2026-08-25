"""Simple word counting CLI tool."""
import sys


def count_words(text):
    if not text.strip():
        return 0
    return len(text.split())


def main():
    if len(sys.argv) < 2:
        print("Usage: python word_count.py <file>")
        sys.exit(1)
    with open(sys.argv[1], "r") as f:
        text = f.read()
    print(count_words(text))


if __name__ == "__main__":
    main()
