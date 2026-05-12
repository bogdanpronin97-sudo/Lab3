import sys

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QTextEdit,
    QPushButton,
    QCheckBox,
    QLabel
)


class StringFormatter:

    def remove_short_words(
        self,
        text,
        n=3
    ):

        words = text.split()

        result = [
            word
            for word in words
            if len(word) >= n
        ]

        return " ".join(result)

    def replace_digits(self, text):

        result = ""

        for ch in text:

            if ch.isdigit():
                result += "*"
            else:
                result += ch

        return result

    def add_spaces(self, text):

        return " ".join(text)

    def sort_by_length(self, text):

        words = text.split()

        words.sort(key=len)

        return " ".join(words)

    def sort_lexicographically(
        self,
        text
    ):

        words = text.split()

        words.sort()

        return " ".join(words)


class Window(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "StringFormatter"
        )

        self.resize(700, 500)

        self.formatter = StringFormatter()

        layout = QVBoxLayout()

        # исходный текст
        layout.addWidget(
            QLabel("Исходная строка")
        )

        self.input_text = QTextEdit()

        layout.addWidget(
            self.input_text
        )

        # чекбоксы
        self.cb_remove = QCheckBox(
            "Удалить короткие слова"
        )

        self.cb_digits = QCheckBox(
            "Заменить цифры"
        )

        self.cb_spaces = QCheckBox(
            "Пробелы между символами"
        )

        self.cb_length = QCheckBox(
            "Сортировка по длине"
        )

        self.cb_lex = QCheckBox(
            "Лексикографическая сортировка"
        )

        layout.addWidget(self.cb_remove)
        layout.addWidget(self.cb_digits)
        layout.addWidget(self.cb_spaces)
        layout.addWidget(self.cb_length)
        layout.addWidget(self.cb_lex)

        # кнопка
        self.button = QPushButton(
            "Форматировать"
        )

        self.button.clicked.connect(
            self.process_text
        )

        layout.addWidget(self.button)

        # результат
        layout.addWidget(
            QLabel("Результат")
        )

        self.output_text = QTextEdit()

        layout.addWidget(
            self.output_text
        )

        self.setLayout(layout)

    def process_text(self):

        text = (
            self.input_text
            .toPlainText()
        )

        if self.cb_remove.isChecked():

            text = (
                self.formatter
                .remove_short_words(
                    text,
                    3
                )
            )

        if self.cb_digits.isChecked():

            text = (
                self.formatter
                .replace_digits(text)
            )

        if self.cb_spaces.isChecked():

            text = (
                self.formatter
                .add_spaces(text)
            )

        if self.cb_length.isChecked():

            text = (
                self.formatter
                .sort_by_length(text)
            )

        if self.cb_lex.isChecked():

            text = (
                self.formatter
                .sort_lexicographically(
                    text
                )
            )

        self.output_text.setPlainText(
            text
        )


app = QApplication(sys.argv)

window = Window()

window.show()

sys.exit(app.exec_())
