import sys
from stats import count_words, count_characters, sort_letter_count

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    num_words = count_words(sys.argv[1])

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    letter_count = count_characters(sys.argv[1])
    letter_count = sort_letter_count(letter_count)

    for letter, count in letter_count.items():
        print(f"{letter}: {count}")

    print("============= END ===============")

main()