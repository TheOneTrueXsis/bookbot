def get_book_text(file):
    with open(file) as f:
        return f.read()

def count_words(file):
    words = get_book_text(file).split()
    return len(words)

def count_characters(file):
    letter_count = {}
    text = get_book_text(file).lower()
    for letter in text:
        if letter.isalpha():
            if letter in letter_count:
                letter_count[letter] += 1
            else:
                letter_count[letter] = 1
    return letter_count

def sort_letter_count(letter_dict):
    return dict(sorted(letter_dict.items()))