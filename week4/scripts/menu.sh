#!/bin/bash
# 用途：循环菜单（时间/磁盘/用户），输入 0 退出 ｜ 用法：./menu.sh
while true; do
    echo "========== 菜单 =========="
    echo "1) 查时间"
    echo "2) 查磁盘"
    echo "3) 查当前用户"
    echo "0) 退出"
    echo "==========================="
    read -p "请选择: " choice
    case "$choice" in
        1) date ;;
        2) df -h ;;
        3) whoami ;;
        0) echo "已退出，再见！"; break ;;
        *) echo "无效选择，请重新输入" ;;
    esac
done
