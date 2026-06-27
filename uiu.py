import sys
import csv
import os
import random
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt

# ---------- Small helper widgets ----------
class DynamicRow(QWidget):
    """Row for multi-column searching: Column | MatchType | Term | Logic | Remove"""
    def __init__(self, columns, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout()
        layout.setSpacing(6)
        layout.setContentsMargins(0, 0, 0, 0)

        self.col_combo = QComboBox()
        self.col_combo.addItems(columns)

        self.match_combo = QComboBox()
        self.match_combo.addItems(["Contains", "Starts With", "Ends With"])

        self.term_input = QLineEdit()
        self.term_input.setPlaceholderText("Enter term")

        self.logic_combo = QComboBox()
        self.logic_combo.addItems(["AND", "OR", "NOT"])

        self.remove_btn = QPushButton("×")
        self.remove_btn.setFixedWidth(28)
        self.remove_btn.setStyleSheet("background-color:#ef4444;color:white;font-weight:bold;border-radius:6px;")

        layout.addWidget(self.col_combo)
        layout.addWidget(self.match_combo)
        layout.addWidget(self.term_input, 1)
        layout.addWidget(self.logic_combo)
        layout.addWidget(self.remove_btn)

        self.setLayout(layout)


class SortRow(QWidget):
    """Row for multi-column sorting: Column | Algorithm | Remove"""
    def __init__(self, columns, algorithms, parent=None):
        super().__init__(parent)
        layout = QHBoxLayout()
        layout.setSpacing(6)
        layout.setContentsMargins(0, 0, 0, 0)

        self.col_combo = QComboBox()
        self.col_combo.addItems(columns)

        self.alg_combo = QComboBox()
        self.alg_combo.addItems(algorithms)

        self.remove_btn = QPushButton("×")
        self.remove_btn.setFixedWidth(28)
        self.remove_btn.setStyleSheet("background-color:#ef4444;color:white;font-weight:bold;border-radius:6px;")

        layout.addWidget(QLabel("Column:"))
        layout.addWidget(self.col_combo)
        layout.addWidget(QLabel("Algorithm:"))
        layout.addWidget(self.alg_combo)
        layout.addWidget(self.remove_btn)

        self.setLayout(layout)


# ---------- Main Window ----------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Entity Analyzer Dashboard — Final")
        self.setGeometry(160, 60, 1360, 760)

        # Default columns (will be overridden if a CSV with headers is loaded)
        self.columns = [f"Column {i}" for i in range(1, 9)]
        self.algorithms = ["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort", "Heap Sort"]

        # Light theme
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f3f4f6;
                font-family: 'Segoe UI', Arial, sans-serif;
                color: #111827;
            }
            QLabel { color: #111827; font-size:13px; }
            QPushButton { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 #a5b4fc, stop:1 #dbeafe);
                color:#1e293b;
                border-radius:10px;
                padding:6px 12px;
                font-weight:600;
            }
            QPushButton:hover { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 #818cf8, stop:1 #bfdbfe);
            }
            QGroupBox { 
                background:white; 
                border:1px solid #e5e7eb; 
                border-radius:12px; 
                padding:12px; 
                color:#111827;
            }
            QLineEdit, QComboBox {
                border:1px solid #d1d5db;
                border-radius:8px;
                padding:6px;
                background-color:white;
                color:#1e293b;
            }
            QHeaderView::section { background:#6366f1; color:white; padding:8px; }
            QTableWidget { 
                gridline-color: #e5e7eb; 
                background-color: #ffffff; 
                color:#1e293b; 
                alternate-background-color: #f9fafb; 
            }
            QProgressBar { 
                border:1px solid #d1d5db; 
                border-radius:8px; 
                text-align:center; 
                height:18px; 
                color:#1e293b;
            }
            QProgressBar::chunk { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0, stop:0 #818cf8, stop:1 #a5b4fc);
            }
            QRadioButton, QCheckBox { color:#111827; }
            QMenuBar { background-color: #f9fafb; color: #111827; }
            QMenuBar::item:selected { background-color: #6366f1; color:white; }
        """)

        self.initUI()

    def initUI(self):
        # --- menu bar ---
        menubar = QMenuBar(self)
        menubar.setStyleSheet("background-color: #f9fafb; color: #111827;")
        file_menu = menubar.addMenu("File")
        help_menu = menubar.addMenu("Help")
        file_menu.addAction(QAction("Exit", self, triggered=self.close))
        help_menu.addAction(QAction("About", self, triggered=lambda: self.statusBar().showMessage("Project UI — Data Structures Course")))
        self.setMenuBar(menubar)

        # --- central layout (70/30 split) ---
        central = QWidget()
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(14, 14, 14, 14)
        main_layout.setSpacing(14)

        # ---- left: table (70%) ----
        left_layout = QVBoxLayout()
        table_group = QGroupBox("Entity Data Table")
        table_layout = QVBoxLayout()
        table_layout.setContentsMargins(6, 6, 6, 6)
        table_layout.setSpacing(8)

        # top row above table: load/save buttons on right
        top_row = QHBoxLayout()
        top_row.addStretch()
        self.load_btn = QPushButton("📂 Load CSV")
        self.save_btn = QPushButton("💾 Save CSV")
        self.load_btn.setFixedHeight(30)
        self.save_btn.setFixedHeight(30)
        self.load_btn.clicked.connect(self.load_csv)
        self.save_btn.clicked.connect(self.save_csv)
        top_row.addWidget(self.load_btn)
        top_row.addWidget(self.save_btn)

        # table widget
        self.table = QTableWidget(0, len(self.columns))
        self.table.setHorizontalHeaderLabels(self.columns)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)

        table_layout.addLayout(top_row)
        table_layout.addWidget(self.table)
        table_group.setLayout(table_layout)
        left_layout.addWidget(table_group)

        # ---- right: control panel (30%) ----
        right_layout = QVBoxLayout()
        right_layout.setSpacing(12)

        # --- Scraping controls ---
        scrape_group = QGroupBox("Scraping Controls")
        s_layout = QVBoxLayout()
        btn_row = QHBoxLayout()
        self.start_btn = QPushButton("Start")
        self.pause_btn = QPushButton("Pause")
        self.resume_btn = QPushButton("Resume")
        self.stop_btn = QPushButton("Stop")
        btn_row.addWidget(self.start_btn)
        btn_row.addWidget(self.pause_btn)
        btn_row.addWidget(self.resume_btn)
        btn_row.addWidget(self.stop_btn)
        s_layout.addLayout(btn_row)
        self.progress = QProgressBar()
        self.progress.setValue(0)
        s_layout.addWidget(self.progress)
        scrape_group.setLayout(s_layout)

        # --- Single-column search ---
        single_search = QGroupBox("Single-Column Search")
        ss_layout = QVBoxLayout()
        ss_row = QHBoxLayout()
        self.search_col = QComboBox(); self.search_col.addItems(self.columns)
        self.search_input = QLineEdit(); self.search_input.setPlaceholderText("Enter term")
        ss_row.addWidget(QLabel("Column:"))
        ss_row.addWidget(self.search_col)
        ss_row.addWidget(self.search_input)
        ss_layout.addLayout(ss_row)
        match_row = QHBoxLayout()
        self.s_contains = QRadioButton("Contains"); self.s_contains.setChecked(True)
        self.s_starts = QRadioButton("Starts With"); self.s_ends = QRadioButton("Ends With")
        match_row.addWidget(self.s_contains); match_row.addWidget(self.s_starts); match_row.addWidget(self.s_ends)
        ss_layout.addLayout(match_row)
        btns = QHBoxLayout()
        self.s_search_btn = QPushButton("Search")
        self.s_clear_btn = QPushButton("Clear")
        self.s_search_btn.clicked.connect(self.single_search_action)
        self.s_clear_btn.clicked.connect(self.clear_table_filter)
        btns.addWidget(self.s_search_btn); btns.addWidget(self.s_clear_btn)
        ss_layout.addLayout(btns)
        single_search.setLayout(ss_layout)

        # --- Multi-column search ---
        self.multi_search = QGroupBox("Multi-Column Search")
        self.ms_layout = QVBoxLayout()
        self.ms_layout.setSpacing(8)
        self.search_rows = []
        # Buttons for multi-search
        ms_btn_row = QHBoxLayout()
        self.add_condition_btn = QPushButton("+ Add Condition")
        self.search_now_btn = QPushButton("Search Now")
        self.add_condition_btn.clicked.connect(self.add_search_row)
        self.search_now_btn.clicked.connect(lambda: self.fake_action("Multi Search Executed"))
        ms_btn_row.addWidget(self.add_condition_btn)
        ms_btn_row.addWidget(self.search_now_btn)
        self.ms_layout.addLayout(ms_btn_row)
        self.multi_search.setLayout(self.ms_layout)
        # add default condition safely
        self.add_search_row()

        # --- Single-column sorting ---
        single_sort = QGroupBox("Single-Column Sorting")
        st_layout = QVBoxLayout()
        st_row = QHBoxLayout()
        self.sort_col = QComboBox(); self.sort_col.addItems(self.columns)
        self.sort_alg = QComboBox(); self.sort_alg.addItems(self.algorithms)
        st_row.addWidget(QLabel("Column:")); st_row.addWidget(self.sort_col)
        st_row.addWidget(QLabel("Algorithm:")); st_row.addWidget(self.sort_alg)
        st_layout.addLayout(st_row)
        self.sort_btn = QPushButton("Sort")
        self.sort_btn.clicked.connect(self.single_sort_action)
        self.sort_time_label = QLabel(""); self.sort_time_label.setStyleSheet("color:gray;font-style:italic;")
        st_layout.addWidget(self.sort_btn)
        st_layout.addWidget(self.sort_time_label)
        single_sort.setLayout(st_layout)

        # --- Multi-column sorting ---
        self.multi_sort = QGroupBox("Multi-Column Sorting")
        self.mt_layout = QVBoxLayout()
        self.mt_layout.setSpacing(8)
        self.sort_rows = []
        ms2_btn_row = QHBoxLayout()
        self.add_level_btn = QPushButton("+ Add Level")
        self.sort_now_btn = QPushButton("Sort Now")
        self.add_level_btn.clicked.connect(self.add_sort_row)
        self.sort_now_btn.clicked.connect(self.multi_sort_action)
        ms2_btn_row.addWidget(self.add_level_btn)
        ms2_btn_row.addWidget(self.sort_now_btn)
        self.mt_layout.addLayout(ms2_btn_row)
        self.multi_sort.setLayout(self.mt_layout)
        # add default level safely
        self.add_sort_row()
        self.multi_sort_result = QLabel(""); self.multi_sort_result.setStyleSheet("color:gray;font-style:italic;")
        self.mt_layout.addWidget(self.multi_sort_result)

        # assemble right layout
        right_layout.addWidget(scrape_group)
        right_layout.addWidget(single_search)
        right_layout.addWidget(self.multi_search)
        right_layout.addWidget(single_sort)
        right_layout.addWidget(self.multi_sort)

        # add left/right to main layout (70/30)
        main_layout.addLayout(left_layout, 7)
        main_layout.addLayout(right_layout, 3)

        central.setLayout(main_layout)
        self.setCentralWidget(central)

        # status bar
        self.setStatusBar(QStatusBar())
        self.statusBar().showMessage("Ready")

    # ---------- Table CSV load/save ----------
    def load_csv(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open CSV", os.getcwd(), "CSV Files (*.csv)")
        if not path:
            return
        try:
            with open(path, newline='', encoding='utf-8') as f:
                reader = csv.reader(f)
                rows = list(reader)
            if not rows:
                self.statusBar().showMessage("CSV is empty")
                return
            headers = rows[0]
            data_rows = rows[1:]
            self.columns = headers
            self.table.setColumnCount(len(headers))
            self.table.setHorizontalHeaderLabels(headers)
            self.table.setRowCount(0)
            for r in data_rows:
                row_idx = self.table.rowCount()
                self.table.insertRow(row_idx)
                for c, val in enumerate(r):
                    item = QTableWidgetItem(val)
                    self.table.setItem(row_idx, c, item)
            self._sync_columns_to_controls()
            self.statusBar().showMessage(f"✅ Data loaded successfully: {os.path.basename(path)}")
        except Exception as e:
            self.statusBar().showMessage(f"Error loading CSV: {e}")

    def save_csv(self):
        if self.table.rowCount() == 0:
            self.statusBar().showMessage("No data to save")
            return
        path, _ = QFileDialog.getSaveFileName(self, "Save CSV", os.getcwd(), "CSV Files (*.csv)")
        if not path:
            return
        if not path.lower().endswith(".csv"):
            path += ".csv"
        try:
            with open(path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                headers = [self.table.horizontalHeaderItem(c).text() if self.table.horizontalHeaderItem(c) else f"Column{c+1}" for c in range(self.table.columnCount())]
                writer.writerow(headers)
                for r in range(self.table.rowCount()):
                    row_vals = []
                    for c in range(self.table.columnCount()):
                        item = self.table.item(r, c)
                        row_vals.append(item.text() if item else "")
                    writer.writerow(row_vals)
            self.statusBar().showMessage(f"💾 Table saved to {os.path.basename(path)}")
        except Exception as e:
            self.statusBar().showMessage(f"Error saving CSV: {e}")

    def _sync_columns_to_controls(self):
        header_list = [self.table.horizontalHeaderItem(c).text() if self.table.horizontalHeaderItem(c) else f"Column {c+1}" for c in range(self.table.columnCount())]
        self.columns = header_list
        self.search_col.clear(); self.search_col.addItems(self.columns)
        self.sort_col.clear(); self.sort_col.addItems(self.columns)
        for r in self.search_rows:
            current_term = r.term_input.text()
            r.col_combo.clear(); r.col_combo.addItems(self.columns)
            r.term_input.setText(current_term)
        for r in self.sort_rows:
            r.col_combo.clear(); r.col_combo.addItems(self.columns)

    # ---------- Dynamic add/remove handlers ----------
    def add_search_row(self):
        row = DynamicRow(self.columns)
        row.remove_btn.clicked.connect(lambda: self._remove_row(row, self.search_rows, self.ms_layout))
        self.ms_layout.insertWidget(self.ms_layout.count() - 1, row)
        self.search_rows.append(row)

    def add_sort_row(self):
        row = SortRow(self.columns, self.algorithms)
        row.remove_btn.clicked.connect(lambda: self._remove_row(row, self.sort_rows, self.mt_layout))
        self.mt_layout.insertWidget(self.mt_layout.count() - 2, row)
        self.sort_rows.append(row)

    def _remove_row(self, row, list_ref, layout_ref):
        row.deleteLater()
        if row in list_ref:
            list_ref.remove(row)

    # ---------- Placeholder/simulated behaviors ----------
    def fake_sort_time(self):
        t = random.randint(18, 220)
        self.sort_time_label.setText(f"Sorted in {t} ms")
        self.multi_sort_result.setText(f"Sorting completed in {t} ms")

    def fake_action(self, msg):
        self.statusBar().showMessage(msg)

    # ---------- Single search / sort handlers (placeholders) ----------
    def single_search_action(self):
        col = self.search_col.currentIndex()
        term = self.search_input.text().strip()
        if term == "":
            self.statusBar().showMessage("Enter a term to search")
            return
        mode = "contains" if self.s_contains.isChecked() else ("starts" if self.s_starts.isChecked() else "ends")
        matched = 0
        for r in range(self.table.rowCount()):
            item = self.table.item(r, col)
            text = item.text() if item else ""
            ok = False
            if mode == "contains" and term.lower() in text.lower():
                ok = True
            elif mode == "starts" and text.lower().startswith(term.lower()):
                ok = True
            elif mode == "ends" and text.lower().endswith(term.lower()):
                ok = True
            self.table.setRowHidden(r, not ok)
            if ok: matched += 1
        self.statusBar().showMessage(f"{matched} result(s) shown (single-column search)")

    def clear_table_filter(self):
        for r in range(self.table.rowCount()):
            self.table.setRowHidden(r, False)
        self.statusBar().showMessage("Filters cleared")

    def single_sort_action(self):
        col = self.sort_col.currentText()
        alg = self.sort_alg.currentText()
        t = random.randint(10, 200)
        self.sort_time_label.setText(f"Sorted {col} with {alg} in {t} ms")
        self.statusBar().showMessage(f"Sorted {col} using {alg} — {t} ms")

    def multi_sort_action(self):
        pairs = [(r.col_combo.currentText(), r.alg_combo.currentText()) for r in self.sort_rows]
        t = random.randint(20, 300)
        self.multi_sort_result.setText(f"Sorting completed in {t} ms")
        self.statusBar().showMessage(f"Multi-column sort applied: {pairs} — {t} ms")


# ---------- Run ----------
if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())