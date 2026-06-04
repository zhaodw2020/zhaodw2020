#!/usr/bin/env python3
"""
重复文件查找与清理工具
按文件内容哈希检测重复文件
"""

import os
import hashlib
from pathlib import Path
from collections import defaultdict
from datetime import datetime

DESKTOP = Path.home() / "Desktop"

def calculate_hash(file_path, chunk_size=8192):
    """计算文件MD5哈希"""
    md5 = hashlib.md5()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                md5.update(chunk)
        return md5.hexdigest()
    except Exception:
        return None

def find_duplicates(directories, min_size=1024):
    """查找重复文件"""
    print(f"\n{'='*60}")
    print(f"🔍 在以下目录扫描重复文件:")
    for d in directories:
        print(f"   📁 {d}")
    print(f"{'='*60}\n")
    
    # 按大小和哈希分组
    hash_map = defaultdict(list)
    file_count = 0
    
    for directory in directories:
        if not directory.exists():
            continue
        
        for file_path in directory.rglob('*'):
            if file_path.is_file() and file_path.stat().st_size >= min_size:
                file_hash = calculate_hash(file_path)
                if file_hash:
                    hash_map[file_hash].append(file_path)
                    file_count += 1
    
    print(f"📊 共扫描 {file_count} 个文件\n")
    
    # 筛选出有重复的组
    duplicates = {k: v for k, v in hash_map.items() if len(v) > 1}
    
    return duplicates

def display_duplicates(duplicates):
    """显示重复文件"""
    if not duplicates:
        print("✅ 未发现重复文件！")
        return []
    
    print(f"⚠️  发现 {len(duplicates)} 组重复文件\n")
    
    total_saved = 0
    display_list = []
    
    for i, (hash_val, files) in enumerate(duplicates.items(), 1):
        print(f"{'─'*60}")
        print(f"📦 重复组 {i} (共 {len(files)} 个相同文件)")
        print(f"{'─'*60}")
        
        # 按修改时间排序，最新的排在前面
        files_sorted = sorted(files, key=lambda x: x.stat().st_mtime, reverse=True)
        
        for j, f in enumerate(files_sorted):
            size = f.stat().st_size
            mtime = datetime.fromtimestamp(f.stat().st_mtime).strftime('%Y-%m-%d %H:%M')
            prefix = "✅ 保留" if j == 0 else f"🗑️ 删除"
            print(f"   {prefix}: {f.name}")
            print(f"          📍 {f.parent.name}/")
            print(f"          📏 {size/1024:.1f} KB | 🕐 {mtime}")
            
            if j > 0:
                total_saved += size
                display_list.append({
                    'file': f,
                    'hash': hash_val,
                    'size': size
                })
        
        print()
    
    print(f"{'='*60}")
    print(f"💾 如删除重复文件，可节省: {total_saved/1024/1024:.2f} MB")
    print(f"📋 共 {len(display_list)} 个文件待删除")
    print(f"{'='*60}")
    
    return display_list

def cleanup_duplicates(files_to_delete, dry_run=True):
    """清理重复文件"""
    if not files_to_delete:
        return
    
    if dry_run:
        print("\n🔍 预览模式 - 以下文件将被删除:")
        for item in files_to_delete:
            print(f"  🗑️ {item['file']}")
        print(f"\n💡 运行 'python3 cleanup_duplicates.py --execute' 执行删除")
    else:
        print(f"\n🗑️ 开始删除 {len(files_to_delete)} 个重复文件...\n")
        deleted = 0
        for item in files_to_delete:
            try:
                item['file'].unlink()
                print(f"  ✅ 已删除: {item['file'].name}")
                deleted += 1
            except Exception as e:
                print(f"  ❌ 删除失败: {item['file'].name} - {e}")
        
        print(f"\n✨ 完成！已删除 {deleted} 个重复文件")

def main():
    import sys
    
    # 扫描目录（排除大文件夹和系统文件夹）
    scan_dirs = [
        DESKTOP / "📋_甲状腺专题",
        DESKTOP / "📝_论文与学术",
        DESKTOP / "🏥_项目申报",
        DESKTOP / "🩺_体检服务",
        DESKTOP / "📊_会议与培训",
        DESKTOP / "👤_个人资料",
        DESKTOP / "📄_行政办公",
        DESKTOP / "🌸_生活休闲",
        DESKTOP / "🔧_工具脚本",
        DESKTOP / "📁_待整理",
        DESKTOP / "01-医疗工作",
        DESKTOP / "02-科研学术",
        DESKTOP / "03-项目管理",
        DESKTOP / "04-体检健康",
        DESKTOP / "05-行政管理",
        DESKTOP / "06-个人资料",
        DESKTOP / "07-归档文件",
        DESKTOP / "老年甲状腺-2026年省市级申报申报书-玄合元门诊部",
    ]
    
    # 只扫描存在的目录
    scan_dirs = [d for d in scan_dirs if d.exists()]
    
    # 查找重复
    duplicates = find_duplicates(scan_dirs)
    files_to_delete = display_duplicates(duplicates)
    
    # 执行删除（如果有 --execute 参数）
    if "--execute" in sys.argv:
        cleanup_duplicates(files_to_delete, dry_run=False)
    else:
        cleanup_duplicates(files_to_delete, dry_run=True)

if __name__ == "__main__":
    main()
