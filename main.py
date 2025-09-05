import sys
from stats import count_words, character_counts, sorted_character_counts

_TEST_BOOK_FILE_PATH = './books/frankenstein.txt'

def book_file_path() -> str:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        return sys.argv[1]

def get_book_text(path_to_file: str) -> str:
    try:
        with open(path_to_file) as f:
            file_text = f.read()
            return file_text
    except FileNotFoundError as e:
        print(e)


def print_word_count():
    book_text = get_book_text(book_file_path())
    print(f"{count_words(book_text)} words found in the document")

def print_character_counts():
    book_text = get_book_text(book_file_path())
    char_counts = character_counts(book_text)
    print(char_counts)

def print_report(book_text: str):
    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {book_file_path()}')
    print('----------- Word Count ----------')
    print(f'Found {count_words(book_text)} total words')
    print('--------- Character Count -------')
    char_counts = sorted_character_counts(character_counts(book_text))
    for item in char_counts:
        print(f'{item["char"]}: {item["num"]}')
    print('============= END ===============')


def main():
    the_stuff = get_book_text(book_file_path())
    # print_word_count()
    #print_character_counts()
    print_report(the_stuff)

main()