FUTHARK_MAP = {
    'f': 'ᚠ', 'u': 'ᚢ', 'th': 'ᚦ', 'a': 'ᚨ', 'r': 'ᚱ', 'k': 'ᚲ',
    'g': 'ᚷ', 'w': 'ᚹ', 'h': 'ᚺ', 'n': 'ᚾ', 'i': 'ᛁ', 'j': 'ᛃ',
    'ei': 'ᛇ', 'p': 'ᛈ', 'z': 'ᛉ', 's': 'ᛋ', 't': 'ᛏ', 'b': 'ᛒ',
    'e': 'ᛖ', 'm': 'ᛗ', 'l': 'ᛚ', 'ng': 'ᛜ', 'd': 'ᛞ', 'o': 'ᛟ'
}

HISTORICAL_WORDS = {
    "i": "ᛖᚲ",          # ek (Proto-Germanic 'I')
    "am": "ᛖᛗ",         # em
    "god": "ᚨᚾᛋᚢᛉ",     # ansuz
    "gods": "ᚨᚾᛋᛁᛉ",    # ansiz
    "man": "ᛗᚨᚾᚨᛉ",     # mannaz
    "water": "ᛚᚨᚷᚢᛉ",   # laguz
    "fire": "ᚠᛖᚺᚢ",     # fehu / eldaz
    "sun": "ᛋᛟᚹᛁᛚᛟ",    # sowilo
    "oak": "ᚨᛁᚲᛋ",      # aiks
    "magic": "ᚨᛚᚢ",     # alu (classic runic charm word)
    "protection": "ᚨᛚᚢ",
    "master": "ᛖᚱᛁᛚᚨᛉ", # erilaz (rune master)
    "rune": "ᚱᚢᚾᛟ",     # runo
    "runes": "ᚱᚢᚾᛟᛉ",   # runoz
    "wolf": "ᚹᚢᛚᚠᚨᛉ",   # wulfaz
    "stone": "ᛋᛏᚨᛁᚾᚨᛉ" # stainaz
}

def normalize_phonetics(word):
    # Historical runic orthography rules
    word = word.lower()
    word = word.replace("qu", "kw").replace("c", "k").replace("x", "ks")
    word = word.replace("v", "w").replace("y", "j")
    
    # Remove double consonants (runes rarely repeat identical adjacent letters)
    cleaned = ""
    for char in word:
        if not cleaned or char != cleaned[-1]:
            cleaned += char
    return cleaned

def word_to_futhark(word):
    clean_key = "".join(ch for ch in word.lower() if ch.isalpha())
    if clean_key in HISTORICAL_WORDS:
        return HISTORICAL_WORDS[clean_key]
    
    phonetic = normalize_phonetics(word)
    result = ""
    i = 0
    while i < len(phonetic):
        if i + 1 < len(phonetic) and phonetic[i:i+2] in FUTHARK_MAP:
            result += FUTHARK_MAP[phonetic[i:i+2]]
            i += 2
        else:
            result += FUTHARK_MAP.get(phonetic[i], phonetic[i])
            i += 1
    return result

def translate_text(text):
    words = text.split(" ")
    return " ".join(word_to_futhark(w) for w in words)

if __name__ == "__main__":
    sample = input("Enter text: ")
    print("Elder Futhark:", translate_text(sample))
