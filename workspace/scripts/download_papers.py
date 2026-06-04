import requests
import os
from urllib.parse import quote

# 配置下载目录（桌面）
download_dir = os.path.expanduser("~/Desktop/Research_Papers")
os.makedirs(download_dir, exist_ok=True)

# 论文链接列表（把你的论文链接填在这里）
paper_urls = [
    # 示例："https://arxiv.org/pdf/2301.xxxx.pdf",
    # 示例："https://pubmed.ncbi.nlm.nih.gov/xxxx/",
    # 在这里粘贴你汇总文档里的链接
]

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
}

def download_pdf(url, filename):
    try:
        print(f"正在下载: {filename}")
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        
        # 保存文件
        filepath = os.path.join(download_dir, filename)
        with open(filepath, "wb") as f:
            f.write(resp.content)
        print(f"✅ 下载完成: {filepath}")
    except Exception as e:
        print(f"❌ 下载失败: {url}, 错误: {str(e)}")

# 批量下载
for idx, url in enumerate(paper_urls):
    filename = f"paper_{idx+1}.pdf"
    download_pdf(url, filename)