# W3 · 第 3 周汇总：Linux 基础

> 计划周：2026-12-21 ~ 2026-12-27 ｜ 实际提前完成（2026-12-15）
> 环境：VirtualBox Ubuntu 24.04.5 LTS 虚拟机（用户 czy，家目录 /home/czy，内核 7.0.0-44-generic）
> 仓库经共享文件夹 `/media/sf_ai-roadmap` 访问；练习目录 `~/linux-practice/` 在 VM 内、不入库
> 参考：尚硅谷《3天搞定Linux，1天搞定Shell》<https://www.bilibili.com/video/BV1WY4y1H7d3/>

## 一、本周目标

从零上手 Linux：装好 Ubuntu 虚拟机，理解文件系统与目录树，会敲文件 / 目录 / 查找 / 管道 / 权限 / 用户 / 压缩七类命令，会用 vim 编辑，最后能写出一个自动备份脚本。为第 4 周的 Shell 脚本与服务管理打地基。

## 二、每天内容

| 天 | 主题 | 产出文件 | 核心内容 |
|---|---|---|---|
| D1 | Ubuntu 环境 | `week3/day1-env.txt` | VirtualBox 7.2.22 装 Ubuntu 24.04.5，记录发行版 / 内核 / 内存 / 磁盘 / 共享文件夹挂载点 |
| D2 | 文件系统 | `week3/day2-filesystem.md` | 8 个核心目录、为什么没有 C/D 盘（挂载）、绝对路径 vs 相对路径 |
| D3 | vim 编辑器 | `week3/vim-cheatsheet.md` | 模式切换、移动、删复制粘贴、搜索替换、保存退出；25 条命令 + E212 踩坑 |
| D4 | 常用命令 | `week3/day4-commands.md` | 帮助命令、目录 / 文件操作、`>` vs `>>` 重定向、`rm -rf` 前先 `pwd`；25 条命令 |
| D5 | 管道与查找 | `week3/day5-pipe.md` | grep / 管道 `|` / find / tar / 软链接 / 历史 / tee；24 条命令 |
| D6 | 用户与权限 | `docs/linux-cheatsheet.md` | 七类 75 条命令速查手册；chmod 数字法与符号法、为何不用 root 直接操作 |
| D7 | 本周收官 | `week3/README.md`、`week3/backup.sh`、`week3/review.md` | 汇总 + 踩坑 + 备份脚本 + 复盘 + 下周预习 |

## 三、踩坑记录

### 1. VirtualBox 安装
- Ubuntu 24.04.5 LTS 装在 VirtualBox 7.2.22 上，NAT 网络模式，2 核 / 4GB 内存 / 60GB 磁盘 / 128MB 显存。
- 时区设为 Asia/Shanghai；装完打快照 `clean-install`，方便出问题回滚。

### 2. 增强功能（Guest Additions）
- 挂载 `/dev/sr0` 里的 `VBox_GAs_7.2.22` 安装增强功能，才能用共享文件夹、剪贴板、自动调整分辨率。
- 重装后 vboxadd 服务一度异常，修复后才恢复共享文件夹挂载。

### 3. 共享文件夹权限
- Windows 侧 `D:\ai-roadmap` 挂到 VM 的 `/media/sf_ai-roadmap`。
- 普通用户 czy 需加入 `vboxsf` 组才能读写共享文件夹；否则报权限错误。用 `sudo usermod -aG vboxsf czy` 后重新登录生效。
- 练习文件放 VM 内的 `~/linux-practice/`，不进共享文件夹，避免污染仓库。

### 4. SSH 端口转发
- NAT 模式下 VM 没有独立公网 IP，外部访问靠 VirtualBox 端口转发：宿主机 127.0.0.1 的某端口转发到 VM 的 22 端口。
- 配好免密登录后，Windows 侧可直接 `ssh czy@127.0.0.1` 操作 VM，不用开虚拟机窗口。

### 5. 换源
- Ubuntu 默认源速度慢，换成国内镜像源后 `apt update` / `apt install` 明显加快（tree、vim 等就是这么装的）。

### 6. vim E212
- 在 `~` 下 `vim week3/practice.txt` 报 E212：vim 能新建文件但不能创建不存在的目录。先 `cd` 到已存在的目录再开文件。

### 7. 软链接删除
- `rm ~/lp` 删的是链接本身；**不要写 `rm -rf ~/lp/`**（带斜杠会进入目标目录删真实文件）。

## 四、还不会 / 待巩固

- `awk`、`sed` 只见过皮毛，第 4 周系统学（计划里 P83–P88 正则 / cut / awk 选学）。
- 进程 / 端口 / 服务管理（`ps`、`ss`、`systemctl`）还没碰，第 4 周重点。
- Shell 脚本的变量 / 条件 / 循环 / 函数还没写，第 4 周唯一产出是 `setup-env.sh`。

## 五、本周产出清单

- `week3/day1-env.txt`
- `week3/day2-filesystem.md`
- `week3/vim-cheatsheet.md`
- `week3/day4-commands.md`
- `week3/day5-pipe.md`
- `docs/linux-cheatsheet.md`（七类 75 条）
- `week3/backup.sh`（见下，本日新增）
- `week3/review.md`（见下，本日新增）
