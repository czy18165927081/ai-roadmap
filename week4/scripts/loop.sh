#!/bin/bash
# 用途：for 打印 1-10，while 累加 1-100 ｜ 用法：./loop.sh

echo "=== for 循环打印 1 到 10 ==="
for i in 1 2 3 4 5 6 7 8 9 10; do
    echo "$i"
done

echo "=== while 循环累加 1 到 100 ==="
sum=0
i=1
while [ "$i" -le 100 ]; do
    sum=$(( sum + i ))
    i=$(( i + 1 ))
done
echo "1 到 100 的和 = $sum"
