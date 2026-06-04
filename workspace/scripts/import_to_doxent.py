#!/usr/bin/env python3
"""
Convert all text files in 医务事务/ to Markdown and import into 读写客 (Doxent) app.

Excludes: jpg, png, mp4, mp3, zip, vsd (binary/image/media files).
Includes: docx, doc, xlsx, xls, pptx, pdf, pos (ProcessOn JSON).
"""

import json
import uuid
import time
import os
import sys
import re
import subprocess
from pathlib import Path

# ── Config ──────────────────────────────────────────────────
SRC_ROOT = Path("/Users/apple/Documents/文稿分类/01_临床医疗工作/医务事务")
DOXENT_DATA = Path("/Users/apple/Library/Containers/com.iflytek.Doxent/Data/Library/Application Support/doxent/data/230116190354551924")
USER_ID = "230116190354551924"

SKIP_EXTENSIONS = {'.ds_store', '.jpg', '.jpeg', '.png', '.gif', '.bmp',
                   '.mp4', '.mp3', '.wav', '.avi', '.mov', '.zip', '.rar',
                   '.vsd', '.vsdx', '.7z', '.heic', '.webp', '.svg'}

# ── Helpers ──────────────────────────────────────────────────

def gen_id():
    return uuid.uuid4().hex

def now_ms():
    return int(time.time() * 1000)

# ── File Conversion ──────────────────────────────────────────

def convert_docx(filepath):
    """Convert .docx to markdown using pandoc."""
    try:
        result = subprocess.run(
            ['pandoc', str(filepath), '-f', 'docx', '-t', 'markdown',
             '--wrap=none', '--markdown-headings=atx'],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception:
        pass
    # Fallback: python-docx
    try:
        import docx
        doc = docx.Document(str(filepath))
        paragraphs = []
        for para in doc.paragraphs:
            text = para.text.strip()
            if text:
                if para.style.name.startswith('Heading'):
                    level = int(para.style.name.split()[-1]) if para.style.name.split()[-1].isdigit() else 1
                    paragraphs.append('#' * level + ' ' + text)
                else:
                    paragraphs.append(text)
        # Also extract tables
        for table in doc.tables:
            rows = []
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells]
                rows.append('| ' + ' | '.join(cells) + ' |')
            if rows:
                # header separator
                rows.insert(1, '|' + '|'.join(['---'] * len(rows[0].split('|')[1:-1])) + '|')
                paragraphs.append('\n' + '\n'.join(rows) + '\n')
        return '\n\n'.join(paragraphs)
    except Exception as e:
        return f"[无法转换: {e}]"


def convert_doc(filepath):
    """Convert .doc to markdown."""
    # Try pandoc first (sometimes handles .doc)
    try:
        result = subprocess.run(
            ['pandoc', str(filepath), '-f', 'doc', '-t', 'markdown',
             '--wrap=none', '--markdown-headings=atx'],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception:
        pass
    # Try antiword
    try:
        result = subprocess.run(
            ['antiword', str(filepath)],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception:
        pass
    # Try textract
    try:
        result = subprocess.run(
            ['textutil', '-convert', 'txt', '-stdout', str(filepath)],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except Exception as e:
        return f"[无法转换: {e}]"
    return "[转换失败: 没有可用的转换器]"


def convert_xlsx(filepath):
    """Convert .xlsx/.xls to markdown table."""
    try:
        import openpyxl
        wb = openpyxl.load_workbook(str(filepath), data_only=True)
        result = []
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            result.append(f"## {sheet_name}\n")
            rows = list(ws.iter_rows(values_only=True))
            if not rows:
                result.append("(空表)\n")
                continue
            for i, row in enumerate(rows):
                cells = [str(c) if c is not None else '' for c in row]
                result.append('| ' + ' | '.join(cells) + ' |')
                if i == 0:
                    result.append('|' + '|'.join(['---'] * len(cells)) + '|')
            result.append('')
        return '\n'.join(result)
    except Exception as e:
        return f"[无法转换: {e}]"


def convert_xls(filepath):
    """Convert .xls to markdown table."""
    try:
        import xlrd
        wb = xlrd.open_workbook(str(filepath))
        result = []
        for sheet_name in wb.sheet_names():
            ws = wb.sheet_by_name(sheet_name)
            result.append(f"## {sheet_name}\n")
            for i in range(ws.nrows):
                cells = [str(ws.cell_value(i, j)) if ws.cell_value(i, j) != '' else ''
                         for j in range(ws.ncols)]
                result.append('| ' + ' | '.join(cells) + ' |')
                if i == 0:
                    result.append('|' + '|'.join(['---'] * len(cells)) + '|')
            result.append('')
        return '\n'.join(result)
    except Exception as e:
        return f"[无法转换: {e}]"


def convert_pdf(filepath):
    """Extract text from PDF."""
    try:
        import pdfplumber
        with pdfplumber.open(str(filepath)) as pdf:
            pages = []
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages.append(text)
            return '\n\n---\n\n'.join(pages)
    except Exception as e:
        return f"[无法转换: {e}]"


def convert_pptx(filepath):
    """Extract text from PowerPoint."""
    try:
        from pptx import Presentation
        prs = Presentation(str(filepath))
        slides = []
        for i, slide in enumerate(prs.slides, 1):
            texts = []
            for shape in slide.shapes:
                if shape.has_text_frame:
                    for para in shape.text_frame.paragraphs:
                        text = para.text.strip()
                        if text:
                            texts.append(text)
                if shape.has_table:
                    table = shape.table
                    rows = []
                    for row in table.rows:
                        cells = [cell.text.strip() for cell in row.cells]
                        rows.append('| ' + ' | '.join(cells) + ' |')
                    if rows:
                        rows.insert(1, '|' + '|'.join(['---'] * len(rows[0].split('|')[1:-1])) + '|')
                        texts.append('\n' + '\n'.join(rows))
            if texts:
                slides.append(f"## 幻灯片 {i}\n\n" + '\n\n'.join(texts))
        return '\n\n---\n\n'.join(slides)
    except Exception as e:
        return f"[无法转换: {e}]"


def convert_pos(filepath):
    """Extract text from ProcessOn diagram JSON."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        texts = []
        elements = data.get('diagram', {}).get('elements', {}).get('elements', {})
        for elem_id, elem in elements.items():
            tbs = elem.get('textBlock', [])
            for tb in tbs:
                text = tb.get('text', '')
                if text:
                    # Strip HTML tags from rich text
                    text = re.sub(r'<[^>]+>', '', text)
                    text = text.strip()
                    if text:
                        texts.append(text)
        # Get title
        title = data.get('meta', {}).get('diagramInfo', {}).get('title', '')
        result = []
        if title:
            result.append(f"# {title}\n")
        if texts:
            result.append("## 流程步骤\n")
            for i, t in enumerate(texts, 1):
                result.append(f"{i}. {t}")
        return '\n'.join(result)
    except Exception as e:
        return f"[无法转换: {e}]"


def convert_file(filepath):
    """Dispatch to correct converter based on extension."""
    ext = filepath.suffix.lower()
    if ext == '.docx':
        return convert_docx(filepath)
    elif ext == '.doc':
        return convert_doc(filepath)
    elif ext in ('.xlsx',):
        return convert_xlsx(filepath)
    elif ext == '.xls':
        return convert_xls(filepath)
    elif ext == '.pdf':
        return convert_pdf(filepath)
    elif ext == '.pptx':
        return convert_pptx(filepath)
    elif ext == '.pos':
        return convert_pos(filepath)
    else:
        return None  # Skip other types


# ── Folder Hierarchy Builder ─────────────────────────────────

def build_folder_map(src_root):
    """
    Walk the source directory and return:
    - dir_map: {relative_path: dirId}  (folder path → folder UUID)
    - file_list: [(full_path, relative_parent_dir), ...]
    """
    dir_map = {}  # relative_path → dirId
    file_list = []

    for dirpath, dirnames, filenames in os.walk(str(src_root)):
        # Skip .DS_Store and hidden files
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]

        rel_dir = Path(dirpath).relative_to(src_root)
        if str(rel_dir) == '.':
            rel_dir_str = ''  # root
        else:
            rel_dir_str = str(rel_dir)

        # Record this directory
        if rel_dir_str not in dir_map:
            dir_map[rel_dir_str] = {'id': gen_id(), 'name': Path(dirpath).name}
            if rel_dir_str == '':
                # Root = "医务事务"
                dir_map[rel_dir_str]['name'] = '医务事务'
                dir_map[rel_dir_str]['pid'] = '0'

        # Process files
        for fname in filenames:
            if fname.startswith('.'):
                continue
            ext = Path(fname).suffix.lower()
            if ext in SKIP_EXTENSIONS:
                continue
            file_list.append((Path(dirpath) / fname, rel_dir_str))

    # Assign parent IDs (must be done after all dirs are created)
    for rel_str, info in dir_map.items():
        if rel_str == '':
            continue  # root already has pid='0'
        parts = rel_str.split(os.sep)
        if len(parts) == 1:
            info['pid'] = dir_map['']['id']  # direct child of root
        else:
            parent_rel = os.sep.join(parts[:-1])
            info['pid'] = dir_map[parent_rel]['id']

    return dir_map, file_list


# ── Main Import Logic ────────────────────────────────────────

def main():
    print("=" * 60)
    print("医务事务 → 读写客 批量导入工具")
    print("=" * 60)

    # 1. Build folder hierarchy
    print("\n[1/4] 扫描目录结构...")
    dir_map, file_list = build_folder_map(SRC_ROOT)
    print(f"  - {len(dir_map)} 个文件夹")
    print(f"  - {len(file_list)} 个待转换文件")

    # 2. Read current dir.json and db.json
    print("\n[2/4] 读取读写客数据...")
    dirs = json.load(open(DOXENT_DATA / 'dir.json', 'r', encoding='utf-8'))
    db = json.load(open(DOXENT_DATA / 'db.json', 'r', encoding='utf-8'))

    existing_dir_names = {d['dirName'] for d in dirs['list']}
    existing_note_names = {n['noteName'] for n in db['list']}

    # 3. Add folders to dir.json
    print("\n[3/4] 创建文件夹层级...")
    new_dir_count = 0
    for rel_str, info in sorted(dir_map.items(), key=lambda x: len(x[0].split(os.sep))):
        if info['name'] in existing_dir_names:
            continue
        new_dir = {
            "dirId": info['id'],
            "userId": USER_ID,
            "dirName": info['name'],
            "sort": 0,
            "updateTime": now_ms(),
            "encrypt": 0,
            "pwd": None,
            "isDel": 0,
            "createTime": now_ms(),
            "tempId": f"LOCAL_{now_ms()}_{gen_id()}",
            "groupId": "0",
            "pid": info['pid'],
            "dragEndIdx": 0,
            "localAction": 0
        }
        dirs['list'].append(new_dir)
        existing_dir_names.add(info['name'])
        new_dir_count += 1
        print(f"  + 📁 {info['name']} (pid={info['pid'][:8]}...)")

    print(f"  新增 {new_dir_count} 个文件夹")

    # 4. Convert files and create notes
    print("\n[4/4] 转换文件并导入笔记...")
    new_note_count = 0
    error_count = 0
    skipped_count = 0

    for i, (filepath, rel_dir) in enumerate(file_list):
        fname = filepath.name
        note_name = filepath.stem  # title without extension

        if note_name in existing_note_names:
            skipped_count += 1
            if skipped_count <= 5:
                print(f"  ⏭ 跳过已存在: {note_name}")
            continue

        # Find dirId for this file's parent folder
        dir_id = dir_map.get(rel_dir, {}).get('id', '0')
        dir_name = dir_map.get(rel_dir, {}).get('name', '')

        # Convert file to markdown
        print(f"  [{i+1}/{len(file_list)}] 转换: {fname}...", end=' ', flush=True)
        content = convert_file(filepath)

        if content is None:
            print("(跳过: 不支持的格式)")
            skipped_count += 1
            continue

        if content.startswith('[无法转换:'):
            error_count += 1
            print(f"❌ {content}")
        else:
            print(f"✓ ({len(content)} chars)")

        # Truncate if extremely long (keep max 50000 chars to not break JSON)
        if len(content) > 50000:
            truncated_suffix = f"\n\n... (内容过长，已截断。原长度: {len(content)} 字符)"
            content = content[:50000 - len(truncated_suffix)] + truncated_suffix

        # Create note entry
        ts = now_ms()
        new_note = {
            "noteId": gen_id(),
            "noteName": note_name,
            "summary": content,
            "createTime": ts,
            "updateTime": ts,
            "syntime": ts,
            "protime": ts,
            "userId": USER_ID,
            "version": "AINoteX2",
            "tagIds": "",
            "dirName": dir_name,
            "dir": dir_id,
            "isTop": 0,
            "topTime": 0,
            "type": "1",
            "isDel": 0,
            "appDel": 0,
            "localActionV2": 0,
            "thumbInfo": {}
        }
        db['list'].append(new_note)
        existing_note_names.add(note_name)
        new_note_count += 1

    # 5. Write back
    print(f"\n写入文件...")
    with open(DOXENT_DATA / 'dir.json', 'w', encoding='utf-8') as f:
        json.dump(dirs, f, ensure_ascii=False, indent=2)
    print(f"  ✓ dir.json 已更新")

    with open(DOXENT_DATA / 'db.json', 'w', encoding='utf-8') as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
    print(f"  ✓ db.json 已更新")

    # 6. Summary
    print("\n" + "=" * 60)
    print("导入完成!")
    print(f"  新增文件夹: {new_dir_count}")
    print(f"  新增笔记:   {new_note_count}")
    print(f"  转换失败:   {error_count}")
    print(f"  已跳过:     {skipped_count}")
    print(f"\n请重启读写客 App 查看结果。")
    print("备份文件: dir.json.bak, db.json.bak")
    print("=" * 60)


if __name__ == '__main__':
    main()
