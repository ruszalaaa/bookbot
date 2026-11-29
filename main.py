import sys
from stats import count_words, split_chars, chars_dict_to_sorted_list

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def print_report(path, wc, sl):
    print(f"""
============ BOOKBOT ============
Analyzing book found at {path}...
----------- Word Count ----------
Found {wc} total words
--------- Character Count -------""")
    
    for char, count in sl:
        if char.isalpha():
            print(f"{char}: {count}")



def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")

        sys.exit(1)

    file_path = sys.argv[1]
    book_text = get_book_text(file_path)
    words_count = count_words(book_text)
    char_count = split_chars(book_text)
    sorted_list = chars_dict_to_sorted_list(char_count)
    print_report(file_path, words_count, sorted_list)


main()
