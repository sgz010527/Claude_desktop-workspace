import sys
import os
import re
import csv

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
    QFileDialog, QMessageBox, QAbstractItemView, QMenu
)
from PyQt5.QtCore import Qt, QMimeData
from PyQt5.QtGui import QDragEnterEvent, QDropEvent, QFont


def extract_castep_info(filepath: str):
    """Extract key info from a .castep file.

    Returns dict with: filename, final_enthalpy_raw, final_energy_raw, cycles, converged
    or None if the file is not a valid CASTEP output.
    """
    result = {
        "filename": os.path.basename(filepath),
        "final_enthalpy_raw": None,
        "final_energy_raw": None,
        "cycles": None,
        "converged": None,
    }

    # Patterns
    re_energy = re.compile(r"Final energy, E\s*=\s*([-\d.]+)\s*eV")
    re_iter = re.compile(r"(?:TPSD|BFGS):\s*finished iteration\s+(\d+)\s+with enthalpy=\s*([-\d.E+]+)\s*eV")
    re_converged = re.compile(r"(?:TPSD|BFGS):\s*Geometry optimization completed successfully")
    re_failed = re.compile(r"(?:TPSD|BFGS):\s*WARNING\s*-\s*Geometry optimization failed to converge")

    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except Exception as e:
        return {**result, "error": str(e)}

    # --- Final Enthalpy & Cycles (last match, preserve raw string) ---
    matches = list(re_iter.finditer(content))
    if matches:
        last = matches[-1]
        result["cycles"] = int(last.group(1))
        result["final_enthalpy_raw"] = last.group(2)

    # --- Final Energy (last match, preserve raw string) ---
    energy_matches = list(re_energy.finditer(content))
    if energy_matches:
        result["final_energy_raw"] = energy_matches[-1].group(1)

    # --- Convergence ---
    if re_converged.search(content):
        result["converged"] = "是"
    elif re_failed.search(content):
        result["converged"] = "否 (未收敛)"
    else:
        # Check for incomplete/error termination
        if re.search(r"Error termination|Termination error", content, re.IGNORECASE):
            result["converged"] = "否 (错误终止)"
        else:
            result["converged"] = "?"  # possibly still running or crashed

    return result


def format_energy(val):
    """Return raw string from file unchanged."""
    if val is None:
        return "N/A"
    return val


class DropArea(QLabel):
    """A label that accepts drag-and-drop of .castep files."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.setAlignment(Qt.AlignCenter)
        self.setText("将 .castep 文件或文件夹拖拽到此处\n或点击下方按钮选择总文件夹")
        self.setStyleSheet("""
            QLabel {
                border: 2px dashed #aaa;
                border-radius: 8px;
                padding: 30px;
                font-size: 14px;
                color: #666;
                background: #f9f9f9;
            }
            QLabel:hover {
                border-color: #4a9eff;
                color: #4a9eff;
                background: #f0f6ff;
            }
        """)
        self._file_paths = []

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.setStyleSheet("""
                QLabel {
                    border: 2px dashed #4a9eff;
                    border-radius: 8px;
                    padding: 30px;
                    font-size: 14px;
                    color: #4a9eff;
                    background: #e8f0ff;
                }
            """)

    def dragLeaveEvent(self, event):
        self._reset_style()

    def dropEvent(self, event: QDropEvent):
        self._reset_style()
        castep_files = []
        folders = []
        for url in event.mimeData().urls():
            path = url.toLocalFile()
            if os.path.isdir(path):
                folders.append(path)
            elif path.lower().endswith(".castep"):
                castep_files.append(path)

        all_paths = list(castep_files)
        for folder in folders:
            for root, dirs, files in os.walk(folder):
                for f in files:
                    if f.lower().endswith(".castep"):
                        all_paths.append(os.path.join(root, f))

        if all_paths:
            self.setText(f"已接收 {len(all_paths)} 个 .castep 文件\n可继续拖拽或点击按钮添加更多")
            self.parent().parent().process_files(all_paths)
        else:
            QMessageBox.information(self, "提示", "未检测到 .castep 文件")

    def _reset_style(self):
        self.setStyleSheet("""
            QLabel {
                border: 2px dashed #aaa;
                border-radius: 8px;
                padding: 30px;
                font-size: 14px;
                color: #666;
                background: #f9f9f9;
            }
            QLabel:hover {
                border-color: #4a9eff;
                color: #4a9eff;
                background: #f0f6ff;
            }
        """)


class CastepExtractor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CASTEP 数据提取工具")
        self.setMinimumSize(900, 500)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Drop area
        self.drop_area = DropArea(self)
        layout.addWidget(self.drop_area)

        # Buttons
        btn_layout = QHBoxLayout()
        self.btn_folder = QPushButton("📁 选择总文件夹")
        self.btn_folder.clicked.connect(self.select_folder)
        self.btn_export = QPushButton("💾 导出 CSV")
        self.btn_export.clicked.connect(self.export_csv)
        self.btn_clear = QPushButton("🗑 清空")
        self.btn_clear.clicked.connect(self.clear_table)
        self.btn_clear.setStyleSheet("color: #d32f2f;")

        btn_layout.addWidget(self.btn_folder)
        btn_layout.addWidget(self.btn_export)
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_clear)
        layout.addLayout(btn_layout)

        # Status label
        self.status_label = QLabel("就绪")
        self.status_label.setStyleSheet("color: #888; font-size: 12px;")
        layout.addWidget(self.status_label)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "子文件夹", "文件名", "Final Enthalpy (eV)", "最后一步 Final Energy (eV)",
            "循环步数", "是否收敛"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.setSelectionBehavior(QAbstractItemView.SelectItems)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self.table_context_menu)
        self.table.cellDoubleClicked.connect(self.copy_cell)
        # Default column widths
        self.table.setColumnWidth(0, 220)
        self.table.setColumnWidth(1, 220)
        self.table.setColumnWidth(2, 200)
        self.table.setColumnWidth(3, 220)
        self.table.setColumnWidth(4, 100)
        layout.addWidget(self.table)

        # Store raw data for export
        self._data = []

    def process_files(self, paths):
        new_count = 0
        error_count = 0
        for path in paths:
            if path in self._seen_paths:
                continue
            self._seen_paths.add(path)
            info = extract_castep_info(path)
            info["_path"] = path
            # Determine subfolder: use parent folder name relative to common root
            parent = os.path.basename(os.path.dirname(path))
            info["subfolder"] = parent

            row = self.table.rowCount()
            self.table.insertRow(row)

            if "error" in info:
                self.table.setItem(row, 1, QTableWidgetItem(info["filename"]))
                self.table.setItem(row, 2, QTableWidgetItem(f"读取错误: {info['error']}"))
                error_count += 1
            else:
                self.table.setItem(row, 0, QTableWidgetItem(info.get("subfolder", "")))
                self.table.setItem(row, 1, QTableWidgetItem(info["filename"]))
                self.table.setItem(row, 2, QTableWidgetItem(format_energy(info["final_enthalpy_raw"])))
                self.table.setItem(row, 3, QTableWidgetItem(format_energy(info["final_energy_raw"])))
                self.table.setItem(row, 4, QTableWidgetItem(str(info["cycles"]) if info["cycles"] is not None else "N/A"))
                self.table.setItem(row, 5, QTableWidgetItem(info["converged"]))
                new_count += 1

            self._data.append(info)

        # Adjust row heights
        for i in range(self.table.rowCount()):
            self.table.setRowHeight(i, 28)

        msg = f"已处理 {len(paths)} 个文件"
        if new_count > 0:
            msg += f"，新增 {new_count} 条记录"
        if error_count > 0:
            msg += f"，{error_count} 个文件读取失败"
        self.status_label.setText(msg)

    def select_folder(self):
        folder = QFileDialog.getExistingDirectory(
            self, "选择包含 .castep 文件的总文件夹", ""
        )
        if not folder:
            return

        paths = []
        for root, dirs, files in os.walk(folder):
            for f in files:
                if f.lower().endswith(".castep"):
                    paths.append(os.path.join(root, f))

        if not paths:
            QMessageBox.information(self, "提示", f"所选文件夹下未找到 .castep 文件:\n{folder}")
            return

        # Sort by numeric prefix of parent folder name
        def sort_key(p):
            parent = os.path.basename(os.path.dirname(p))
            m = re.match(r"(\d+)", parent)
            return (int(m.group(1)) if m else 999, parent)
        paths.sort(key=sort_key)

        self.drop_area.setText(f"总文件夹: {folder}\n找到 {len(paths)} 个 .castep 文件")
        self.status_label.setText(f"正在提取 {len(paths)} 个文件...")
        self.process_files(paths)

    def export_csv(self):
        if self.table.rowCount() == 0:
            QMessageBox.information(self, "提示", "表格为空，无数据可导出")
            return

        path, _ = QFileDialog.getSaveFileName(
            self, "导出 CSV", "castep_data.csv",
            "CSV 文件 (*.csv);;所有文件 (*)"
        )
        if not path:
            return

        try:
            with open(path, "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["子文件夹", "文件名", "Final Enthalpy (eV)", "最后一步 Final Energy (eV)",
                                 "循环步数", "是否收敛"])
                for info in self._data:
                    if "error" in info:
                        writer.writerow([info.get("subfolder", ""), info["filename"], "读取错误", "", "", ""])
                    else:
                        writer.writerow([
                            info.get("subfolder", ""),
                            info["filename"],
                            format_energy(info["final_enthalpy_raw"]),
                            format_energy(info["final_energy_raw"]),
                            info["cycles"] if info["cycles"] is not None else "",
                            info["converged"],
                        ])
            QMessageBox.information(self, "导出成功", f"数据已导出到:\n{path}")
        except Exception as e:
            QMessageBox.critical(self, "导出失败", f"写入 CSV 失败:\n{str(e)}")

    def table_context_menu(self, pos):
        """Show right-click context menu for table rows."""
        row = self.table.rowAt(pos.y())
        if row < 0:
            return
        menu = QMenu(self)
        delete_action = menu.addAction("🗑 删除此行")
        action = menu.exec_(self.table.viewport().mapToGlobal(pos))
        if action == delete_action:
            # Remove from _data
            if row < len(self._data):
                path = self._data[row].get("_path")
                if path and path in self._seen_paths:
                    self._seen_paths.remove(path)
                del self._data[row]
            self.table.removeRow(row)
            self.status_label.setText(f"已删除第 {row + 1} 行")

    def copy_cell(self, row, col):
        """Copy cell content to clipboard on double-click."""
        item = self.table.item(row, col)
        if item and item.text():
            clipboard = QApplication.clipboard()
            clipboard.setText(item.text())
            self.status_label.setText(f"已复制: {item.text()[:50]}")

    def clear_table(self):
        self.table.setRowCount(0)
        self._data = []
        self._seen_paths.clear()
        self.drop_area.setText("将 .castep 文件拖拽到此处\n或点击下方按钮选择文件")
        self.status_label.setText("已清空")


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    font = QFont("Microsoft YaHei UI", 9)
    app.setFont(font)

    window = CastepExtractor()
    window._seen_paths = set()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()