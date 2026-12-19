#!/bin/bash
# 用途：演示位置参数与 "$@" / "$*" 的区别 ｜ 用法：./args.sh <参数1> <参数2> ...
echo "脚本名  \$0 = $0"
echo "第1参数 \$1 = $1"
echo "第2参数 \$2 = $2"
echo "参数个数 \$# = $#"

echo "==== for x in \"\$@\"：每个参数保持独立 ===="
for x in "$@"; do
  echo "  [$x]"
done

echo "==== for x in \"\$*\"：所有参数合并成一个字符串 ===="
for x in "$*"; do
  echo "  [$x]"
done
