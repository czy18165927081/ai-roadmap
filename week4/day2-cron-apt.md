# 定时任务与软件包管理（W4 D2）

> 日期：2026-12-17 ｜ 环境：Ubuntu 24.04.5 LTS 虚拟机（`czy-VirtualBox`），用户 `czy`，家目录 `/home/czy` ｜ 参考：尚硅谷 Linux P62–P64（crontab / RPM / YUM）+ 当日知识点讲解
> 第 1–5 步由用户本人在 Ubuntu 虚拟机完成；第 6–7 步（整理笔记与提交）及 `date` 笔误的修正复验由 AI 代做。本笔记首次回显于 2026-12-17 22:03 采集，修正复验回显于 22:08–22:09 采集，均为 SSH 真机输出。

## 一、crontab 基础

`cron` 是系统常驻的定时守护进程，每分钟检查各用户的时间表并执行到点命令；`crontab` 既是"用户的定时任务表"，也是管理它的命令。每个用户有自己的独立任务表。

| 命令 | 作用 | 注意 |
|---|---|---|
| `crontab -e` | 编辑当前用户的任务表 | 首次会让你选编辑器（nano / vim） |
| `crontab -l` | 列出任务表 | 确认任务写没写进去 |
| `crontab -r` | 删除整份任务表 | 没有二次确认；清空后 `crontab -l` 返回 `no crontab for czy`（退出码 1） |

### 每行任务格式

```
分   时   日   月   周    要执行的命令
```

| 字段 | 取值范围 | 说明 |
|---|---|---|
| 分 | 0–59 | |
| 时 | 0–23 | 24 小时制 |
| 日 | 1–31 | 每月几号 |
| 月 | 1–12 | |
| 周 | 0–7 | 0 和 7 都是周日，1 是周一 …… 6 是周六 |

| 符号 | 名称 | 含义 | 例子 |
|---|---|---|---|
| `*` | 任意值 | 该字段每个值都算 | 分字段 `*` = 每分钟 |
| `a-b` | 范围 | a 到 b（含两端） | 周字段 `1-5` = 周一到周五 |
| `a,b` | 列举 | 只取列出值 | 分字段 `0,30` = 整点与半点 |
| `*/n` | 步长 | 每 n 个单位取一次 | 分字段 `*/15` = 0、15、30、45 分 |

> 五个字段同时命中才执行。命令要写绝对路径（cron 的 `PATH` 很短、不加载你的 `.bashrc`）；脚本要有可执行权限。

### 5 个表达式的含义（任务 4）

| 表达式 | 含义 | 可用场景举例 |
|---|---|---|
| `0 2 * * *` | 每天凌晨 02:00 整 | 夜间自动备份数据库 / 打包日志 |
| `30 9 * * 1-5` | 周一到周五每天 09:30 | 工作日上班提醒 / 生成晨报 |
| `0 0 1 * *` | 每月 1 日凌晨 00:00 | 月初生成上个月报表 / 清理旧日志 |
| `*/15 * * * *` | 每小时 00、15、30、45 分各一次（每 15 分钟） | 心跳检查 / 监控采集 |
| `0 18 * * 5` | 每周五 18:00 | 周报提交提醒 / 周末前任务汇总 |

## 二、任务 1–2：写 `~/cron.sh` 并加入 crontab

### 题目要求的标准写法

```bash
#!/bin/bash
echo "$(date) cron ran" >> "$HOME/cron-test.log"
```

- `#!/bin/bash`：shebang，指定脚本解释器
- `$(date)`：命令替换，把 `date` 的当前时间输出填进字符串
- `>>`：**追加**重定向；若写成 `>` 会每次覆盖，日志永远只剩 1 行
- `chmod +x ~/cron.sh`：加可执行权限；`bash -n ~/cron.sh` 只做语法检查，不执行

crontab 里要加的行（绝对路径，账号与家目录由 `whoami`、`echo $HOME` 确认）：

```cron
* * * * * /home/czy/cron.sh
```

### 真机脚本：首次落盘有笔误，修正后已正确

首次采集（22:03）`cat ~/cron.sh` 实际输出：

```bash
#!/bin/bash
echo "$(data) cron ran" >> "$HOME/cron-test.log"
```

首次权限与时间（`ls -l ~/cron.sh` / `stat`）：

```
-rwxrwxr-x 1 czy czy 61 12月 17 21:45 /home/czy/cron.sh
/home/czy/cron.sh | size=61 | mtime=2026-12-17 21:45:04.869400391 +0800
```

`x` 权限已正确加上；**但 `$(date)` 被误写成了 `$(data)`**，`date` 少了末尾的 `e`。保留原脚本备份 `~/cron.sh.before-fix` 后已修正（mtime 22:07:33）：

```bash
#!/bin/bash
echo "$(date) cron ran" >> "$HOME/cron-test.log"
```

修正命令 `sed -i 's/$(data)/$(date)/' ~/cron.sh`，随后 `bash -n ~/cron.sh` 通过（syntax OK），`ls -l` 仍为 `-rwxrwxr-x`。下面第三节分别记录笔误期和修正后的真实运行结果。

crontab 任务已由用户按 `* * * * * /home/czy/cron.sh` 添加并真实触发，验证日志后已用 `crontab -r` 清空。采集时：

```
$ crontab -l
no crontab for czy
[exit=1]
```

## 三、任务 3：日志记录与修正后复验

### 3.1 首次运行（笔误期，历史记录）

`cat ~/cron-test.log` 当时的实际输出（两行，行首各有一个空格，没有时间戳）：

```
 cron ran
 cron ran
```

`wc -l ~/cron-test.log`：

```
2 /home/czy/cron-test.log
```

`cat -A ~/cron-test.log`（行尾 `$` 表示换行；能看出每行以空格开头）：

```
 cron ran$
 cron ran$
```

`ls -l` / `stat`：

```
-rw-rw-r-- 1 czy czy 20 12月 17 22:00 /home/czy/cron-test.log
/home/czy/cron-test.log | size=20 | mtime=2026-12-17 22:00:01.053344933 +0800
```

### cron 系统日志的证据（任务 1 确实跑起来了）

`cron` 服务在跑：`systemctl is-active cron` → `active`，启动时间 `Thu 2026-12-17 21:41:33 CST`。

`/var/log/syslog` 里 21:59–22:00 的 CRON 记录（`grep -a CRON /var/log/syslog | grep -aE '2026-12-17T(21:4|21:5|22:0)' | tail -n 12`）：

```
2026-12-17T21:41:34.322845+08:00 czy-VirtualBox cron[729]: (CRON) INFO (pidfile fd = 3)
2026-12-17T21:41:34.322850+08:00 czy-VirtualBox cron[729]: (CRON) INFO (Running @reboot jobs)
2026-12-17T21:45:01.077867+08:00 czy-VirtualBox CRON[2521]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
2026-12-17T21:55:01.609758+08:00 czy-VirtualBox CRON[3055]: (root) CMD (command -v debian-sa1 > /dev/null && debian-sa1 1 1)
2026-12-17T21:59:02.016827+08:00 czy-VirtualBox CRON[3287]: (czy) CMD (/home/czy/cron.sh)
2026-12-17T21:59:02.022091+08:00 czy-VirtualBox CRON[3286]: (CRON) info (No MTA installed, discarding output)
2026-12-17T22:00:01.047436+08:00 czy-VirtualBox CRON[3349]: (czy) CMD (/home/czy/cron.sh)
2026-12-17T22:00:01.055307+08:00 czy-VirtualBox CRON[3347]: (CRON) info (No MTA installed, discarding output)
```

> 两条 `(czy) CMD (/home/czy/cron.sh)` 分别落在 21:59:02 与 22:00:01，正是 cron 在每分钟触发 `cron.sh`；日志文件 mtime 也停在 22:00:01，与之吻合。注意这两次执行后 syslog 紧跟着 `No MTA installed, discarding output`，对应 `data` 命令报错走 stderr 被 cron 丢弃。

### 3.2 修正后复验（最终有效证据）

修正脚本后，把旧日志归档为 `~/cron-test.log.before-fix`（保留 20 字节的原始记录），重新安装定时任务并等待触发。由于当时 crontab 为空，用管道方式安装等价于 `crontab -e` 写入：

```bash
printf '* * * * * /home/czy/cron.sh\n' | crontab -
crontab -l
```

`crontab -l` 确认：

```
* * * * * /home/czy/cron.sh
```

等待约 2 分钟，新的 `~/cron-test.log`（`cat`）实际输出：

```
2026年 12月 17日 星期四 22:08:01 CST cron ran
2026年 12月 17日 星期四 22:09:01 CST cron ran
```

`wc -l ~/cron-test.log`：

```
2 /home/czy/cron-test.log
```

`stat`：

```
/home/czy/cron-test.log | size=104 | mtime=2026-12-17 22:09:01.343401078 +0800
```

修正后的 syslog 记录（`grep -a 'CRON' /var/log/syslog | tail -n 12` 末尾节选）：

```
2026-12-17T22:08:01.177277+08:00 czy-VirtualBox CRON[4225]: (czy) CMD (/home/czy/cron.sh)
2026-12-17T22:09:01.294740+08:00 czy-VirtualBox CRON[4480]: (czy) CMD (/home/czy/cron.sh)
```

> 两次触发都在整分 01 秒左右，且这次后面**不再出现** `No MTA installed` 报错；两行日志都以 `date` 的中文 locale 格式带上了完整日期、星期、时间、时区。本机 `date` 输出为中文格式（`2026年 12月 17日 星期四 22:08:01 CST`），比英文格式示例更符合本机实际情况。

验证完立即清理并确认：

```
$ crontab -r
$ crontab -l
no crontab for czy
[exit=1]
```

备份留存：`~/cron.sh.before-fix`（61 字节，原脚本）与 `~/cron-test.log.before-fix`（20 字节，首次 2 行无时间戳日志）。

## 四、踩坑记录：`date` 写成 `data`

- **现象**：`cron.sh` 确实跑了两次，日志也有 2 行，但每行只有 ` cron ran`，**没有时间戳**，且行首多一个空格。
- **原因**：`$(data)` 让 bash 去执行名为 `data` 的命令，系统里没有这个命令 → 报 `data: command not found`；命令替换结果为空，`echo` 就只输出了一个空格加 `cron ran`。错误信息走 stderr，没有被脚本里的 `>>` 重定向，cron 尝试按本地邮件投递；虚拟机里没装 MTA，所以 syslog 出现 `(CRON) info (No MTA installed, discarding output)`。
- **教训**：
  1. 命令替换写对：是 `$(date)`，不是 `$(data)`；日志没时间戳先怀疑内层命令没执行成功。
  2. cron 把脚本的 stderr 当成"要邮寄的输出"，未重定向时会被丢弃；排查要看 `/var/log/syslog` 的 `CRON` 记录，或手动 `bash -x ~/cron.sh` 试跑。
  3. 这次做对的部分：脚本有 `x` 权限、crontab 用绝对路径 `/home/czy/cron.sh`、`>>` 追加拿到了两行、等 1–2 分钟验证、最后 `crontab -r` 清干净。
- **修正与复验（已于 2026-12-17 22:07–22:09 执行，证据见 3.2）**：

```bash
sed -i 's/$(data)/$(date)/' ~/cron.sh   # 修正命令名
bash -n ~/cron.sh && cat ~/cron.sh      # 语法检查 + 确认内容
mv ~/cron-test.log ~/cron-test.log.before-fix   # 归档带笔误的旧日志，便于积累干净证据
printf '* * * * * /home/czy/cron.sh\n' | crontab -   # 非交互写入定时任务
crontab -l                              # 确认任务存在
# 等约 2 分钟，日志出现 2 行带时间戳记录（也可手动轮询 wc -l 直到 >=2）
cat ~/cron-test.log
wc -l ~/cron-test.log
crontab -r                              # 验证完清理
crontab -l                              # no crontab for czy
```

## 五、任务 6：apt 包管理（Ubuntu）与 yum（CentOS 视频）对照

### 两层结构

| | CentOS / RHEL（视频） | Ubuntu / Debian（本机） |
|---|---|---|
| 包文件格式 | `.rpm` | `.deb` |
| 底层工具（单包、不自动解依赖） | `rpm` | `dpkg` |
| 上层工具（仓库、自动解决依赖） | `yum`（新版 `dnf`） | `apt` |
| 仓库配置目录 | `/etc/yum.repos.d/` | `/etc/apt/sources.list`、`/etc/apt/sources.list.d/` |

一句话：**`yum` ↔ `apt`，`rpm` ↔ `dpkg`，`.rpm` ↔ `.deb`**；`apt` 负责从仓库找包、解依赖，实际安装由底层的 `dpkg` 完成。

### 命令对应表

| 要做什么 | CentOS（yum/rpm） | Ubuntu（apt/dpkg） |
|---|---|---|
| 搜索包 | `yum search tree` | `apt search tree` |
| 已安装列表 | `rpm -qa` / `yum list installed` | `apt list --installed` / `dpkg -l` |
| 看包详情 | `yum info tree` | `apt show tree` |
| 安装 | `yum install tree` | `sudo apt install tree` |
| 卸载 | `yum remove tree` | `sudo apt remove tree`（`purge` 连配置一起删） |
| 刷新仓库索引 | `yum makecache` | `sudo apt update` |
| 升级已装包 | `yum update` | `sudo apt upgrade` |

> 易混：`apt update` 是刷新软件源索引（可安装清单），**不是**升级软件；`apt upgrade` 才是升级已安装的包。`apt remove` 保留配置文件，`apt purge` 连配置一起删。

### 真机输出

`apt search tree`（输出较长，节选前几屏共 30 行，含开头的 CLI 警告）：

```
WARNING: apt does not have a stable CLI interface. Use with caution in scripts.

正在排序...
全文搜索...
389-ds-base/noble 2.4.5+dfsg1-1 amd64
  389 Directory Server suite - server

aces3/noble 3.0.8-9build2 amd64
  Advanced Concepts in Electronic Structure III

ack/noble 3.7.0-1 all
  grep-like program specifically for large source trees

acpica-tools/noble 20230628-1 amd64
  ACPICA tools for the development and debug of ACPI tables

adql-java/noble 2.0~beta+ds-2 all
  Parse, manipulate and translate ADQL queries with Java

altree/noble 1.3.2-2build3 amd64
  program to perform phylogeny-based association and localization analysis

altree-examples/noble 1.3.2-2build3 all
  example files for ALTree

animals/noble 201207131226-2.2build2 amd64
  使用二叉树 DB 的传统的猜动物人工智能引擎

antlr3-gunit-maven-plugin/noble 3.5.3-2 all
```

> `apt search tree` 按名称和描述全文搜索并按字母序输出，`tree` 本身排在后面。精确查包名可写 `apt search '^tree$'`，真机输出：
>
> ```
> WARNING: apt does not have a stable CLI interface. Use with caution in scripts.
>
> 正在排序...
> 全文搜索...
> tree/noble-updates,now 2.1.1-2ubuntu3.24.04.2 amd64 [已安装]
>   显示带缩进的目录树，支持颜色显示
> ```

`apt list --installed | head -20`（节选前几行；开头两行 WARNING 属正常提示，不是报错）：

```
WARNING: apt does not have a stable CLI interface. Use with caution in scripts.

正在列表...
accountsservice/noble-updates,noble-security,now 23.13.9-2ubuntu6.1 amd64 [已安装，自动]
acl/noble-updates,now 2.3.2-1build1.1 amd64 [已安装，自动]
adduser/noble,now 3.137ubuntu1 all [已安装，自动]
adwaita-icon-theme/noble,now 46.0-1 all [已安装，自动]
alsa-base/noble,now 1.0.25+dfsg-0ubuntu7 all [已安装，自动]
alsa-topology-conf/noble,now 1.0.25.1-2 all [已安装，自动]
alsa-ucm-conf/noble-updates,now 1.2.10-1ubuntu5.16 all [已安装，自动]
alsa-utils/noble,now 1.2.9-1ubuntu5 amd64 [已安装，自动]
amd64-microcode/noble-updates,noble-security,now 3.20251202.1ubuntu0.24.04.1 amd64 [已安装，自动]
anacron/noble,now 2.3-39ubuntu2 amd64 [已安装，自动]
...
```

补充：`dpkg -l | grep -E '^ii\s+tree\s'` 显示 `tree` 已经装在本机：

```
ii  tree    2.1.1-2ubuntu3.24.04.2    amd64    displays an indented directory tree, in color
```

`apt show tree`（节选前几行）：

```
Package: tree
Version: 2.1.1-2ubuntu3.24.04.2
Priority: optional
Section: universe/utils
Origin: Ubuntu
Maintainer: Ubuntu Developers <ubuntu-devel-discuss@lists.ubuntu.com>
...
Installed-Size: 111 kB
```

## 六、任务 6：`which` / `whereis` 找命令位置

| 命令 | 真机输出 |
|---|---|
| `which python3` | `/usr/bin/python3` |
| `whereis vim` | `vim: /usr/bin/vim /etc/vim /usr/share/vim /usr/share/man/man1/vim.1.gz` |

- `which python3`：沿当前 `PATH` 找**第一个**可执行文件，回答"我敲 python3 时实际执行的是谁"。bash 里也可用 `type -a python3` / `command -v python3`。
- `whereis vim`：在固定的标准目录（二进制目录、配置目录、man 手册目录、源码目录）里找该程序相关文件，不依赖当前 `PATH`；所以它同时列出了 `/usr/bin/vim`、`/etc/vim`、`/usr/share/vim` 和 man 手册 `/usr/share/man/man1/vim.1.gz`。

## 七、验收对照（2026-12-17 用户授权修正复验并要求更新进度）

| 验收项 | 证据 / 状态 |
|---|---|
| ① cron 任务真实跑起来过（日志有记录） | ✅ 已达成：修正后 cron 于 22:08:01、22:09:01 以 `czy` 身份执行 `/home/czy/cron.sh`（syslog 有 CMD 记录、无 MTA 报错）；`~/cron-test.log` 有 2 行带时间戳记录 `2026年 12月 17日 星期四 22:08:01 CST cron ran` 与 `22:09:01`；crontab 已清空（`no crontab for czy`）。首次 `date`→`data` 笔误及修正过程见第三、四节 |
| ② 5 个表达式全部解释正确 | ✅ 见第一节表格：`0 2 * * *` 每天 02:00；`30 9 * * 1-5` 工作日 09:30；`0 0 1 * *` 每月 1 日 00:00；`*/15 * * * *` 每 15 分钟；`0 18 * * 5` 每周五 18:00（已随课程笔记提交） |
| ③ 能说出 apt 与 yum 的对应关系 | ✅ 见第五节：yum↔apt、rpm↔dpkg、`.rpm`↔`.deb`；`yum install/remove/search` ↔ `apt install/remove/search`；`update` 刷新索引、`upgrade` 升级（已随课程笔记提交） |
