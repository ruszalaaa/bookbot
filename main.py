from stats import count_words, split_chars

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def main():
    book_text = get_book_text("books/frankenstein.txt")
    words_count = count_words(book_text)
    char_count = split_chars(book_text)
    print(f"Found {words_count} total words")
    print(char_count)

main()
