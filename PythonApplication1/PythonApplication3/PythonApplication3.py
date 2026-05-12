import sys
import os

from datetime import datetime

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QListWidget,
    QFileDialog,
    QMessageBox,
    QAction
)


LOG_FILE = "script18.log"


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Поиск строк")
        self.resize(900, 500)

        self.list_widget = QListWidget()

        self.setCentralWidget(
            self.list_widget
        )

        self.create_menu()

        self.statusBar()

        if not os.path.exists(LOG_FILE):

            QMessageBox.information(
                self,
                "Информация",
                "Файл лога не найден.\n"
                "Файл будет создан автоматически"
            )

    def create_menu(self):

        menubar = self.menuBar()

        # меню Файл
        file_menu = menubar.addMenu("Файл")

        open_action = QAction(
            "Открыть...",
            self
        )

        open_action.triggered.connect(
            self.open_file
        )

        file_menu.addAction(open_action)

        # меню Лог
        log_menu = menubar.addMenu("Лог")

        export_action = QAction(
            "Экспорт...",
            self
        )

        export_action.triggered.connect(
            self.export_data
        )

        log_menu.addAction(export_action)

        add_log_action = QAction(
            "Добавить в лог",
            self
        )

        add_log_action.triggered.connect(
            self.add_to_log
        )

        log_menu.addAction(add_log_action)

        view_action = QAction(
            "Просмотр",
            self
        )

        view_action.triggered.connect(
            self.view_log
        )

        log_menu.addAction(view_action)

    def open_file(self):

        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть файл",
            "",
            "Text files (*.txt);;All files (*)"
        )

        if filename:
            self.search_lines(filename)

    def search_lines(self, filename):

        pattern = "Python"

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            lines = file.readlines()

        now = datetime.now().strftime(
            "%d.%m.%Y %H:%M:%S"
        )

        for index, line in enumerate(
            lines,
            start=1
        ):

            if pattern.lower() in line.lower():

                result = (
                    f"[{now}] "
                    f"Строка {index}: "
                    f"{line.strip()}"
                )

                self.list_widget.addItem(result)

        size = os.path.getsize(filename)

        size_str = (
            f"{size:,}"
            .replace(",", " ")
        )

        self.statusBar().showMessage(
            f"Обработан файл {filename} | "
            f"{size_str} байт"
        )

    def export_data(self):

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить файл",
            "",
            "Text files (*.txt)"
        )

        if filename:

            with open(
                filename,
                "w",
                encoding="utf-8"
            ) as file:

                for i in range(
                    self.list_widget.count()
                ):

                    text = (
                        self.list_widget
                        .item(i)
                        .text()
                    )

                    file.write(text + "\n")

    def add_to_log(self):

        with open(
            LOG_FILE,
            "a",
            encoding="utf-8"
        ) as file:

            for i in range(
                self.list_widget.count()
            ):

                text = (
                    self.list_widget
                    .item(i)
                    .text()
                )

                file.write(text + "\n")

    def view_log(self):

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы действительно хотите открыть лог?\n"
            "Данные последних поисков будут потеряны!",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:

            self.list_widget.clear()

            if os.path.exists(LOG_FILE):

                with open(
                    LOG_FILE,
                    "r",
                    encoding="utf-8"
                ) as file:

                    for line in file:
                        self.list_widget.addItem(
                            line.strip()
                        )

            self.statusBar().showMessage(
                "Открыт лог"
            )


app = QApplication(sys.argv)

window = MainWindow()

window.show()

sys.exit(app.exec_())
