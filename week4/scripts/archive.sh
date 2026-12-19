#!/bin/bash
# 用途：把指定目录打包成带时间戳的 tar.gz 备份 ｜ 用法：./archive.sh <目录>

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/lib.sh"

# 参数校验：必须且只能传一个已存在的目录
if [ $# -eq 0 ]; then
    log_error "用法: archive.sh <目录>"
    exit 1
fi

if [ $# -ne 1 ]; then
    log_error "用法: archive.sh <目录>（只需传一个目录）"
    exit 1
fi

dir="$1"
if [ ! -d "$dir" ]; then
    log_error "不是目录或不存在: $dir"
    exit 1
fi

name="$(basename "$dir")"
parent="$(dirname "$dir")"
backup_dir="$HOME/backups"
mkdir -p "$backup_dir"

ts="$(date +%Y%m%d%H%M%S)"
dest="$backup_dir/${name}-${ts}.tar.gz"

if ! tar -czf "$dest" -C "$parent" "$name"; then
    log_error "归档失败: $dir"
    rm -f -- "$dest"
    exit 1
fi

size="$(du -h "$dest" | cut -f1)"
log_info "归档完成：$(basename "$dest")（$size）"
