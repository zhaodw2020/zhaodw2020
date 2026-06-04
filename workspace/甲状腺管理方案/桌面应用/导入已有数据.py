#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从现有Excel数据导入到甲状腺结节管理系统"""
import json, os, openpyxl
from datetime import datetime, timedelta

XLSX_DIR = "/Users/apple/Documents/文稿分类/01_临床医疗工作/01_甲状腺乳腺专科/体检专项"
OUTPUT = os.path.join(os.path.dirname(__file__), "可导入数据.json")

# Latest xlsx files with most complete data
FILES = [
    "甲状腺结节专科门诊结果汇总（更新至5.21）.xlsx",
    "甲状腺结节专科门诊结果汇总（更新至5.14）.xlsx",
    "副本甲状腺结节诊断汇总5.21(1).xlsx",
]

records = []
seen_ids = set()

for fname in FILES:
    fpath = os.path.join(XLSX_DIR, fname)
    if not os.path.exists(fpath):
        print(f"⚠ Skipping: {fname} (not found)")
        continue
    try:
        wb = openpyxl.load_workbook(fpath, data_only=True)
        ws = wb.active
    except:
        print(f"⚠ Skipping: {fname} (cannot open)")
        continue
    
    # Read headers
    headers = []
    for col in range(1, ws.max_column + 1):
        h = ws.cell(row=1, column=col).value
        headers.append(str(h).strip() if h else f"col{col}")
    
    for row in range(2, ws.max_row + 1):
        cells = {}
        for col in range(1, ws.max_column + 1):
            val = ws.cell(row=row, column=col).value
            cells[headers[col-1]] = val
        
        name = str(cells.get("姓名", "") or "").replace("　", "").strip()
        if not name or len(name) < 2:
            continue
        
        idcard = str(cells.get("身份证号码", "") or "").strip()
        dedup_key = f"{name}|{idcard or name}"
        if dedup_key in seen_ids:
            continue
        seen_ids.add(dedup_key)
        
        # Parse date
        date_val = cells.get("日期")
        if isinstance(date_val, datetime):
            visit_date = date_val.strftime("%Y-%m-%d")
        else:
            visit_date = str(date_val or "")
        
        # Parse age from ID or use existing
        age = cells.get("年龄")
        if age:
            try: age = int(age)
            except: age = 0
        elif idcard and len(idcard) == 18:
            try:
                by = int(idcard[6:10])
                age = datetime.now().year - by
            except: age = 0
        else:
            age = 0
        
        record = {
            "id": f"p_import_{len(records)}",
            "name": name,
            "gender": str(cells.get("性别", "") or ""),
            "age": age,
            "idcard": idcard,
            "phone": "",
            "chief_complaint": "",
            "present_illness": "",
            "past_history": "",
            "physical_exam": "",
            "us_description": "",
            "us_diagnosis": str(cells.get("结论", "") or ""),
            "clinical_diagnosis": str(cells.get("诊断", "") or ""),
            "treatment_plan": str(cells.get("处理意见", "") or ""),
            "followup": "",
            "assistant": "",
            "doctor": "",
            "createdAt": f"{visit_date}T00:00:00.000Z" if visit_date else datetime.now().isoformat(),
            "updatedAt": datetime.now().isoformat()
        }
        records.append(record)

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"✅ 已导出 {len(records)} 条记录到:")
print(f"   {OUTPUT}")
print(f"\n使用方法:")
print(f"   1. 用浏览器打开 甲状腺结节管理.html")
print(f"   2. 点击右上角「导入数据」")
print(f"   3. 将 可导入数据.json 的全部内容粘贴到文本框")
print(f"   4. 点击「导入」")
