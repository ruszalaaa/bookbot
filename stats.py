def count_words(text):
    return len(text.split())

def split_chars(text):
    chars = {}
    for char in text:
        lowered = char.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1 
    
    return chars

def sort_on(val):
    return val[1]

def chars_dict_to_sorted_list(chars):
    chars_list = []
    for char in chars:
        chars_list.append((char, chars[char]))

    return sorted(chars_list, reverse=True, key=sort_on)
