#!/bin/bash
# 用途：公共日志函数库，被 archive.sh source ｜ 用法：source lib.sh

log_info() {
    local ts
    ts="$(date '+%F %T')"
    echo "[INFO] $ts $*"
}

log_error() {
    local ts
    ts="$(date '+%F %T')"
    echo "[ERROR] $ts $*" >&2
}
