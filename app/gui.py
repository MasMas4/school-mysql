import sys
import mysql.connector

from datetime import datetime

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QMainWindow,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QLineEdit,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
    QListWidget,
    QListWidgetItem,
    QStackedWidget,
    QFrame,
    QTextEdit,
    QScrollArea,
    QSizePolicy
)

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


DARK_THEME = {
    "name":            "dark",
    "bg_main":         "#1b1f27",
    "bg_side":         "#14171d",
    "bg_input":        "#252932",
    "bg_header":       "#303543",
    "bg_filter":       "#1e2330",
    "border":          "#404552",
    "text":            "#ffffff",
    "text_dim":        "#aaaaaa",
    "accent":          "#4e7cff",
    "accent_hover":    "#6790ff",
    "btn_inactive_bg": "#252932",
    "btn_inactive_fg": "#aaaaaa",
    "mpl_bg":          "#1b1f27",
    "mpl_fg":          "#ffffff",
    "mpl_grid":        "#404552",
}

LIGHT_THEME = {
    "name":            "light",
    "bg_main":         "#f0f2f7",
    "bg_side":         "#e2e6ef",
    "bg_input":        "#ffffff",
    "bg_header":       "#d0d5e3",
    "bg_filter":       "#e8ebf5",
    "border":          "#c0c7d8",
    "text":            "#1a1d27",
    "text_dim":        "#666c80",
    "accent":          "#4e7cff",
    "accent_hover":    "#3a6aee",
    "btn_inactive_bg": "#ffffff",
    "btn_inactive_fg": "#555b70",
    "mpl_bg":          "#f0f2f7",
    "mpl_fg":          "#1a1d27",
    "mpl_grid":        "#c0c7d8",
}


ROLE_MAP = {
    "administrator": "administrator",
    "director":      "director",
    "zavuch":        "zavuch",
    "economist":     "economist",
}


ROLE_MENU = {
    "administrator": ["Таблицы", "Процедуры", "Графики"],
    "director":      ["Таблицы", "Графики"],
    "zavuch":        ["Таблицы", "Процедуры"],
    "economist":     ["Таблицы"],
}


ROLE_TABLES = {
    "administrator": None,        
    "director":      None,        
    "zavuch":        ["teacher"],
    "economist":     ["teaching_load", "class", "subject", "teacher"],
}


ROLE_EDITABLE_TABLES = {
    "administrator": None,
    "director": [],
    "zavuch": ["teacher", "teacher_subject", "class", "journal"],
    "economist": ["teaching_load"],
}

ROLE_PROCEDURES = {
    "administrator": None, 
    "zavuch": [
        "GetYoungestTeacherSubjects",
        "GetClassTeacher",
        "GetTeacherJournalStats",
    ],
}


def get_greeting():
    hour = datetime.now().hour
    if 5 <= hour < 12:
        return "Доброе утро!"
    elif 12 <= hour < 17:
        return "Добрый день!"
    elif 17 <= hour < 22:
        return "Добрый вечер!"
    else:
        return "Доброй ночи!"


def get_role_label(role: str) -> str:
    labels = {
        "administrator": "Администратор",
        "director":      "Директор",
        "zavuch":        "Завуч",
        "economist":     "Экономист",
    }
    return labels.get(role, role)

class ToggleButton(QPushButton):

    def __init__(self, text, theme=None, parent=None):
        super().__init__(text, parent)
        self._active = False
        self._theme = theme or DARK_THEME
        self.setCheckable(True)
        self._apply_style()
        self.toggled.connect(self._on_toggle)

    def set_theme(self, theme):
        self._theme = theme
        self._apply_style()

    def _apply_style(self):
        t = self._theme
        if self._active:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {t['accent']};
                    border: 2px solid {t['accent']};
                    border-radius: 8px;
                    padding: 6px 14px;
                    color: #ffffff;
                    font-weight: bold;
                    font-size: 13px;
                }}
            """)
        else:
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {t['btn_inactive_bg']};
                    border: 2px solid {t['border']};
                    border-radius: 8px;
                    padding: 6px 14px;
                    color: {t['btn_inactive_fg']};
                    font-size: 13px;
                }}
                QPushButton:hover {{
                    border-color: {t['accent']};
                    color: {t['text']};
                }}
            """)

    def _on_toggle(self, checked):
        self._active = checked
        self._apply_style()

    def is_active(self):
        return self._active

class LoginPage(QWidget):

    def __init__(self):
        super().__init__()
        self._theme = DARK_THEME
        self.setWindowTitle("School Analytics")
        self.setFixedSize(440, 340)
        self._apply_styles()
        self._build_ui()

    def _apply_styles(self):
        t = self._theme
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {t['bg_main']};
                color: {t['text']};
                font-size: 14px;
            }}
            QLineEdit {{
                background-color: {t['bg_input']};
                border: 1px solid {t['border']};
                border-radius: 8px;
                padding: 10px;
                color: {t['text']};
            }}
            QPushButton#loginBtn {{
                background-color: {t['accent']};
                border-radius: 8px;
                padding: 10px;
                font-weight: bold;
                color: #ffffff;
            }}
            QPushButton#loginBtn:hover {{
                background-color: {t['accent_hover']};
            }}
            QPushButton#themeBtn {{
                background-color: transparent;
                border: 1px solid {t['border']};
                border-radius: 8px;
                padding: 6px 14px;
                color: {t['text_dim']};
                font-size: 12px;
                font-weight: normal;
            }}
            QPushButton#themeBtn:hover {{
                border-color: {t['accent']};
                color: {t['text']};
            }}
        """)

    def _build_ui(self):
        layout = QVBoxLayout()

        top_row = QHBoxLayout()
        top_row.addStretch()
        self.theme_btn = QPushButton("☀ Светлая тема")
        self.theme_btn.setObjectName("themeBtn")
        self.theme_btn.clicked.connect(self._toggle_theme)
        top_row.addWidget(self.theme_btn)

        self.greeting_label = QLabel(get_greeting())
        self.greeting_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.greeting_label.setStyleSheet(
            f"font-size: 16px; color: {self._theme['accent']}; font-weight: bold;"
        )

        title = QLabel("Система управления школой")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold;")

        subtitle = QLabel("Подключение к базе данных")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet(f"color: {self._theme['text_dim']};")

        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Введите имя пользователя MySQL")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Введите пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        hint = QLabel("Доступные роли: administrator, director, zavuch, economist")
        hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hint.setStyleSheet(f"color: {self._theme['text_dim']}; font-size: 11px;")

        enter_btn = QPushButton("Войти")
        enter_btn.setObjectName("loginBtn")
        enter_btn.clicked.connect(self.open_system)
        self.password_input.returnPressed.connect(self.open_system)

        layout.addLayout(top_row)
        layout.addStretch()
        layout.addWidget(self.greeting_label)
        layout.addSpacing(4)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(15)
        layout.addWidget(self.user_input)
        layout.addWidget(self.password_input)
        layout.addWidget(hint)
        layout.addSpacing(10)
        layout.addWidget(enter_btn)
        layout.addStretch()

        self.setLayout(layout)

    def _toggle_theme(self):
        if self._theme["name"] == "dark":
            self._theme = LIGHT_THEME
            self.theme_btn.setText("🌙 Тёмная тема")
        else:
            self._theme = DARK_THEME
            self.theme_btn.setText("☀ Светлая тема")
        self._apply_styles()

    def open_system(self):
        username = self.user_input.text().strip()
        password = self.password_input.text()

        role = ROLE_MAP.get(username)
        if role is None:
            QMessageBox.warning(
                self,
                "Неизвестный пользователь",
                f"Пользователь '{username}' не имеет роли в системе.\n"
                "Допустимые имена: administrator, director, zavuch, economist"
            )
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user=username,
                password=password,
                database="school"
            )
            conn.close()

            self.dashboard = SchoolDashboard(username, password, role, self._theme)
            self.dashboard.show()
            self.close()

        except Exception as e:
            QMessageBox.critical(
                self,
                "Ошибка подключения",
                f"Не удалось подключиться к MySQL.\nПроверьте имя пользователя и пароль.\n\n{e}"
            )

class SchoolDashboard(QMainWindow):

    PROC_INFO = {
        "GetYoungestTeacherSubjects": (
            "Находит самого молодого учителя (по дате рождения) и показывает\n"
            "все предметы, которые он ведёт.\n"
            "Параметры не требуются."
        ),
        "GetClassTeacher": (
            "Возвращает ФИО классного руководителя для указанного класса.\n"
            "Нужно передать номер и букву класса."
        ),
        "GetStudentsByEnrollmentDate": (
            "Выводит учеников, которые учатся в школе дольше заданного\n"
            "количества лет относительно указанной даты.\n"
            "Например: дата=2024-09-01, лет=3 — покажет тех, кто\n"
            "поступил до 2021-09-01."
        ),
        "GetGenderPercentByGrade": (
            "Показывает процент мальчиков и девочек в каждом классе.\n"
            "Параметры не требуются."
        ),
        "PromoteStudent": (
            "Переводит ученика в следующий класс (например из 7А в 8А).\n"
            "Если следующего класса нет — выводит ошибку.\n"
            "Нужен ID ученика."
        ),
        "GetStudentStatistics": (
            "Показывает сводную статистику оценок ученика:\n"
            "количество оценок, средний, минимальный и максимальный балл.\n"
            "Нужен ID ученика."
        ),
        "GetClassAverageGrades": (
            "Считает средний балл по каждому классу в указанном диапазоне\n"
            "номеров классов и сортирует от лучшего к худшему.\n"
            "Нужно указать минимальный и максимальный номер класса."
        ),
        "GetTeacherJournalStats": (
            "Показывает учителей, у которых количество выставленных оценок\n"
            "попадает в заданный диапазон.\n"
            "Нужно указать минимальное и максимальное количество оценок."
        ),
        "GetBestStudentsByClass": (
            "Находит лучшего ученика (по среднему баллу) в каждом классе\n"
            "в указанном диапазоне номеров классов.\n"
            "Нужно указать минимальный и максимальный номер класса."
        ),
    }

    PARAM_HINTS = {
        "p_grade":      "Номер класса (например: 7)",
        "p_letter":     "Буква класса (например: А)",
        "p_base_date":  "Дата в формате ГГГГ-ММ-ДД (например: 2024-09-01)",
        "p_years":      "Количество лет (например: 3)",
        "p_id_student": "ID ученика (например: 5)",
        "p_min_grade":  "Минимальный номер класса (например: 5)",
        "p_max_grade":  "Максимальный номер класса (например: 9)",
        "p_min_count":  "Минимальное количество оценок (например: 10)",
        "p_max_count":  "Максимальное количество оценок (например: 100)",
    }

    def __init__(self, user, password, role, theme=None):
        super().__init__()

        self.user     = user
        self.password = password
        self.role     = role
        self._theme   = theme or DARK_THEME

        self.setWindowTitle(
            f"School Dashboard — {get_role_label(role)} ({user})"
        )
        self.resize(1500, 900)

        self._root = QWidget()
        self.setCentralWidget(self._root)

        self._main_layout = QHBoxLayout()
        self._root.setLayout(self._main_layout)

        self.grade_btn_group  = []
        self.letter_btn_group = []

        self._menu_index = {}

        self._build_ui()
        self._apply_theme()

    def db(self):
        return mysql.connector.connect(
            host="localhost",
            user=self.user,
            password=self.password,
            database="school"
        )

    def _build_ui(self):
        self.menu = QListWidget()
        self.pages = QStackedWidget()

        menu_items = ROLE_MENU.get(self.role, [])

        page_index = 0
        for item_name in menu_items:
            self.menu.addItem(QListWidgetItem(item_name))
            self._menu_index[item_name] = page_index
            page_index += 1

        self.menu.currentRowChanged.connect(self.pages.setCurrentIndex)
        self.menu.setFixedWidth(220)

        self.theme_toggle_btn = QPushButton("☀ Светлая тема")
        self.theme_toggle_btn.setObjectName("themeToggle")
        self.theme_toggle_btn.clicked.connect(self._toggle_theme)

        role_label = QLabel(f"🔑 {get_role_label(self.role)}")
        role_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        role_label.setStyleSheet(
            f"color: {self._theme['accent']}; font-size: 12px; "
            f"font-weight: bold; padding: 4px;"
        )
        self.role_label_widget = role_label

        side = QWidget()
        side_layout = QVBoxLayout()
        side_layout.setContentsMargins(0, 0, 0, 10)
        side_layout.addWidget(self.menu)
        side_layout.addWidget(self.role_label_widget)
        side_layout.addWidget(self.theme_toggle_btn)
        side.setLayout(side_layout)
        side.setFixedWidth(240)

        self._main_layout.addWidget(side)
        self._main_layout.addWidget(self.pages)

        if "Таблицы" in self._menu_index:
            self.create_tables_page()
        if "Процедуры" in self._menu_index:
            self.create_procedures_page()
        if "Графики" in self._menu_index:
            self.create_graphs_page()
        else:
            self.canvas = None
            self.ax = None
            self.gender_filter_frame = QFrame()
            self.grade_btn_group = []
            self.letter_btn_group = []

        self.menu.setCurrentRow(0)

    def _toggle_theme(self):
        if self._theme["name"] == "dark":
            self._theme = LIGHT_THEME
            self.theme_toggle_btn.setText("🌙 Тёмная тема")
        else:
            self._theme = DARK_THEME
            self.theme_toggle_btn.setText("☀ Светлая тема")
        self._apply_theme()

    def _apply_theme(self):
        t = self._theme
        self.setStyleSheet(f"""
            QMainWindow, QWidget {{
                background-color: {t['bg_main']};
                color: {t['text']};
                font-size: 14px;
            }}
            QListWidget {{
                background-color: {t['bg_side']};
                border: none;
                padding: 10px;
                color: {t['text']};
            }}
            QListWidget::item {{
                padding: 12px;
                margin-bottom: 5px;
                border-radius: 8px;
                color: {t['text']};
            }}
            QListWidget::item:selected {{
                background-color: {t['accent']};
                color: #ffffff;
            }}
            QTableWidget {{
                background-color: {t['bg_input']};
                border: 1px solid {t['border']};
                gridline-color: {t['border']};
                color: {t['text']};
            }}
            QHeaderView::section {{
                background-color: {t['bg_header']};
                color: {t['text']};
                padding: 6px;
                border: none;
            }}
            QPushButton {{
                background-color: {t['accent']};
                border: none;
                border-radius: 8px;
                padding: 10px;
                color: #ffffff;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {t['accent_hover']};
            }}
            QPushButton#themeToggle {{
                background-color: transparent;
                border: 1px solid {t['border']};
                color: {t['text_dim']};
                font-size: 12px;
                font-weight: normal;
                margin: 4px 10px;
                padding: 7px;
            }}
            QPushButton#themeToggle:hover {{
                border-color: {t['accent']};
                color: {t['text']};
            }}
            QComboBox, QLineEdit {{
                background-color: {t['bg_input']};
                border: 1px solid {t['border']};
                border-radius: 8px;
                padding: 8px;
                color: {t['text']};
            }}
            QComboBox QAbstractItemView {{
                background-color: {t['bg_input']};
                color: {t['text']};
                selection-background-color: {t['accent']};
            }}
            QTextEdit {{
                background-color: {t['bg_input']};
                border: 1px solid {t['border']};
                border-radius: 8px;
                padding: 8px;
                color: {t['text']};
            }}
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            QScrollBar:horizontal {{
                background-color: {t['bg_main']};
                height: 6px;
            }}
            QScrollBar::handle:horizontal {{
                background-color: {t['border']};
                border-radius: 3px;
            }}
            QLabel {{
                color: {t['text']};
            }}
        """)

        self.role_label_widget.setStyleSheet(
            f"color: {t['accent']}; font-size: 12px; font-weight: bold; padding: 4px;"
        )

        for btn in self.grade_btn_group + self.letter_btn_group:
            btn.set_theme(t)

        if hasattr(self, "gender_filter_frame") and self.gender_filter_frame:
            self.gender_filter_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {t['bg_filter']};
                    border: 1px solid {t['border']};
                    border-radius: 10px;
                    padding: 4px;
                }}
            """)
            for lbl in self.gender_filter_frame.findChildren(QLabel):
                lbl.setStyleSheet(f"color: {t['text_dim']}; border: none;")

        if self.canvas:
            self._redraw_current_chart()

    def _redraw_current_chart(self):
        if not self.canvas:
            return
        t = self._theme
        self.canvas.figure.patch.set_facecolor(t["mpl_bg"])
        self.ax.set_facecolor(t["mpl_bg"])
        self._style_ax()
        self.canvas.draw()

    def create_tables_page(self):
        page = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Просмотр таблиц базы данных")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")

        allowed = ROLE_TABLES.get(self.role)
        if allowed is not None:
            perm_text = f"Доступно таблиц: {', '.join(allowed)}"
        else:
            perm_text = "Доступ: все таблицы"
        perm_label = QLabel(perm_text)
        perm_label.setStyleSheet(
            f"color: {self._theme['text_dim']}; font-size: 12px;"
        )

        top = QHBoxLayout()
        self.tables_combo = QComboBox()
        self._populate_tables_combo()

        open_btn = QPushButton("Открыть")
        open_btn.clicked.connect(self.load_table)

        self.add_btn = QPushButton("Добавить строку")
        self.add_btn.clicked.connect(self.add_row)

        self.save_btn = QPushButton("Сохранить изменения")
        self.save_btn.clicked.connect(self.save_changes)

        top.addWidget(self.tables_combo)
        top.addWidget(open_btn)
        top.addWidget(self.add_btn)
        top.addWidget(self.save_btn)

        self.table_widget = QTableWidget()

        layout.addWidget(title)
        layout.addWidget(perm_label)
        layout.addLayout(top)
        layout.addWidget(self.table_widget)

        page.setLayout(layout)
        self.pages.addWidget(page)

    def _populate_tables_combo(self):
        allowed = ROLE_TABLES.get(self.role)

        if allowed is None:
            try:
                conn = self.db()
                cur = conn.cursor()
                cur.execute("SHOW TABLES")
                for table in cur.fetchall():
                    self.tables_combo.addItem(table[0])
                conn.close()
            except Exception as e:
                QMessageBox.warning(self, "Ошибка", f"Не удалось получить список таблиц:\n{e}")
        else:
            for t in allowed:
                self.tables_combo.addItem(t)

    def load_table(self):
        table_name = self.tables_combo.currentText()

        allowed = ROLE_TABLES.get(self.role)
        print(f"Попытка подключения к БД: school | Таблица: {table_name} | Пользователь: {self.user}")
        if allowed is not None and table_name not in allowed:
            QMessageBox.warning(
                self, "Доступ запрещён",
                f"У роли «{get_role_label(self.role)}» нет прав на таблицу «{table_name}»."
            )
            return

        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute(f"SELECT * FROM {table_name}")
            data = cur.fetchall()
            cols = [x[0] for x in cur.description]

            self.table_widget.setRowCount(len(data))
            self.table_widget.setColumnCount(len(cols))
            self.table_widget.setHorizontalHeaderLabels(cols)

            editable_tables = ROLE_EDITABLE_TABLES.get(self.role)
            can_edit = editable_tables is None or table_name.lower() in editable_tables
            self.table_widget.setEditTriggers(
                QTableWidget.EditTrigger.AllEditTriggers if can_edit
                else QTableWidget.EditTrigger.NoEditTriggers
            )
            self.add_btn.setEnabled(can_edit)
            self.save_btn.setEnabled(can_edit)

            grade_col_index = None
            if table_name.lower() == "journal":
                for idx, col in enumerate(cols):
                    if col.lower() == "grade":
                        grade_col_index = idx
                        break

            for i, row in enumerate(data):
                for j, value in enumerate(row):
                    item = QTableWidgetItem(str(value))

                    if grade_col_index is not None and j == grade_col_index:
                        try:
                            g = int(value)
                            if g >= 4:
                                item.setBackground(QColor(34, 139, 34))
                                item.setForeground(QColor(255, 255, 255))
                            elif g == 3:
                                item.setBackground(QColor(184, 134, 11))
                                item.setForeground(QColor(255, 255, 255))
                            else:
                                item.setBackground(QColor(178, 34, 34))
                                item.setForeground(QColor(255, 255, 255))
                        except (ValueError, TypeError):
                            pass

                    self.table_widget.setItem(i, j, item)

            conn.close()

        except Exception as e:
            QMessageBox.critical(
                self, "Ошибка",
                f"Не удалось загрузить таблицу «{table_name}».\n"
                f"Возможно, недостаточно прав.\n\n{e}"
            )


    def add_row(self):
        editable_tables = ROLE_EDITABLE_TABLES.get(self.role)
        table_name = self.tables_combo.currentText().lower()
        can_edit = editable_tables is None or table_name in editable_tables
        if not can_edit:
            QMessageBox.warning(self, "Доступ запрещён", "Недостаточно прав для добавления записей.")
            return
        self.table_widget.insertRow(self.table_widget.rowCount())

    def save_changes(self):
        table_name = self.tables_combo.currentText()
        editable_tables = ROLE_EDITABLE_TABLES.get(self.role)
        can_edit = editable_tables is None or table_name.lower() in editable_tables
        if not can_edit:
            QMessageBox.warning(self, "Доступ запрещён", "Недостаточно прав для изменения данных.")
            return
        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute(f"SHOW COLUMNS FROM {table_name}")
            columns = [row[0] for row in cur.fetchall()]
            pk = columns[0]

            for row in range(self.table_widget.rowCount()):
                values = []
                for col in range(self.table_widget.columnCount()):
                    item = self.table_widget.item(row, col)
                    values.append(None if item is None or item.text()=="" else item.text())

                if values[0] in (None, ""):
                    insert_cols = columns[1:]
                    insert_vals = values[1:]
                    placeholders = ",".join(["%s"] * len(insert_cols))
                    cur.execute(
                        f"INSERT INTO {table_name} ({','.join(insert_cols)}) VALUES ({placeholders})",
                        insert_vals
                    )
                else:
                    set_clause = ",".join([f"{c}=%s" for c in columns[1:]])
                    cur.execute(
                        f"UPDATE {table_name} SET {set_clause} WHERE {pk}=%s",
                        values[1:] + [values[0]]
                    )

            conn.commit()
            conn.close()
            QMessageBox.information(self, "Успех", "Изменения сохранены.")
            self.load_table()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))


    def create_procedures_page(self):
        page = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Работа с хранимыми процедурами")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")

        self.proc_combo = QComboBox()

        desc_label = QLabel("Описание:")
        desc_label.setStyleSheet("font-weight: bold; margin-top: 6px;")

        self.proc_description = QTextEdit()
        self.proc_description.setReadOnly(True)
        self.proc_description.setFixedHeight(90)

        self.proc_inputs_layout = QVBoxLayout()
        self.proc_inputs = []

        self.proc_result = QTableWidget()

        run_btn = QPushButton("Запустить процедуру")
        run_btn.clicked.connect(self.run_procedure)

        self._populate_procedures_combo()
        self.proc_combo.currentTextChanged.connect(self.update_proc_ui)

        layout.addWidget(title)
        layout.addWidget(self.proc_combo)
        layout.addWidget(desc_label)
        layout.addWidget(self.proc_description)

        inputs_frame = QFrame()
        inputs_frame.setLayout(self.proc_inputs_layout)
        layout.addWidget(inputs_frame)
        layout.addWidget(run_btn)
        layout.addWidget(self.proc_result)

        page.setLayout(layout)
        self.pages.addWidget(page)

        self.update_proc_ui()

    def _populate_procedures_combo(self):
        allowed = ROLE_PROCEDURES.get(self.role)

        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute("""
                SELECT routine_name
                FROM information_schema.routines
                WHERE routine_schema='school'
                AND routine_type='PROCEDURE'
                ORDER BY routine_name
            """)
            all_procs = [row[0] for row in cur.fetchall()]
            conn.close()
        except Exception:
            all_procs = list(self.PROC_INFO.keys())

        if allowed is None:
            # Все процедуры
            for p in all_procs:
                self.proc_combo.addItem(p)
        else:
            for p in all_procs:
                if p in allowed:
                    self.proc_combo.addItem(p)
            if self.proc_combo.count() == 0:
                for p in allowed:
                    self.proc_combo.addItem(p)

    def update_proc_ui(self):
        while self.proc_inputs_layout.count():
            item = self.proc_inputs_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                while item.layout().count():
                    sub = item.layout().takeAt(0)
                    if sub.widget():
                        sub.widget().deleteLater()

        self.proc_inputs = []

        proc = self.proc_combo.currentText()
        if not proc:
            return

        self.proc_description.setText(
            self.PROC_INFO.get(proc, "Хранимая процедура базы данных.")
        )

        params = []
        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute("""
                SELECT parameter_name, data_type
                FROM information_schema.parameters
                WHERE specific_schema='school'
                AND specific_name=%s
                AND parameter_mode='IN'
                ORDER BY ordinal_position
            """, (proc,))
            params = cur.fetchall()
            conn.close()
        except Exception:
            pass  

        for p_name, p_type in params:
            if not p_name:
                continue
            row = QHBoxLayout()

            label = QLabel(f"{p_name}:")
            label.setFixedWidth(200)

            field = QLineEdit()

            hint = self.PARAM_HINTS.get(p_name)
            if not hint:
                type_lower = p_type.lower()
                if "int" in type_lower:
                    hint = "Целое число (например: 1)"
                elif "char" in type_lower or "text" in type_lower:
                    hint = "Текст (например: А)"
                elif "date" in type_lower:
                    hint = "Дата в формате ГГГГ-ММ-ДД"
                elif "decimal" in type_lower or "float" in type_lower:
                    hint = "Число (например: 4.5)"
                else:
                    hint = f"Значение для {p_name}"

            field.setPlaceholderText(hint)

            row.addWidget(label)
            row.addWidget(field)

            self.proc_inputs_layout.addLayout(row)
            self.proc_inputs.append(field)

    def run_procedure(self):
        proc = self.proc_combo.currentText()
        if not proc:
            return

        allowed = ROLE_PROCEDURES.get(self.role)
        if allowed is not None and proc not in allowed:
            QMessageBox.warning(
                self, "Доступ запрещён",
                f"У роли «{get_role_label(self.role)}» нет прав на процедуру «{proc}»."
            )
            return

        params = [field.text() if field.text() else None for field in self.proc_inputs]
        placeholders = ",".join(["%s"] * len(params))
        sql = f"CALL {proc}({placeholders})"

        conn = self.db()
        cur = conn.cursor()

        try:
            cur.execute(sql, params)
            rows = cur.fetchall()

            if cur.description is None:
                conn.commit()
                QMessageBox.information(self, "Готово", "Процедура выполнена успешно.")
                self.proc_result.setRowCount(0)
                self.proc_result.setColumnCount(0)
            else:
                cols = [x[0] for x in cur.description]
                self.proc_result.setRowCount(len(rows))
                self.proc_result.setColumnCount(len(cols))
                self.proc_result.setHorizontalHeaderLabels(cols)

                for i, row in enumerate(rows):
                    for j, value in enumerate(row):
                        self.proc_result.setItem(i, j, QTableWidgetItem(str(value)))

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))

        conn.close()

    def create_graphs_page(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(8)

        title = QLabel("Визуализация данных")
        title.setStyleSheet("font-size: 22px; font-weight: bold;")

        chart_buttons = QHBoxLayout()
        self.btn_avg     = QPushButton("Успеваемость классов")
        self.btn_gender  = QPushButton("Распределение по полу")
        self.btn_teacher = QPushButton("Активность учителей")

        self.btn_avg.clicked.connect(self.show_avg_chart)
        self.btn_gender.clicked.connect(self.show_gender_chart)
        self.btn_teacher.clicked.connect(self.show_teacher_chart)

        chart_buttons.addWidget(self.btn_avg)
        chart_buttons.addWidget(self.btn_gender)
        chart_buttons.addWidget(self.btn_teacher)

        self.gender_filter_frame = QFrame()
        gender_filter_layout = QVBoxLayout()
        gender_filter_layout.setSpacing(8)

        all_row = QHBoxLayout()
        self.all_school_label = QLabel("Охват:")
        self.all_school_label.setFixedWidth(100)
        self.all_school_label.setStyleSheet("color: #aaaaaa; border: none;")
        self.btn_all_school = ToggleButton("Вся школа", self._theme)
        self.btn_all_school.setChecked(True)
        self.btn_all_school.toggled.connect(self._on_all_school_toggled)
        all_row.addWidget(self.all_school_label)
        all_row.addWidget(self.btn_all_school)
        all_row.addStretch()

        grade_row = QHBoxLayout()
        self.grade_row_label = QLabel("Класс (номер):")
        self.grade_row_label.setFixedWidth(100)
        self.grade_row_label.setStyleSheet("color: #aaaaaa; border: none;")
        self.grade_buttons_layout = QHBoxLayout()
        self.grade_buttons_layout.setSpacing(6)
        grade_sw = QWidget()
        grade_sw.setLayout(self.grade_buttons_layout)
        grade_sw.setStyleSheet("background: transparent; border: none;")
        grade_scroll = QScrollArea()
        grade_scroll.setWidget(grade_sw)
        grade_scroll.setWidgetResizable(True)
        grade_scroll.setFixedHeight(56)
        grade_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        grade_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        grade_scroll.setStyleSheet("background: transparent; border: none;")
        grade_row.addWidget(self.grade_row_label)
        grade_row.addWidget(grade_scroll)

        letter_row = QHBoxLayout()
        self.letter_row_label = QLabel("Параллель:")
        self.letter_row_label.setFixedWidth(100)
        self.letter_row_label.setStyleSheet("color: #aaaaaa; border: none;")
        self.letter_buttons_layout = QHBoxLayout()
        self.letter_buttons_layout.setSpacing(6)
        letter_sw = QWidget()
        letter_sw.setLayout(self.letter_buttons_layout)
        letter_sw.setStyleSheet("background: transparent; border: none;")
        letter_scroll = QScrollArea()
        letter_scroll.setWidget(letter_sw)
        letter_scroll.setWidgetResizable(True)
        letter_scroll.setFixedHeight(56)
        letter_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        letter_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        letter_scroll.setStyleSheet("background: transparent; border: none;")
        letter_row.addWidget(self.letter_row_label)
        letter_row.addWidget(letter_scroll)

        build_row = QHBoxLayout()
        self.build_gender_btn = QPushButton("Построить диаграмму")
        self.build_gender_btn.setFixedWidth(220)
        self.build_gender_btn.clicked.connect(self.chart_gender)
        build_row.addStretch()
        build_row.addWidget(self.build_gender_btn)

        gender_filter_layout.addLayout(all_row)
        gender_filter_layout.addLayout(grade_row)
        gender_filter_layout.addLayout(letter_row)
        gender_filter_layout.addLayout(build_row)

        self.gender_filter_frame.setLayout(gender_filter_layout)
        self.gender_filter_frame.hide()

        fig = Figure()
        fig.set_tight_layout(True)
        self.canvas = FigureCanvasQTAgg(fig)
        self.canvas.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        self.ax = self.canvas.figure.add_subplot(111)

        layout.addWidget(title)
        layout.addLayout(chart_buttons)
        layout.addWidget(self.gender_filter_frame)
        layout.addWidget(self.canvas, stretch=1)

        page.setLayout(layout)
        self.pages.addWidget(page)

        self._load_grade_buttons()
        self._load_letter_buttons()

    def _load_grade_buttons(self):
        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute("SELECT DISTINCT grade FROM Class ORDER BY grade")
            rows = cur.fetchall()
            conn.close()
            for (grade,) in rows:
                btn = ToggleButton(str(grade), self._theme)
                btn.toggled.connect(self._on_filter_btn_toggled)
                self.grade_buttons_layout.addWidget(btn)
                self.grade_btn_group.append(btn)
            self.grade_buttons_layout.addStretch()
        except Exception:
            pass

    def _load_letter_buttons(self):
        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute("SELECT DISTINCT letter FROM Class ORDER BY letter")
            rows = cur.fetchall()
            conn.close()
            for (letter,) in rows:
                btn = ToggleButton(str(letter), self._theme)
                btn.toggled.connect(self._on_filter_btn_toggled)
                self.letter_buttons_layout.addWidget(btn)
                self.letter_btn_group.append(btn)
            self.letter_buttons_layout.addStretch()
        except Exception:
            pass

    def _on_all_school_toggled(self, checked):
        if checked:
            for btn in self.grade_btn_group + self.letter_btn_group:
                btn.setChecked(False)

    def _on_filter_btn_toggled(self, checked):
        if checked:
            self.btn_all_school.setChecked(False)

    def show_avg_chart(self):
        self.gender_filter_frame.hide()
        self.chart_avg()

    def show_gender_chart(self):
        self.gender_filter_frame.show()
        any_selected = any(
            b.is_active() for b in self.grade_btn_group + self.letter_btn_group
        )
        if not any_selected and not self.btn_all_school.is_active():
            self.btn_all_school.setChecked(True)
        self.chart_gender()

    def show_teacher_chart(self):
        self.gender_filter_frame.hide()
        self.chart_teacher()

    def reset_chart(self):
        self.canvas.figure.clear()
        self.ax = self.canvas.figure.add_subplot(111)
        t = self._theme
        self.canvas.figure.patch.set_facecolor(t["mpl_bg"])
        self.ax.set_facecolor(t["mpl_bg"])

    def _style_ax(self):
        t = self._theme
        self.ax.tick_params(colors=t["mpl_fg"])
        self.ax.title.set_color(t["mpl_fg"])
        self.ax.xaxis.label.set_color(t["mpl_fg"])
        self.ax.yaxis.label.set_color(t["mpl_fg"])
        for spine in self.ax.spines.values():
            spine.set_edgecolor(t["mpl_grid"])
        for lbl in self.ax.get_xticklabels() + self.ax.get_yticklabels():
            lbl.set_color(t["mpl_fg"])

    def chart_avg(self):
        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute("""
                SELECT
                    CONCAT(c.grade, c.letter),
                    ROUND(COALESCE(AVG(j.grade), 0), 2)
                FROM Class c
                LEFT JOIN Student s ON c.id_class = s.id_class
                LEFT JOIN Journal j ON s.id_student = j.id_student
                GROUP BY c.id_class
                ORDER BY c.grade, c.letter
            """)
            data = cur.fetchall()
            conn.close()

            self.reset_chart()
            self.ax.bar(
                [x[0] for x in data],
                [x[1] for x in data],
                color=self._theme["accent"]
            )
            self.ax.set_title("Средний балл классов", fontsize=14, pad=12)
            self.ax.set_ylabel("Средний балл")
            self.ax.set_xlabel("Класс")
            self._style_ax()
            self.canvas.draw()

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось построить график:\n{e}")

    def chart_gender(self):
        selected_grades  = [b.text() for b in self.grade_btn_group  if b.is_active()]
        selected_letters = [b.text() for b in self.letter_btn_group if b.is_active()]
        all_school = self.btn_all_school.is_active() or (
            not selected_grades and not selected_letters
        )

        try:
            conn = self.db()
            cur = conn.cursor()

            if all_school:
                cur.execute("SELECT gender, COUNT(*) FROM Student GROUP BY gender")
                subtitle = "Вся школа"
            elif selected_grades and not selected_letters:
                ph = ",".join(["%s"] * len(selected_grades))
                cur.execute(f"""
                    SELECT s.gender, COUNT(*)
                    FROM Student s
                    JOIN Class c ON s.id_class = c.id_class
                    WHERE c.grade IN ({ph})
                    GROUP BY s.gender
                """, selected_grades)
                subtitle = "Классы: " + ", ".join(selected_grades)
            elif selected_letters and not selected_grades:
                ph = ",".join(["%s"] * len(selected_letters))
                cur.execute(f"""
                    SELECT s.gender, COUNT(*)
                    FROM Student s
                    JOIN Class c ON s.id_class = c.id_class
                    WHERE c.letter IN ({ph})
                    GROUP BY s.gender
                """, selected_letters)
                subtitle = "Параллели: " + ", ".join(selected_letters)
            else:
                grade_ph  = ",".join(["%s"] * len(selected_grades))
                letter_ph = ",".join(["%s"] * len(selected_letters))
                cur.execute(f"""
                    SELECT s.gender, COUNT(*)
                    FROM Student s
                    JOIN Class c ON s.id_class = c.id_class
                    WHERE c.grade  IN ({grade_ph})
                      AND c.letter IN ({letter_ph})
                    GROUP BY s.gender
                """, selected_grades + selected_letters)
                subtitle = (
                    "Классы " +
                    ", ".join(f"{g}{l}" for g in selected_grades for l in selected_letters)
                )

            data = cur.fetchall()
            conn.close()

            self.reset_chart()
            if not data:
                self.ax.text(
                    0.5, 0.5,
                    "Нет данных для выбранного фильтра",
                    ha="center", va="center",
                    transform=self.ax.transAxes,
                    fontsize=14,
                    color=self._theme["mpl_fg"]
                )
            else:
                wedge_colors = ["#4e7cff", "#ff6b8a", "#4ecfff", "#ffa94e"]
                self.ax.pie(
                    [x[1] for x in data],
                    labels=[x[0] for x in data],
                    autopct="%1.1f%%",
                    colors=wedge_colors[:len(data)],
                    textprops={"color": self._theme["mpl_fg"]}
                )

            self.ax.set_title(
                f"Распределение учеников по полу\n{subtitle}",
                fontsize=14, pad=12,
                color=self._theme["mpl_fg"]
            )
            self.canvas.draw()

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось построить график:\n{e}")

    def chart_teacher(self):
        try:
            conn = self.db()
            cur = conn.cursor()
            cur.execute("""
                SELECT
                    t.last_name,
                    COUNT(j.id_journal)
                FROM Teacher t
                JOIN Journal j ON t.id_teacher = j.id_teacher
                GROUP BY t.id_teacher
                ORDER BY COUNT(j.id_journal) DESC
            """)
            data = cur.fetchall()
            conn.close()

            self.reset_chart()
            self.ax.plot(
                [x[0] for x in data],
                [x[1] for x in data],
                marker="o",
                color=self._theme["accent"],
                linewidth=2,
                markersize=8
            )
            self.ax.set_title("Активность учителей", fontsize=14, pad=12)
            self.ax.set_ylabel("Количество оценок")
            self._style_ax()
            self.canvas.draw()

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось построить график:\n{e}")


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = LoginPage()
    window.show()

    sys.exit(app.exec())