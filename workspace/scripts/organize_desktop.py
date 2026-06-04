import os
import shutil
from pathlib import Path

def organize_desktop():
    # 1. 获取桌面路径 (自动识别 Windows 或 macOS/Linux)
    desktop_path = Path.home() / "Desktop"
    
    # 2. 定义分类规则 (文件夹名: [后缀名列表])
    file_types = {
        "文档": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv"],
        "图片": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
        "视频": [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
        "音频": [".mp3", ".wav","]", ".flac", ".m4a"],
        "压缩包": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "安装包/程序": [".exe", ".msi", ".dmg", ".pkg"],
    }

    print(f"正在开始整理桌面: {desktop_path}")

    # 3. 开始遍历桌面文件
    try:
        for item in os.listdir(desktop_path):
            item_path = desktop_path / item

            # 只处理文件，跳过文件夹和脚本本身
            if item_path.is_file() and item != "organize_desktop.py":
                suffix = item_path.suffix.lower()
                moved = False

                # 检查文件属于哪个分类
                for folder_name, extensions in file_types.items():
                    if suffix in extensions:
                        # 创建目标文件夹
                        target_folder = desktop_path / folder_name
                        target_folder.mkdir(exist_ok=True)

                        # 防止同名文件冲突
                        destination = target_folder / item
                        if destination.exists():
                            # 如果文件名已存在，添加序号后缀
                            count = 1
                            while destination.exists():
                                destination = target_folder / f"{item_path.stem}_{count}{item_path.suffix}"
                                count += 1

                        # 执行移动操作
                        shutil.move(str(item_path), str(destination))
                        print(f"已移动: {item} -> {folder_name}/")
                        moved = True
                        break
                
                if not moved:
                    # 如果是不在定义范围内的文件，可以移动到“其他”文件夹
                    other_folder = desktop_path / "其他文件"
                    other_folder.mkdir(exist_ok=True)
                    shutil.move(str(item_path), str(other_folder / item))
                    print(f"已移动: {item} -> 其他文件/")

        print("\n✨ 桌面整理完成！")

    except Exception as e:
        print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    organize_desktop()
