#!/bin/bash
# 一键创建 3 个 GitHub 仓库并推送
# 使用方法: bash push-repos.sh

set -e

echo "=== 创建仓库 & 推送 ==="

# --- tetris ---
echo ""
echo "[1/3] tetris"
cd /tmp/claude/tetris
git branch -m main
gh repo create zhaodw2020/tetris --public --description "俄罗斯方块网页版 - Canvas渲染经典游戏" --source=. --remote=origin --push 2>/dev/null || {
  echo "  仓库可能已存在，直接推送..."
  git remote add origin https://github.com/zhaodw2020/tetris.git 2>/dev/null || true
  git push -u origin main
}
echo "  ✓ https://github.com/zhaodw2020/tetris"

# --- hospital-workflow ---
echo ""
echo "[2/3] hospital-workflow"
cd /tmp/claude/hospital-workflow
git branch -m main
gh repo create zhaodw2020/hospital-workflow --public --description "医院住院部运行流程展示系统 - 大屏信息展示" --source=. --remote=origin --push 2>/dev/null || {
  echo "  仓库可能已存在，直接推送..."
  git remote add origin https://github.com/zhaodw2020/hospital-workflow.git 2>/dev/null || true
  git push -u origin main
}
echo "  ✓ https://github.com/zhaodw2020/hospital-workflow"

# --- hospital-referral ---
echo ""
echo "[3/3] hospital-referral"
cd /tmp/claude/hospital-referral
git branch -m main
gh repo create zhaodw2020/hospital-referral --public --description "医院内部转诊管理系统 - 制度管理与表单系统" --source=. --remote=origin --push 2>/dev/null || {
  echo "  仓库可能已存在，直接推送..."
  git remote add origin https://github.com/zhaodw2020/hospital-referral.git 2>/dev/null || true
  git push -u origin main
}
echo "  ✓ https://github.com/zhaodw2020/hospital-referral"

echo ""
echo "=== 全部完成！==="
echo ""
echo "启用 GitHub Pages（每个仓库 Settings → Pages → Source: main → Save）："
echo "  https://zhaodw2020.github.io/tetris/"
echo "  https://zhaodw2020.github.io/hospital-workflow/"
echo "  https://zhaodw2020.github.io/hospital-referral/"
echo ""
echo "门户页（zhaodw2020 仓库也需推送）："
echo "  cd /Users/apple/github/zhaodw2020 && git push"
