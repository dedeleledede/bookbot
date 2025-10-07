from stats import count_words, read_book_text, count_characters, sorted_characters, sort_on
import sys

def main():

    if (len(sys.argv) < 2) or not sys.argv:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = sys.argv[1]
    text = read_book_text(file_path)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}")
    print("----------- Word Count ----------")
    print(f"Found {count_words(text)} total words")
    print("--------- Character Count -------")
    
    dict = count_characters(text)
    dict = sorted_characters(dict)

    for char, count in dict:
        print(f"{char}: {count}")

    print("============= END ===============")

main()