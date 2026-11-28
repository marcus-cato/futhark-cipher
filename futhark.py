FUTHARK_MAP = {
    'f': 'ᚠ', 'u': 'ᚢ', 'th': 'ᚦ', 'a': 'ᚨ', 'r': 'ᚱ', 'k': 'ᚲ',
    'g': 'ᚷ', 'w': 'ᚹ', 'h': 'ᚺ', 'n': 'ᚾ', 'i': 'ᛁ', 'j': 'ᛃ',
    'ei': 'ᛇ', 'p': 'ᛈ', 'z': 'ᛉ', 's': 'ᛋ', 't': 'ᛏ', 'b': 'ᛒ',
    'e': 'ᛖ', 'm': 'ᛗ', 'l': 'ᛚ', 'ng': 'ᛜ', 'd': 'ᛞ', 'o': 'ᛟ'
}

def to_futhark(text):
    text = text.lower()
    result = ""
    i = 0
    while i < len(text):
        if i + 1 < len(text) and text[i:i+2] in FUTHARK_MAP:
            result += FUTHARK_MAP[text[i:i+2]]
            i += 2
        else:
            result += FUTHARK_MAP.get(text[i], text[i])
            i += 1
    return result

if __name__ == "__main__":
    sample = input("Enter text: ")
    print("Elder Futhark: ", to_futhark(sample))
