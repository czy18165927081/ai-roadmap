#!/usr/bin/env bash
#
# 用途：一键检查并安装常用开发工具、创建工作目录、配置 git 签名、打印环境信息
# 用法：./setup-env.sh [git姓名] [git邮箱]
#       例：./setup-env.sh "czy" "czy@example.com"
#       只检查环境、不配置签名时：./setup-env.sh
# 说明：换机器 / 新同事时跑一遍即可在 5 分钟内搭好基础开发环境。
#       采用「已安装则跳过」的幂等策略，重复执行安全，不会因已装工具而报错。
set -euo pipefail

# ---- 0. 变量传参 ----
GIT_NAME="${1:-}"
GIT_EMAIL="${2:-}"
WORKDIR="${HOME}/work"

log_info()  { printf '[INFO]  %s\n' "$*"; }
log_warn()  { printf '[WARN]  %s\n' "$*" >&2; }
log_error() { printf '[ERROR] %s\n' "$*" >&2; }

# ---- 1. 检查并安装常用工具（幂等）----
log_info "开始检查常用工具..."
TOOLS="git curl vim tree htop"
missing=""
for tool in $TOOLS; do
    if command -v "$tool" >/dev/null 2>&1; then
        log_info "$tool 已安装，跳过"
    else
        log_warn "$tool 未安装，加入待装列表"
        missing="${missing} ${tool}"
    fi
done

if [ -n "$missing" ]; then
    log_info "安装缺失工具:${missing}"
    if sudo -n true 2>/dev/null; then
        sudo apt-get update -qq
        # shellcheck disable=SC2086
        sudo apt-get install -y $missing
    else
        log_error "需要 sudo 权限安装${missing}；请在交互终端手动执行: sudo apt-get install -y${missing}"
    fi
else
    log_info "所有工具均已就绪，无需安装"
fi

# ---- 2. 创建工作目录 ----
mkdir -p "$WORKDIR"
log_info "工作目录就绪: $WORKDIR"

# ---- 3. 配置 git 签名（变量传参）----
if [ -n "$GIT_NAME" ] && [ -n "$GIT_EMAIL" ]; then
    git config --global user.name  "$GIT_NAME"
    git config --global user.email "$GIT_EMAIL"
    log_info "git 签名已配置: $(git config --global user.name) <$(git config --global user.email)>"
else
    log_warn "未提供 git 姓名/邮箱参数，跳过签名配置（用法: $0 <姓名> <邮箱>）"
fi

# ---- 4. 打印环境信息 ----
log_info "==== 环境信息 ===="
printf 'OS:      %s\n' "$(uname -s)"
printf 'Kernel:  %s\n' "$(uname -r)"
printf 'Host:    %s\n' "$(hostname)"
printf 'Python:  %s\n' "$(python3 --version 2>&1)"
printf 'Git:     %s\n' "$(git --version 2>&1)"
printf 'User:    %s\n' "$(whoami)"
printf 'Home:    %s\n' "$HOME"
printf 'Workdir: %s\n' "$WORKDIR"
log_info "==== 环境初始化完成 ===="
