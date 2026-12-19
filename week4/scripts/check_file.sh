#!/bin/bash
# 用法: ./check_file.sh <路径>
# 判断传入路径是普通文件、目录还是不存在（用 -f / -d / -e）
path="$1"

if [ -z "$path" ]; then
    echo "用法: $0 <路径>"
    exit 1
fi

if [ -f "$path" ]; then
    echo "【$path】是一个普通文件"
elif [ -d "$path" ]; then
    echo "【$path】是一个目录"
elif [ ! -e "$path" ]; then
    echo "【$path】不存在"
else
    echo "【$path】存在，但既不是普通文件也不是目录"
fi
