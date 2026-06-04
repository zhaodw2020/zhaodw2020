import sys
import os
import sqlite3
from datetime import datetime, timedelta
import pandas as pd

from PyQt6.QtWidgets import (
    QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QLineEdit, QLabel, QComboBox, QSpinBox, QTextEdit, 
    QPushButton, QListWidget, QListWidgetItem, QGroupBox, QCheckBox, 
    QDateEdit, QFileDialog, QMessageBox, QSplitter, QTabWidget, QTableWidget, QTableWidgetItem
)
from PyQt6.QtCore import Qt, QDate

DB_NAME = "thyroid_system.db"

class ThyroidManagerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("甲状腺结节管理系统 v1.0")
        self.resize(1280, 800)
        self.init_database()
        self.init_ui()
        self.load_patient_list()
        self.refresh_dashboard()

    # ==================== 1. 数据库初始化 ====================
    def init_database(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS patient_records (
            serial_number TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            gender TEXT,
            age INTEGER,
            id_card TEXT UNIQUE,
            phone TEXT,
            chief_complaint TEXT,
            history_present_illness TEXT,
            past_history TEXT,
            neck_examination TEXT,
            ultrasound_description TEXT,
            ultrasound_diagnosis TEXT,
            clinical_diagnosis TEXT,
            treatment_suggestion TEXT,
            follow_up_date TEXT,
            medical_assistant TEXT,
            main_doctor TEXT
        );
        """)
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_id_card ON patient_records(id_card);")
        conn.commit()
        conn.close()

    # ==================== 2. 界面构建 ====================
    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)

        # 使用 QSplitter 实现可左右拖动的双栏布局
        splitter = QSplitter(Qt.Orientation.Horizontal)
        main_layout.addWidget(splitter)

        # ---------------- 左侧栏：看板、搜索与列表 ----------------
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)

        # A. 随访看板 (新增加功能)
        dashboard_box = QGroupBox("📅 随访待办看板")
        dash_layout = QGridLayout(dashboard_box)
        self.lbl_today_count = QLabel("今日需随访: 0 人")
        self.lbl_week_count = QLabel("下周需随访: 0 人")
        self.btn_view_today = QPushButton("查看今日")
        self.btn_view_week = QPushButton("查看下周")
        dash_layout.addWidget(self.lbl_today_count, 0, 0)
        dash_layout.addWidget(self.btn_view_today, 0, 1)
        dash_layout.addWidget(self.lbl_week_count, 1, 0)
        dash_layout.addWidget(self.btn_view_week, 1, 1)
        left_layout.addWidget(dashboard_box)

        # B. 搜索与工具栏
        tools_layout = QHBoxLayout()
        self.txt_search = QLineEdit()
        self.txt_search.setPlaceholderText("输入姓名/手机号/流水号检索...")
        self.txt_search.textChanged.connect(self.load_patient_list)
        tools_layout.addWidget(self.txt_search)
        
        self.btn_new = QPushButton("新建档案")
        self.btn_new.clicked.connect(self.clear_form_for_new)
        tools_layout.addWidget(self.btn_new)
        left_layout.addLayout(tools_layout)

        # C. 列表显示
        self.list_patients = QListWidget()
        self.list_patients.itemClicked.connect(self.on_patient_selected)
        left_layout.addWidget(self.list_patients)

        # D. 导入导出工具组
        excel_layout = QHBoxLayout()
        self.btn_import = QPushButton("导入 Excel 模板")
        self.btn_import.clicked.connect(self.import_excel)
        self.combo_export = QComboBox()
        self.combo_export.addItems(["导出全部数据", "导出今日随访", "导出下周随访"])
        self.btn_export = QPushButton("确认导出")
        self.btn_export.clicked.connect(self.export_excel)
        excel_layout.addWidget(self.btn_import)
        excel_layout.addWidget(self.combo_export)
        excel_layout.addWidget(self.btn_export)
        left_layout.addLayout(excel_layout)

        splitter.addWidget(left_widget)

        # ---------------- 右侧栏：详情表单与B超模板 ----------------
        right_tab = QTabWidget()
        
        # 表单页
        form_scroll = QWidget()
        form_layout = QVBoxLayout(form_scroll)
        
        # 1. 基本信息
        bg_box = QGroupBox("一、基本信息")
        bg_layout = QGridLayout(bg_box)
        
        self.fields = {
            "serial_number": QLineEdit(), "name": QLineEdit(), "id_card": QLineEdit(),
            "gender": QComboBox(), "age": QSpinBox(), "phone": QLineEdit(),
            "chief_complaint": QTextEdit(), "history_present_illness": QTextEdit(),
            "past_history": QTextEdit(), "neck_examination": QTextEdit(),
            "ultrasound_description": QTextEdit(), "ultrasound_diagnosis": QTextEdit(),
            "clinical_diagnosis": QTextEdit(), "treatment_suggestion": QTextEdit(),
            "follow_up_date": QDateEdit(), "medical_assistant": QLineEdit(), "main_doctor": QLineEdit()
        }
        
        self.fields["serial_number"].setReadOnly(True)
        self.fields["serial_number"].setPlaceholderText("系统自动生成")
        self.fields["gender"].addItems(["女", "男"])
        self.fields["age"].setRange(0, 120)
        self.fields["id_card"].setMaxLength(18)
        self.fields["id_card"].textChanged.connect(self.auto_fill_by_id)
        self.fields["follow_up_date"].setCalendarPopup(True)
        self.fields["follow_up_date"].setDate(QDate.currentDate().addDays(90)) # 默认3个月后

        bg_layout.addWidget(QLabel("流水号:"), 0, 0)
        bg_layout.addWidget(self.fields["serial_number"], 0, 1)
        bg_layout.addWidget(QLabel("身份证号:"), 0, 2)
        bg_layout.addWidget(self.fields["id_card"], 0, 3)
        bg_layout.addWidget(QLabel("姓名:"), 1, 0)
        bg_layout.addWidget(self.fields["name"], 1, 1)
        bg_layout.addWidget(QLabel("手机号:"), 1, 2)
        bg_layout.addWidget(self.fields["phone"], 1, 3)
        bg_layout.addWidget(QLabel("性别:"), 2, 0)
        bg_layout.addWidget(self.fields["gender"], 2, 1)
        bg_layout.addWidget(QLabel("年龄:"), 2, 2)
        bg_layout.addWidget(self.fields["age"], 2, 3)
        form_layout.addWidget(bg_box)

        # 2. 病史与体检情况
        med_box = QGroupBox("二、病理与体检")
        med_layout = QGridLayout(med_box)
        for i, key in enumerate(["chief_complaint", "history_present_illness", "past_history", "neck_examination"]):
            self.fields[key].setMaximumHeight(60)
            med_layout.addWidget(QLabel(["主诉:", "现病史:", "主要既往史:", "体检颈部情况:"][i]), i, 0)
            med_layout.addWidget(self.fields[key], i, 1)
        form_layout.addWidget(med_box)

        # 3. 超声与诊断结论
        us_box = QGroupBox("三、超声影像与诊疗诊断")
        us_layout = QGridLayout(us_box)
        for i, key in enumerate(["ultrasound_description", "ultrasound_diagnosis", "clinical_diagnosis", "treatment_suggestion"]):
            self.fields[key].setMaximumHeight(70)
            us_layout.addWidget(QLabel(["B超描述:", "B超诊断:", "临床诊断:", "诊治建议:"][i]), i, 0)
            us_layout.addWidget(self.fields[key], i, 1)
        form_layout.addWidget(us_box)

        # 4. 管理权限与随访
        mgt_box = QGroupBox("四、跟进管理")
        mgt_layout = QGridLayout(mgt_box)
        mgt_layout.addWidget(QLabel("随访时间:"), 0, 0)
        mgt_layout.addWidget(self.fields["follow_up_date"], 0, 1)
        mgt_layout.addWidget(QLabel("主管医助:"), 0, 2)
        mgt_layout.addWidget(self.fields["medical_assistant"], 0, 3)
        mgt_layout.addWidget(QLabel("主管医生:"), 0, 4)
        mgt_layout.addWidget(self.fields["main_doctor"], 0, 5)
        form_layout.addWidget(mgt_box)

        # 保存按钮
        self.btn_save = QPushButton("💾 保存当前档案")
        self.btn_save.setStyleSheet("font-size: 16px; font-weight: bold; height: 40px; background-color: #2ecc71; color: white;")
        self.btn_save.clicked.connect(self.save_patient_data)
        form_layout.addWidget(self.btn_save)

        right_tab.addTab(form_scroll, "📄 客户综合档案详情")

        # B超快捷模板页 (新增加平铺复选框设计)
        self.us_tmpl_widget = QWidget()
        tmpl_layout = QVBoxLayout(self.us_tmpl_widget)
        self.setup_ultrasound_template(tmpl_layout)
        right_tab.addTab(self.us_tmpl_widget)

        splitter.addWidget(right_tab)
        splitter.setSizes([350, 930])

        # 绑定看板点击动作
        self.btn_view_today.clicked.connect(lambda: self.filter_by_dashboard("today"))
        self.btn_view_week.clicked.connect(lambda: self.filter_by_dashboard("week"))

    # ==================== 3. B超全平铺快捷打分组件逻辑 ====================
    def setup_ultrasound_template(self, layout):
        groups_data = {
            "1. 结构 (单选)": [("囊性/部分囊性", 0, "struct"), ("海绵状", 0, "struct"), ("混合性", 1, "struct"), ("实性", 2, "struct")],
            "2. 回声 (单选)": [("无回声", 0, "echo"), ("高回声", 1, "echo"), ("等回声", 1, "echo"), ("低回声", 2, "echo"), ("极低回声", 3, "echo")],
            "3. 形态 (单选)": [("高度<宽度 (纵横比<1)", 0, "shape"), ("高度>宽度 (纵横比≥1)", 3, "shape")],
            "4. 边缘 (单选)": [("光整", 0, "margin"), ("不分明", 0, "margin"), ("分叶/不规则", 2, "margin"), ("甲状腺外侵犯", 3, "margin")],
            "5. 强回声 (可多选)": [("无强回声", 0, "calc"), ("大彗尾征", 0, "calc"), ("粗大钙化", 1, "calc"), ("边缘钙化", 2, "calc"), ("微钙化", 3, "calc")]
        }
        self.template_checkboxes = {}
        for group_name, items in groups_data.items():
            box = QGroupBox(group_name)
            hbox = QHBoxLayout(box)
            for text, score, g_key in items:
                cb = QCheckBox(text)
                cb.setProperty("score", score)
                cb.setProperty("g_key", g_key)
                cb.stateChanged.connect(self.on_template_changed)
                hbox.addWidget(cb)
                if g_key not in self.template_checkboxes:
                    self.template_checkboxes[g_key] = []
                self.template_checkboxes[g_key].append(cb)
            layout.addWidget(box)
            
