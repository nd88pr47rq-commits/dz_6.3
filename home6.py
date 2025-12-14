import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QLineEdit, QComboBox, QCheckBox, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView, QStatusBar, QAbstractItemView
)
from PyQt6.QtCore import Qt


class MovieCatalog(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Каталог фильмов")
        self.setFixedSize(800, 500)

        # Status bar
        self.status = QStatusBar()
        self.setStatusBar(self.status)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout()
        central.setLayout(main_layout)

        form_widget = QWidget()
        form_layout = QVBoxLayout()
        form_widget.setLayout(form_layout)

        form_layout.addWidget(QLabel("Название фильма:"))
        self.title_edit = QLineEdit()
        form_layout.addWidget(self.title_edit)

        form_layout.addWidget(QLabel("Режиссёр:"))
        self.director_edit = QLineEdit()
        form_layout.addWidget(self.director_edit)

        form_layout.addWidget(QLabel("Год выпуска:"))
        self.year_edit = QLineEdit()
        self.year_edit.setPlaceholderText("например, 2023")
        form_layout.addWidget(self.year_edit)

        form_layout.addWidget(QLabel("Жанр:"))
        self.genre_combo = QComboBox()
        genres = ["Боевик", "Комедия", "Драма", "Фантастика"]
        self.genre_combo.addItems(genres)
        form_layout.addWidget(self.genre_combo)

        self.watched_check = QCheckBox("Просмотрено")
        form_layout.addWidget(self.watched_check)

        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("Добавить")
        self.clear_btn = QPushButton("Очистить")
        self.exit_btn = QPushButton("Выход")
        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addWidget(self.exit_btn)
        form_layout.addLayout(btn_layout)


        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Название", "Режиссёр", "Год", "Жанр", "Просмотрено"])

        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
  
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        main_layout.addWidget(form_widget, 2)
        main_layout.addWidget(self.table, 5)

      
        self.add_btn.clicked.connect(self.add_movie)
        self.clear_btn.clicked.connect(self.clear_form)
        self.exit_btn.clicked.connect(self.close)

    def add_movie(self):
        title = self.title_edit.text().strip()
        director = self.director_edit.text().strip()
        year = self.year_edit.text().strip()
        genre = self.genre_combo.currentText()
        watched = "Да" if self.watched_check.isChecked() else "Нет"


        if not title:
            self.status.showMessage("Введите название фильма", 3000)
            return
        if not director:
            self.status.showMessage("Введите имя режиссёра", 3000)
            return
        if year and not year.isdigit():
            self.status.showMessage("Год должен быть числом или оставьте поле пустым", 3000)
            return

        row_pos = self.table.rowCount()
        self.table.insertRow(row_pos)
        self.table.setItem(row_pos, 0, QTableWidgetItem(title))
        self.table.setItem(row_pos, 1, QTableWidgetItem(director))
        self.table.setItem(row_pos, 2, QTableWidgetItem(year))
        self.table.setItem(row_pos, 3, QTableWidgetItem(genre))
        self.table.setItem(row_pos, 4, QTableWidgetItem(watched))

       
        self.status.showMessage("Фильм добавлен", 3000)

    def clear_form(self):
        self.title_edit.clear()
        self.director_edit.clear()
        self.year_edit.clear()
        self.genre_combo.setCurrentIndex(0)
        self.watched_check.setChecked(False)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MovieCatalog()
    win.show()
    sys.exit(app.exec())
