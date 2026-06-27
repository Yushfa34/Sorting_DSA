import sys
import csv
import os
import random
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
import pandas as pd
import time

# ---------- Main Window ----------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SORT AND SEARCH")
        self.setGeometry(160, 60, 1360, 760)

        # Default columns (will be overridden if a CSV with headers is loaded)
        self.columns = [f"Column {i}" for i in range(1, 9)]
        self.algorithms = ["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort", "Hybrid Merge Sort", "Counting Sort", "Radix Sort","Bucket Sort"]

        # Lists to store sorting and searching criteria
        self.sort_criteria = []  # List of tuples: (column, algorithm)
        self.search_criteria = []  # List of tuples: (column, match_type, term, operator)

        # Modern Botanical Theme - Beige and Bottle Green
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #E8DCC4, stop:0.5 #F5F5DC, stop:1 #D4E7C5);
                font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
                color: #1B4332;
            }
            QLabel { 
                color: #1B4332; 
                font-size:13px;
                font-weight:500;
            }
            QPushButton { 
                background: qlineargradient(x1:0,y1:0,x2:0,y2:1, 
                    stop:0 #40916C, stop:0.5 #2D6A4F, stop:1 #1B4332);
                color: white;
                border: none;
                border-radius: 14px;
                padding: 8px 16px;
                font-weight: 600;
                font-size: 13px;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            QPushButton:hover { 
                background: qlineargradient(x1:0,y1:0,x2:0,y2:1, 
                    stop:0 #52B788, stop:0.5 #40916C, stop:1 #2D6A4F);
                border: 2px solid #B7E4C7;
            }
            QPushButton:pressed {
                background: #1B4332;
                padding: 9px 15px 7px 17px;
            }
            QGroupBox { 
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #FFFEF7, stop:1 #FEFAE0);
                border: 3px solid #74C69D;
                border-radius: 18px;
                padding: 18px;
                margin-top: 12px;
                color: #1B4332;
                font-weight: 700;
                font-size: 14px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 4px 12px;
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #2D6A4F, stop:1 #40916C);
                color: white;
                border-radius: 8px;
                margin-left: 10px;
            }
            QLineEdit, QComboBox {
                border: 2px solid #B7E4C7;
                border-radius: 10px;
                padding: 8px 12px;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #FFFFFF, stop:1 #FFFEF7);
                color: #1B4332;
                font-size: 13px;
                selection-background-color: #74C69D;
            }
            QLineEdit:focus, QComboBox:focus {
                border: 2px solid #40916C;
                background: white;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #2D6A4F;
                margin-right: 8px;
            }
            QHeaderView::section { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #1B4332, stop:0.5 #2D6A4F, stop:1 #1B4332);
                color: white;
                padding: 10px;
                font-weight: bold;
                font-size: 13px;
                border: none;
                border-right: 1px solid #40916C;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            QTableWidget { 
                gridline-color: #D8F3DC;
                background-color: #FFFEF7;
                color: #1B4332;
                alternate-background-color: #F5F5DC;
                border: 3px solid #95D5B2;
                border-radius: 12px;
                selection-background-color: #B7E4C7;
                selection-color: #1B4332;
            }
            QTableWidget::item {
                padding: 6px;
                border-bottom: 1px solid #E8F5E9;
            }
            QTableWidget::item:selected {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #B7E4C7, stop:1 #95D5B2);
            }
            QProgressBar { 
                border: 2px solid #74C69D;
                border-radius: 10px;
                text-align: center;
                height: 22px;
                color: #1B4332;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #FFFEF7, stop:1 #FEFAE0);
                font-weight: 600;
            }
            QProgressBar::chunk { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0, 
                    stop:0 #52B788, stop:0.5 #40916C, stop:1 #2D6A4F);
                border-radius: 8px;
                margin: 2px;
            }
            QRadioButton, QCheckBox { 
                color: #1B4332;
                font-weight: 500;
                spacing: 8px;
            }
            QRadioButton::indicator, QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 9px;
                border: 2px solid #74C69D;
                background: white;
            }
            QRadioButton::indicator:checked, QCheckBox::indicator:checked {
                background: qradialgradient(cx:0.5, cy:0.5, radius:0.5,
                    fx:0.5, fy:0.5, stop:0 #40916C, stop:1 #2D6A4F);
            }
            QMenuBar { 
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #D4E7C5, stop:1 #E8DCC4);
                color: #1B4332;
                font-weight: 600;
                padding: 4px;
                border-bottom: 3px solid #74C69D;
            }
            QMenuBar::item {
                padding: 6px 12px;
                border-radius: 6px;
            }
            QMenuBar::item:selected { 
                background: qlineargradient(x1:0,y1:0,x2:0,y2:1,
                    stop:0 #40916C, stop:1 #2D6A4F);
                color: white;
            }
            QListWidget {
                border: 2px solid #95D5B2;
                border-radius: 10px;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #FFFFFF, stop:1 #FFFEF7);
                color: #1B4332;
                padding: 6px;
                font-size: 12px;
            }
            QListWidget::item {
                padding: 6px;
                border-radius: 6px;
                margin: 2px;
            }
            QListWidget::item:hover {
                background: #E8F5E9;
            }
            QListWidget::item:selected {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #B7E4C7, stop:1 #95D5B2);
                color: #1B4332;
                font-weight: 600;
            }
            QStatusBar {
                background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                    stop:0 #D4E7C5, stop:1 #E8DCC4);
                color: #1B4332;
                font-weight: 500;
                border-top: 2px solid #95D5B2;
            }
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

        # --- STATIC SORTING SECTION ---
        sort_group = QGroupBox("Sorting")
        sort_layout = QVBoxLayout()
        sort_layout.setSpacing(8)

        # Display box showing sorting order
        sort_display_label = QLabel("Sorting Order:")
        self.sort_display_list = QListWidget()
        self.sort_display_list.setMaximumHeight(80)
        sort_layout.addWidget(sort_display_label)
        sort_layout.addWidget(self.sort_display_list)

        # Single static row for sorting
        sort_row = QHBoxLayout()
        sort_row.addWidget(QLabel("Column:"))
        self.sort_col_combo = QComboBox()
        self.sort_col_combo.addItems(self.columns)
        sort_row.addWidget(self.sort_col_combo)
        
        sort_row.addWidget(QLabel("Algorithm:"))
        self.sort_alg_combo = QComboBox()
        self.sort_alg_combo.addItems(self.algorithms)
        sort_row.addWidget(self.sort_alg_combo)
        sort_layout.addLayout(sort_row)

        # Sort button
        sort_btn_row = QHBoxLayout()
        self.add_sort_btn = QPushButton("Add to Sort")
        self.clear_sort_btn = QPushButton("Clear All")
        self.add_sort_btn.clicked.connect(self.handle_add_sort)
        self.clear_sort_btn.clicked.connect(self.clear_sort_criteria)
        sort_btn_row.addWidget(self.add_sort_btn)
        sort_btn_row.addWidget(self.clear_sort_btn)
        sort_layout.addLayout(sort_btn_row)

        self.sort_result_label = QLabel("")
        self.sort_result_label.setStyleSheet("color:gray;font-style:italic;")
        sort_layout.addWidget(self.sort_result_label)
        sort_group.setLayout(sort_layout)

        # --- STATIC SEARCHING SECTION ---
        search_group = QGroupBox("Searching")
        search_layout = QVBoxLayout()
        search_layout.setSpacing(8)

        # Display box showing search criteria
        search_display_label = QLabel("Search Criteria:")
        self.search_display_list = QListWidget()
        self.search_display_list.setMaximumHeight(80)
        search_layout.addWidget(search_display_label)
        search_layout.addWidget(self.search_display_list)

        # Single static row for searching
        search_row1 = QHBoxLayout()
        search_row1.addWidget(QLabel("Column:"))
        self.search_col_combo = QComboBox()
        self.search_col_combo.addItems(self.columns)
        search_row1.addWidget(self.search_col_combo)
        
        search_row1.addWidget(QLabel("Match:"))
        self.search_match_combo = QComboBox()
        self.search_match_combo.addItems(["Contains", "Starts With", "Ends With"])
        search_row1.addWidget(self.search_match_combo)
        search_layout.addLayout(search_row1)

        search_row2 = QHBoxLayout()
        search_row2.addWidget(QLabel("Term:"))
        self.search_term_input = QLineEdit()
        self.search_term_input.setPlaceholderText("Enter search term")
        search_row2.addWidget(self.search_term_input)
        
        search_row2.addWidget(QLabel("Operator:"))
        self.search_operator_combo = QComboBox()
        self.search_operator_combo.addItems(["AND", "OR", "NOT"])
        self.search_operator_combo.setEnabled(False)  # Disabled initially
        search_row2.addWidget(self.search_operator_combo)
        search_layout.addLayout(search_row2)

        # Search buttons
        search_btn_row = QHBoxLayout()
        self.add_search_btn = QPushButton("Add Condition")
        self.clear_search_btn = QPushButton("Clear All")
        self.add_search_btn.clicked.connect(self.handle_add_search)
        self.clear_search_btn.clicked.connect(self.clear_search_criteria)
        search_btn_row.addWidget(self.add_search_btn)
        search_btn_row.addWidget(self.clear_search_btn)
        search_layout.addLayout(search_btn_row)

        self.search_result_label = QLabel("")
        self.search_result_label.setStyleSheet("color:gray;font-style:italic;")
        search_layout.addWidget(self.search_result_label)
        search_group.setLayout(search_layout)

        # assemble right layout
        right_layout.addWidget(scrape_group)
        right_layout.addWidget(sort_group)
        right_layout.addWidget(search_group)
        right_layout.addStretch()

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
        "Sync column headers from CSV to all combo boxes"
        header_list = [self.table.horizontalHeaderItem(c).text() if self.table.horizontalHeaderItem(c) else f"Column {c+1}" for c in range(self.table.columnCount())]
        self.columns = header_list
        
        # Update sort combo
        current_sort = self.sort_col_combo.currentText()
        self.sort_col_combo.clear()
        self.sort_col_combo.addItems(self.columns)
        if current_sort in self.columns:
            self.sort_col_combo.setCurrentText(current_sort)
        
        # Update search combo
        current_search = self.search_col_combo.currentText()
        self.search_col_combo.clear()
        self.search_col_combo.addItems(self.columns)
        if current_search in self.columns:
            self.search_col_combo.setCurrentText(current_search)

    # ---------- SORTING HANDLERS ----------
    def handle_add_sort(self):
        column = self.sort_col_combo.currentText()
        algorithm = self.sort_alg_combo.currentText()
        
        if not column:
            QMessageBox.warning(self, "No Column", "Please select a column to sort!")
            return
        
        for existing_col, _ in self.sort_criteria:
            if existing_col == column:
                QMessageBox.warning(self, "Duplicate Column", f"The column '{column}' is already in the sorting criteria!")
                return
        
        reply = QMessageBox.question(self, "Sort Now?",
                                    f"Add '{column}' to sorting criteria.\n\n"
                                    "Do you want to sort right now?\n\n"
                                    "Click 'Yes' to sort now\n"
                                    "Click 'No' to add more columns",
                                    QMessageBox.Yes | QMessageBox.No)
        
        self.sort_criteria.append((column, algorithm))
        self.update_sort_display()
        
        if reply == QMessageBox.Yes:
            self.perform_sort()

    def update_sort_display(self):
        self.sort_display_list.clear()
        for i, (col, alg) in enumerate(self.sort_criteria):
            if i == 0:
                self.sort_display_list.addItem(f"PRIMARY: {col} ({alg})")
            else:
                self.sort_display_list.addItem(f"Then by: {col} ({alg})")

    def perform_sort(self):
        if not self.sort_criteria:
            QMessageBox.warning(self, "No Criteria", "No sorting criteria defined!")
            return

        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "No Data", "No data to sort!")
            return

        row_data = []
        for r in range(self.table.rowCount()):
            row_vals = [self.table.item(r, c).text() if self.table.item(r, c) else "" for c in range(self.table.columnCount())]
            row_data.append(row_vals)

        for col, algorithm in reversed(self.sort_criteria):
            col_idx = self.columns.index(col)
            col_data = [row[col_idx] for row in row_data]
            
            try:
                col_data_numeric = [float(x) if x.replace('.', '', 1).replace('-', '', 1).isdigit() else x for x in col_data]
            except:
                col_data_numeric = col_data

            if algorithm == "Bubble Sort":
                sorted_indices = self.bubble_sort_indices(col_data_numeric)
            elif algorithm == "Selection Sort":
                sorted_indices = self.selection_sort_indices(col_data_numeric)
            elif algorithm == "Insertion Sort":
                sorted_indices = self.insertion_sort_indices(col_data_numeric)
            elif algorithm == "Merge Sort":
                sorted_indices = self.merge_sort_indices(col_data_numeric)
            elif algorithm == "Quick Sort":
                sorted_indices = self.quick_sort_indices(col_data_numeric)
            elif algorithm == "Hybrid Merge Sort":
                sorted_indices = self.hybrid_merge_sort_indices(col_data_numeric)
            elif algorithm == "Counting Sort":
                sorted_indices = self.counting_sort_indices(col_data_numeric)
            elif algorithm == "Radix Sort":
                sorted_indices = self.radix_sort_indices(col_data_numeric)
            elif algorithm == "Bucket Sort":
                sorted_indices = self.bucket_sort_indices(col_data_numeric)
            else:
                sorted_indices = list(range(len(col_data_numeric)))

            row_data = [row_data[i] for i in sorted_indices]

        self.table.setRowCount(0)
        for row in row_data:
            row_idx = self.table.rowCount()
            self.table.insertRow(row_idx)
            for c, val in enumerate(row):
                self.table.setItem(row_idx, c, QTableWidgetItem(str(val)))

        self.sort_result_label.setText(f"✅ Sorted by: {', '.join([col for col, _ in self.sort_criteria])}")
        self.statusBar().showMessage("Sorting complete.")

    def clear_sort_criteria(self):
        self.sort_criteria.clear()
        self.sort_display_list.clear()
        self.sort_result_label.setText("")
        self.statusBar().showMessage("Sorting criteria cleared")

    # ---------- SEARCHING HANDLERS ----------
    def handle_add_search(self):
        column = self.search_col_combo.currentText()
        match_type = self.search_match_combo.currentText()
        term = self.search_term_input.text().strip()
        operator = self.search_operator_combo.currentText()
        
        if not column or not term:
            QMessageBox.warning(self, "Incomplete Data", "Please select a column and enter a search term!")
            return

        if len(self.search_criteria) > 0:
            self.search_operator_combo.setEnabled(True)
        
        self.search_criteria.append((column, match_type, term, operator))
        self.update_search_display()
        self.search_term_input.clear()
        
        reply = QMessageBox.question(self, "Search Now?",
                                    f"Added: {column} {match_type} '{term}'\n\n"
                                    "Do you want to search now?\n\n"
                                    "Click 'Yes' to search\n"
                                    "Click 'No' to add more conditions",
                                    QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.perform_search()

    def update_search_display(self):
        self.search_display_list.clear()
        for i, (col, match, term, op) in enumerate(self.search_criteria):
            if i == 0:
                self.search_display_list.addItem(f"{col} {match} '{term}'")
            else:
                self.search_display_list.addItem(f"{op} {col} {match} '{term}'")

    def perform_search(self):
        if not self.search_criteria:
            QMessageBox.warning(self, "No Criteria", "No search criteria defined!")
            return

        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "No Data", "No data to search!")
            return

        matching_rows = set(range(self.table.rowCount()))

        for r in range(self.table.rowCount()):
            row_matches = []
            
            for idx, (col, match_type, term, operator) in enumerate(self.search_criteria):
                col_idx = self.columns.index(col)
                cell_value = self.table.item(r, col_idx).text() if self.table.item(r, col_idx) else ""
                
                if match_type == "Contains":
                    matches = term.lower() in cell_value.lower()
                elif match_type == "Starts With":
                    matches = cell_value.lower().startswith(term.lower())
                elif match_type == "Ends With":
                    matches = cell_value.lower().endswith(term.lower())
                else:
                    matches = False
                
                row_matches.append(matches)
            
            result = row_matches[0]
            for idx in range(1, len(self.search_criteria)):
                operator = self.search_criteria[idx][3]
                if operator == "AND":
                    result = result and row_matches[idx]
                elif operator == "OR":
                    result = result or row_matches[idx]
                elif operator == "NOT":
                    result = result and not row_matches[idx]
            
            if not result:
                self.table.setRowHidden(r, True)
            else:
                self.table.setRowHidden(r, False)

        visible_count = sum(1 for r in range(self.table.rowCount()) if not self.table.isRowHidden(r))
        self.search_result_label.setText(f"✅ Found {visible_count} match(es)")
        self.statusBar().showMessage(f"Search complete: {visible_count} results")

    def clear_search_criteria(self):
        self.search_criteria.clear()
        self.search_display_list.clear()
        self.search_result_label.setText("")
        self.search_operator_combo.setEnabled(False)
        
        for r in range(self.table.rowCount()):
            self.table.setRowHidden(r, False)
        
        self.statusBar().showMessage("Search criteria cleared")

    

    # ---------- SEARCHING HANDLERS ----------
    def handle_add_search(self):
        column = self.search_col_combo.currentText()
        match_type = self.search_match_combo.currentText()
        term = self.search_term_input.text().strip()
        operator = self.search_operator_combo.currentText()
        
        if not column or not term:
            QMessageBox.warning(self, "Incomplete Data", "Please select a column and enter a search term!")
            return

        if len(self.search_criteria) > 0:
            self.search_operator_combo.setEnabled(True)
        
        self.search_criteria.append((column, match_type, term, operator))
        self.update_search_display()
        self.search_term_input.clear()
        
        reply = QMessageBox.question(self, "Search Now?",
                                    f"Added: {column} {match_type} '{term}'\n\n"
                                    "Do you want to search now?\n\n"
                                    "Click 'Yes' to search\n"
                                    "Click 'No' to add more conditions",
                                    QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            self.perform_search()

    def update_search_display(self):
        self.search_display_list.clear()
        for i, (col, match, term, op) in enumerate(self.search_criteria):
            if i == 0:
                self.search_display_list.addItem(f"{col} {match} '{term}'")
            else:
                self.search_display_list.addItem(f"{op} {col} {match} '{term}'")

    def perform_search(self):
        if not self.search_criteria:
            QMessageBox.warning(self, "No Criteria", "No search criteria defined!")
            return

        if self.table.rowCount() == 0:
            QMessageBox.warning(self, "No Data", "No data to search!")
            return

        matching_rows = set(range(self.table.rowCount()))

        for r in range(self.table.rowCount()):
            row_matches = []
            
            for idx, (col, match_type, term, operator) in enumerate(self.search_criteria):
                col_idx = self.columns.index(col)
                cell_value = self.table.item(r, col_idx).text() if self.table.item(r, col_idx) else ""
                
                if match_type == "Contains":
                    matches = term.lower() in cell_value.lower()
                elif match_type == "Starts With":
                    matches = cell_value.lower().startswith(term.lower())
                elif match_type == "Ends With":
                    matches = cell_value.lower().endswith(term.lower())
                else:
                    matches = False
                
                row_matches.append(matches)
            
            result = row_matches[0]
            for idx in range(1, len(self.search_criteria)):
                operator = self.search_criteria[idx][3]
                if operator == "AND":
                    result = result and row_matches[idx]
                elif operator == "OR":
                    result = result or row_matches[idx]
                elif operator == "NOT":
                    result = result and not row_matches[idx]
            
            if not result:
                self.table.setRowHidden(r, True)
            else:
                self.table.setRowHidden(r, False)

        visible_count = sum(1 for r in range(self.table.rowCount()) if not self.table.isRowHidden(r))
        self.search_result_label.setText(f"✅ Found {visible_count} match(es)")
        self.statusBar().showMessage(f"Search complete: {visible_count} results")

    def clear_search_criteria(self):
        self.search_criteria.clear()
        self.search_display_list.clear()
        self.search_result_label.setText("")
        self.search_operator_combo.setEnabled(False)
        
        for r in range(self.table.rowCount()):
            self.table.setRowHidden(r, False)
        
        self.statusBar().showMessage("Search criteria cleared")

    
    

    # ---------- SORTING ALGORITHMS ----------

    def bubble_sort(self, arr):
        a = arr.copy()
        n = len(a)
        for i in range(n - 1):
            for j in range(n - i - 1):
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
        return a

    def selection_sort(self, arr):
        a = arr.copy()
        n = len(a)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if a[j] < a[min_idx]:
                    min_idx = j
            a[i], a[min_idx] = a[min_idx], a[i]
        return a

    def insertion_sort(self, arr):
        a = arr.copy()
        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0 and a[j] > key:
                a[j + 1] = a[j]
                j -= 1
            a[j + 1] = key
        return a

    def merge_sort(self, arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])
        return self._merge(left, right)

    def _merge(self, left, right):
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    def quick_sort(self, arr):
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        mid = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return self.quick_sort(left) + mid + self.quick_sort(right)

    def hybrid_merge_sort(self, arr, threshold=10):
        if len(arr) <= threshold:
            return self.insertion_sort(arr)
        mid = len(arr) // 2
        left = self.hybrid_merge_sort(arr[:mid], threshold)
        right = self.hybrid_merge_sort(arr[mid:], threshold)
        return self._merge(left, right)

    def counting_sort(self, arr):
        if not arr:
            return arr
        try:
            arr = [int(x) for x in arr]
        except:
            return sorted(arr)
        min_val = min(arr)
        max_val = max(arr)
        count = [0] * (max_val - min_val + 1)
        for num in arr:
            count[num - min_val] += 1
        sorted_arr = []
        for i, c in enumerate(count):
            sorted_arr.extend([i + min_val] * c)
        return sorted_arr

    def radix_sort(self, arr):
        try:
            arr = [int(x) for x in arr]
        except:
            return sorted(arr)
        max_num = max(arr)
        exp = 1
        while max_num // exp > 0:
            arr = self._counting_sort_for_radix(arr, exp)
            exp *= 10
        return arr

    def _counting_sort_for_radix(self, arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10
        for i in range(n):
            index = (arr[i] // exp) % 10
            count[index] += 1
        for i in range(1, 10):
            count[i] += count[i - 1]
        i = n - 1
        while i >= 0:
            index = (arr[i] // exp) % 10
            output[count[index] - 1] = arr[i]
            count[index] -= 1
            i -= 1
        return output

    def bucket_sort(self, arr, bucket_size=5):
        try:
            arr = [float(x) for x in arr]
        except:
            return sorted(arr)
        if len(arr) == 0:
            return arr
        min_val, max_val = min(arr), max(arr)
        bucket_count = int((max_val - min_val) // bucket_size + 1)
        buckets = [[] for _ in range(bucket_count)]
        for num in arr:
            index = int((num - min_val) // bucket_size)
            buckets[index].append(num)
        sorted_arr = []
        for b in buckets:
            sorted_arr.extend(self.insertion_sort(b))
        return sorted_arr

# ---------- Run ----------
if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())