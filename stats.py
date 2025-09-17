def word_count(text):
    words = text.split()
    num_words = len(words)
    print(f"{num_words} words found in the document")
    return num_words

def lowercase_text(text):
    text = text.lower()
    return text

def char_count(text):
    text = text.lower()
    char_counts = {}
    for char in text:
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts

def sort_on(dict_item):
    return dict_item["num"]

def sorted_char_dict(char_counts):
    sorted_list = []
    for char, count in char_counts.items():
        if char.isalpha():
            sorted_list.append({"char": char, "num": count})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

