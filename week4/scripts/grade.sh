#!/bin/bash
# 用途：按分数输出 优秀/良好/及格/不及格 ｜ 用法：./grade.sh（按提示输入 0-100 的整数）
read -p "请输入分数: " score

# 简单校验：必须是纯数字（这里用 [[ ]] 的正则匹配 =~）
if ! [[ "$score" =~ ^[0-9]+$ ]]; then
    echo "输入错误：分数必须是 0-100 的整数"
    exit 1
fi

if [ "$score" -ge 90 ]; then
    echo "优秀"
elif [ "$score" -ge 80 ]; then
    echo "良好"
elif [ "$score" -ge 60 ]; then
    echo "及格"
else
    echo "不及格"
fi
