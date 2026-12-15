#!/bin/bash
# W3 D7 · 备份脚本：把 ~/linux-practice 打包成带日期的 tar.gz
# 用法：chmod +x backup.sh && ./backup.sh

set -e

SRC="$HOME/linux-practice"
OUT="$HOME/practice-$(date +%Y%m%d).tar.gz"

tar -zcvf "$OUT" -C "$HOME" linux-practice
echo "备份完成：$OUT"
