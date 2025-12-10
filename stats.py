def get_number_of_words(text):
    words = text.split()
    return len(words)

def get_number_of_characters(text) -> dict[str, int]:
    freq: dict[str, int] = {}
    for char in text:
        if not char.isalpha():
            continue
        char = char.lower()
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    return freq

def sort_character_count(char_dict: dict[str, int]) -> list[tuple[str, int]]:
    char_list = [{"char": ch, "num": count} for ch, count in char_dict.items()]

    def sort_on(item: dict) -> int:
        return item["num"]
    sorted(char_list, key=sort_on, reverse=True)
    formatted = [f"{entry['char']}: {entry['num']}" for entry in char_list]
    return formatted
    
    