def read_book_text(file_path):
    return open(file_path, "r").read()

def count_words(text):
    words = text.split()
    return len(words)

def count_characters(input):
    text = input.lower()
    text = text.replace(" ", "")
    character_dict = {}

    for char in text:
        if char.isalpha():
            character_dict[char] = character_dict.get(char, 0) + 1

    return character_dict

def sort_on(items):
    return items[1]

def sorted_characters(character_dict):
    return sorted(character_dict.items(), key=sort_on, reverse=True)