from stats import get_number_of_words, get_number_of_characters
from stats import sort_character_count
import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    path = sys.argv[1]

def get_book_text(path_to_file):

    with open(path_to_file) as file:
        text = file.read()
    return text

def main():
    #path = "books/frankenstein.txt"
    book_text = get_book_text(path)
    num_words = get_number_of_words(book_text)
    print(f"Analyzing book at: {path}")
    print("-----Word Count-----")
    print(f"Found {num_words} total words.")
    print("-----Character Count-----")
    char_freq = get_number_of_characters(book_text)
    sorted_char_freq = sort_character_count(char_freq)
    print(f"{sorted_char_freq}")
main()