import re
from collections import Counter

word_re = re.compile(r"[^\W_]+(?:[-'’][^\W_]+)*")

STOP_WORDS = {"и", "в", "на", "с", "по", "к", "у", "о", "от", "до", "за", "это", "не",
              "the", "a", "an", "in", "on", "at", "to", "of", "for", "and", "is"}

def read_file(path):
    try:
        with open(path, "r", encoding="UTF-8-sig") as file:
            content = file.read()
            if not content.strip():
                raise ValueError("Файл пуст")
            return content
    except FileNotFoundError:
        raise ValueError("Файл не найден") from None
    except IsADirectoryError:
        raise ValueError("Указан путь к папке, а не к файлу") from None
    except PermissionError:
        raise ValueError("Нет прав на чтение файла") from None
    except UnicodeDecodeError:
        raise ValueError("Файл не в кодировке UTF-8") from None

def analyze_text(text):
    words = Counter()
    for w in word_re.findall(text):
        word = w.casefold()
        if word not in STOP_WORDS:
            words[word] += 1
    return words

def top_words(words, n=10):
    return words.most_common(n)

def letter_counter(words):
    return sum(
        sum(c.isalpha() for c in word) * count
        for word, count in words.items()
    )

if __name__ == "__main__":
    text = read_file("C:/Users/Xa7ax/Desktop/more.txt")
    words = analyze_text(text)
    print(top_words(words))
    print("Значимых слов:", sum(words.values()))
    print("Уникальных:", len(words))
    print("Букв:", letter_counter(words))