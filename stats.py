import re 
def word_counts(text: str) -> dict : 
    counts = {}
    formatted_str = re.split(r'[ \n]+', text.strip())
    for word in formatted_str:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts

def character_counts(text:str) -> dict:
    counts = {}
    formatted_str = list(text.lower())
    for character in formatted_str:
        if character.isalpha():
            if character in counts:
                counts[character] += 1
            else:
                counts[character] = 1
    return counts

def sort_on(counts):
    return counts["num"]

def sorted_character_counts(counts: dict) -> list:
    sorted_counts = []
    for key,value in counts.items():
        sorted_counts.append(dict(char=key,num=value))
    sorted_counts.sort(reverse=True,key=sort_on)
    return sorted_counts

def count_words(text: str) -> int:
    formatted_str = re.split(r'[ \n]+', text.strip())
    # print(formatted_str[-100:])
    return len(formatted_str)