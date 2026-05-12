class StringFormatter:

    def __init__(self, separators=" "):
        self.separators = separators

    def split_words(self, text):

        words = [text]

        for sep in self.separators:

            temp = []

            for word in words:
                temp.extend(
                    word.split(sep)
                )

            words = temp

        return [
            word
            for word in words
            if word
        ]

    # удаление коротких слов
    def remove_short_words(
        self,
        text,
        n
    ):

        words = self.split_words(text)

        result = [
            word
            for word in words
            if len(word) >= n
        ]

        return " ".join(result)

    # замена цифр
    def replace_digits(self, text):

        result = ""

        for ch in text:

            if ch.isdigit():
                result += "*"
            else:
                result += ch

        return result

    # пробелы между символами
    def add_spaces(self, text):

        return " ".join(text)

    # сортировка по длине
    def sort_by_length(self, text):

        words = self.split_words(text)

        words.sort(key=len)

        return " ".join(words)

    # лексикографическая сортировка
    def sort_lexicographically(
        self,
        text
    ):

        words = self.split_words(text)

        words.sort()

        return " ".join(words)


sf = StringFormatter()

text = "Python 123 is very great"

print(
    sf.remove_short_words(
        text,
        3
    )
)

print(
    sf.replace_digits(text)
)

print(
    sf.add_spaces(text)
)

print(
    sf.sort_by_length(text)
)

print(
    sf.sort_lexicographically(text)
)
