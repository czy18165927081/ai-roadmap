# W4 · 第 4 周汇总：Shell 与系统管理 · 阶段 0 收官

> 计划周：2026-12-28 ~ 2027-01-03 ｜ 实际提前完成（2026-12-19，元旦假期弹性）
> 环境：VirtualBox Ubuntu 24.04.5 LTS（用户 czy，主机 czy-VirtualBox，内核 7.0.0-44-generic），SSH 免密 `czy@127.0.0.1:2222`
> 仓库经共享文件夹 `/media/sf_ai-roadmap` ↔ `D:\ai-roadmap` 访问；VM 内练习目录 `~/linux-practice/` 不入库
> 参考：尚硅谷《3天搞定Linux，1天搞定Shell》<https://www.bilibili.com/video/BV1WY4y1H7d3/>

## 一、本周目标

把阶段 0（Git + Python 工程化 + Linux + Shell）四块串成一条线：从进程/端口排查、定时任务与包管理，到 Shell 脚本的变量、条件、循环、函数，最后用一个 `setup-env.sh` 环境初始化脚本收官——换机器/新同事跑一遍即可在 5 分钟内搭好基础开发环境。

## 二、每天内容

| 天 | 主题 | 产出文件 | 核心内容 |
|---|---|---|---|
| D1 | 进程与端口 | `week4/day1-process.md` | `ps` 的 STAT 列、`ss`/`netstat` 查端口、`kill` 信号；已验收通过并 push |
| D2 | 定时任务与包管理 | `week4/day2-cron-apt.md` | crontab 五字段、`~/cron.sh` 真实执行两次；RPM/YUM ↔ apt/dpkg 映射 |
| D3 | Shell 脚本基础 | `week4/day3-shell-basics.md`、`scripts/hello.sh`、`scripts/args.sh` | `$0`/`$1`/`$#`、`"$@"` 与 `"$*"`、`$?` 退出码 |
| D4 | Shell 脚本进阶 | `week4/day4-shell-advanced.md`、`scripts/check_file.sh`、`grade.sh`、`menu.sh`、`loop.sh` | 条件判断 `[ ]`/`[[ ]]`、if/case/for/while、正则校验、控制台输入 |
| D5 | 复盘收口 | `week4/review-draft.md`、`docs/linux-cheatsheet.md`（+3 节）、6 脚本头注释 | 脚本补「用途+用法」注释；手册新增进程端口/定时任务/Shell 基础 70 条 |
| D6 | 函数与归档 | `scripts/lib.sh`、`scripts/archive.sh` | 自定义函数、`source` 复用、`BASH_SOURCE[0]` 定位、`tar -C` + 时间戳归档 |
| D7 | 阶段 0 收官 | `tools/setup-env.sh`、`week4/setup-output.txt`、`week4/README.md`、`docs/stage0-review.md` | 一键环境初始化脚本真机跑通 + 阶段 0 复盘 + `stage0` 标签 |

## 三、脚本工具箱说明（week4/scripts/ + tools/）

本周共 9 个脚本，均 `chmod +x`（git mode 100755），可直接 `./脚本名` 运行：

| 脚本 | 用途 | 用法 |
|---|---|---|
| `hello.sh` | 打印当前用户名与家目录 | `./hello.sh` |
| `args.sh` | 演示位置参数与 `"$@"` / `"$*"` 的区别 | `./args.sh "hello world" b c` |
| `check_file.sh` | 判断路径是普通文件、目录还是不存在 | `./check_file.sh <路径>` |
| `grade.sh` | 按分数输出 优秀/良好/及格/不及格 | `./grade.sh`（提示输入 0-100 整数） |
| `menu.sh` | 循环菜单（时间/磁盘/用户），输入 0 退出 | `./menu.sh` |
| `loop.sh` | for 打印 1-10，while 累加 1-100 | `./loop.sh` |
| `lib.sh` | 公共日志函数库：`log_info` / `log_error`（带时间戳） | `source lib.sh` |
| `archive.sh` | 把目录打包成带时间戳的 tar.gz 备份到 `~/backups/` | `./archive.sh <目录>` |
| `setup-env.sh` | 一键检查/安装常用工具、建 `~/work`、配 git 签名、打印环境信息 | `./setup-env.sh [git姓名] [git邮箱]` |

**`setup-env.sh` 设计要点**：① 幂等——`command -v` 检测，已安装则跳过，重复执行安全；② 参数传 git 签名，不硬编码到脚本；③ 缺 sudo 时友好提示手动安装而不中断；④ 无参数时跳过签名配置、只做环境检查。真机输出见 `week4/setup-output.txt`。

## 四、踩坑记录

### 1. RPM/YUM → apt/dpkg 映射（视频讲 CentOS，本机是 Ubuntu）
视频 P63–P64 讲的是 CentOS 的 `rpm`/`yum`，本机 Ubuntu 要用 `apt`/`dpkg`。对应：`yum install`→`apt install`、`yum remove`→`apt remove`、`yum list installed`→`dpkg -l`、`yum clean all`→`apt clean`、`/etc/yum.repos.d/`→`/etc/apt/sources.list.d/`。**照抄视频命令会报 `yum: command not found`**。

### 2. 中文脚本经 SSH stdin 转义乱码
用 `ssh ... 'cat > file <<EOF'` 写含中文的脚本会出现转义问题；改用 `scp` 以 UTF-8 直接传文件，稳定可靠。本周 `lib.sh`、`archive.sh`、`setup-env.sh` 均用 scp 传输。

### 3. git mode 100755
Windows 侧新建脚本默认非可执行位，第一次提交后需用 `git update-index --chmod=+x` 修正并 amend，否则 VM 里 `./脚本名` 报权限不足。本周脚本均已修正为 100755。

### 4. systemctl 在虚拟机的可用性
Ubuntu 虚拟机用 systemd（PID 1 为 `systemd`），`systemctl status ssh` 正常；但本机 Windows 无 systemd，相关命令只在 VM 内验证。

### 5. `[[ ]]` 与 `[ ]` 的区别
`[[ ]]` 是 bash 关键字，支持 `=~` 正则、不会单词拆分、无需给变量加引号防空值；`[ ]` 是外部命令，兼容性更好但坑更多。`grade.sh` 用 `[[ "$score" =~ ^[0-9]+$ ]]` 校验整数输入。

### 6. 归档脚本的 `tar -C`
`tar -czf "$dest" -C "$parent" "$name"` 中 `-C` 先切到父目录再打包，避免把完整绝对路径写进压缩包；解压后目录结构是 `linux-practice/...` 而非 `/home/czy/linux-practice/...`。

## 五、本周产出清单

- `week4/day1-process.md`、`week4/day2-cron-apt.md`、`week4/day3-shell-basics.md`、`week4/day4-shell-advanced.md`
- `week4/review-draft.md`、`week4/setup-output.txt`、`week4/README.md`
- `week4/scripts/`：hello.sh、args.sh、check_file.sh、grade.sh、menu.sh、loop.sh、lib.sh、archive.sh
- `tools/setup-env.sh`
- `docs/linux-cheatsheet.md`（十节，145 条命令）、`docs/stage0-review.md`

## 六、还不会 / 待巩固

详见 `docs/stage0-review.md` 第二节与 `week4/review-draft.md`。属本人掌握、仍待本人确认的验收点：`$*` 与 `$@` 区别、`$?` 用途、`[ ]` 与 `[[ ]]` 区别、函数/`source`/`tar -C` 的解释。
