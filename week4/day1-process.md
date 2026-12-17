# 进程与端口管理（W4 D1）

> 日期：2026-12-17 ｜ 环境：Ubuntu 24.04.5 LTS（内核 7.0.0-44-generic）虚拟机，用户 czy，家目录 /home/czy ｜ 参考：尚硅谷 Linux P55–P61
> 所有命令均在真机执行，输出为 2026-12-17 SSH 真机采集的真实回显（SSH 端口 2222）；用户已完成第 1–6 步实操，本笔记整理命令、输出与说明

## 一、认识进程：`ps aux` 六列含义

进程 = 正在执行的程序实例。`ps aux | head -20` 表头与含义：

| 列 | 含义 | 怎么读 |
|---|---|---|
| **USER** | 进程以哪个用户身份运行，决定权限边界 | `root` 多为系统进程，`czy` 是自己起的 |
| **PID** | 进程唯一编号，杀进程、查端口都靠它 | PID 1 是系统启动的第一个进程 |
| **%CPU** | 占用 CPU 百分比（多核折算，可超 100%） | 接近 0 表示几乎不占 CPU |
| **%MEM** | 占用物理内存百分比 | 配合 `top` 排序找内存大户 |
| **STAT** | 进程当前状态（见下方字符表） | `Ss`、`S<s`、`R+` |
| **COMMAND** | 启动该进程的命令行 | 能看出这是什么程序 |

真机输出（`ps aux | head -20`，节选前几行）：

```
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1  0.1  0.3  23428 14788 ?        Ss   13:05   0:01 /sbin/init splash
root           2  0.0  0.0      0     0 ?        S    13:05   0:00 [kthreadd]
root           3  0.0  0.0      0     0 ?        S    13:05   0:00 [pool_workqueue_release]
root           4  0.0  0.0      0     0 ?        I<   13:05   0:00 [kworker/R-rcu_gp]
...
root          22  0.0  0.0      0     0 ?        S    13:05   0:00 [cpuhp/1]
```

挑 3 个进程逐列说明（验收①要求）：

| 进程 | USER | PID | %CPU | %MEM | STAT | COMMAND | 说明 |
|---|---|---|---|---|---|---|---|
| 系统初始化 | root | 1 | 0.1 | 0.3 | `Ss` | `/sbin/init splash`（即 systemd） | 睡眠中的会话领导者，所有进程的祖先 |
| 系统日志服务 | root | 280 | 0.0 | 0.4 | `S<s` | `systemd-journald` | 会话领导者、高优先级、可中断睡眠 |
| 我的测试进程 | czy | 3756 | 0.0 | 0.0 | `S` | `sleep 600` | 自己起的后台进程，睡眠中等计时结束 |

**STAT 状态字符表**（第一个字符是主状态，后面是附加标志）：

| 字符 | 含义 | 备注 |
|---|---|---|
| `R` | 运行/就绪（Running） | 在 CPU 运行队列里 |
| `S` | 可中断睡眠（Sleeping） | 绝大多数进程的状态，等事件/等输入 |
| `D` | 不可中断睡眠 | 通常在等磁盘 I/O，**这个状态杀不掉** |
| `T` | 已停止（Stopped） | 被 `Ctrl+Z` 或 `kill -STOP` 暂停 |
| `Z` | 僵尸（Zombie） | 已退出但父进程未回收，占 PID 不占资源，多了说明父进程有问题 |
| `I` | 空闲内核线程（Idle） | 内核线程专用 |
| `s`（后缀） | 会话领导者（session leader） | 如 PID 1 |
| `l`（后缀） | 多线程进程 | |
| `+`（后缀） | 位于前台进程组 | 能在终端里交互的 |
| `<` / `N` | 高优先级 / 低优先级 | |

> 记忆法：**R 跑、S 睡、D 等 IO 杀不动、T 停、Z 僵尸要收尸**。

## 二、找进程的三种方式（验收①）

| 方式 | 命令 | 特点 |
|---|---|---|
| 1 | `ps aux \| grep 关键字` | 信息最全（含 %CPU/%MEM/STAT） |
| 2 | `ps -ef \| grep 关键字` | 多一列 PPID 父进程号，适合看父子关系 |
| 3 | `pgrep -a 关键字` | 最干净，只列 PID + 命令，不会匹配到 grep 自身 |

真机对照（起一个 `sleep 600` 当目标，PID=3756）：

```
$ ps aux | grep '[s]leep'
czy         3756  0.0  0.0   8820  2568 ?        S    13:23   0:00 sleep 600

$ ps -ef | grep '[s]leep'
czy         3756    3755  0 13:23 ?        00:00:00 sleep 600

$ pgrep -a sleep
3756 sleep 600
```

> 技巧：写 `grep '[s]leep'`（把首字母放进方括号）而不是 `grep sleep`，可以避免 grep 命令自身和包含该字样的 shell 命令行被匹配进来——上面输出里那些 `bash -c ...` 行就是直接写 `sleep` 时被误匹配的干扰项。

## 三、后台进程与 kill：从启动到结束（任务 2、3）

启动后台进程并找 PID：

```
$ sleep 300 &
[1] 3680
$ ps -ef | grep '[s]leep'
czy         3680    3669  0 13:23 ?        00:00:00 sleep 300
```

结束并确认消失：

```
$ kill 3680
$ ps -ef | grep '[s]leep'
（无输出 → 已确认进程消失）
```

**`kill` 与 `kill -9` 的区别（验收③）**：

| 信号 | 命令 | 行为 | 何时用 |
|---|---|---|---|
| SIGTERM（15） | `kill <PID>` | 进程**可捕获**，能做清理后**优雅退出** | **首选**，给它机会保存数据、释放资源 |
| SIGKILL（9） | `kill -9 <PID>` | **强制立即终止**，不可捕获、不可忽略，可能来不及释放资源 | 进程卡死、普通 kill 无效时的最后手段 |

> 原则：**先礼后兵，能 15 就别 9**。

## 四、进程树：`pstree -p`（任务 4）

以树状显示父子关系，`-p` 带 PID（VM 已装 psmisc，无需再装）。真机输出节选：

```
systemd(1)-+-ModemManager(918)-+-{ModemManager}(939)
           |                   |-{ModemManager}(942)
           |-NetworkManager(866)-+-{NetworkManager}(911)
           |-VBoxService(1240)-+-{VBoxService}(1244)
           |-cron(759)
           |-cupsd(1182)
           |-dbus-daemon(695)
           ...
```

> `systemd(1)` 是树根，所有进程都是它的后代；`{xxx}` 表示线程。没装时执行 `sudo apt install psmisc`。

## 五、实时监控：`top` / `htop`（任务 5）

`top` 动态刷新，按 CPU/MEM 排序，按 `q` 退出。`top -bn1` 取一次快照便于记录，真机输出节选：

```
top - 13:23:26 up 18 min,  2 users,  load average: 0.29, 0.22, 0.18
任务: 204 total,   1 running, 203 sleeping,   0 stopped,   0 zombie
%Cpu(s):  0.0 用,  0.0 系,  0.0 ni,100.0 闲,  0.0 等,  0.0 硬,  0.0 软,  0.0 丢
MiB 内存 :   3911.6 总共,   1212.2 空闲,   1180.3 已用,   1784.8 缓冲/缓存
 进程号 USER    PR  NI  虚拟   驻留  共享  %CPU  %MEM    时间+ COMMAND
    695 message+ 20   0  12096  7312  4824 S   9.1   0.2  0:00.97 dbus-da+
      1 root     20   0  23428 14788  9868 S   0.0   0.4  0:01.39 systemd
```

`htop` 是彩色增强版，交互更友好（左右键选列、F9 杀进程、F10/q 退出）。真机版本：`htop 3.3.0`。

## 六、端口排查：查出谁占用并结束（任务 6，验收②）

`ss` 是 `netstat` 的现代替代（更快）；参数 `-t` TCP、`-u` UDP、`-l` 仅监听、`-n` 数字端口、`-p` 显示占用进程。

起一个监听 8000 的服务，查占用：

```
$ python3 -m http.server 8000 &
[1] 3693
$ ss -tulnp | grep 8000
tcp   LISTEN 0  5  0.0.0.0:8000  0.0.0.0:*   users:(("python3",pid=3693,fd=3))
```

`users:(("python3",pid=3693,fd=3))` 就是占用进程：程序 python3，PID 3693，文件描述符 3。结束它并确认端口释放：

```
$ kill 3693
$ ss -tulnp | grep 8000
（无输出 → 8000 端口已释放）
```

> 这套组合是排查"端口被占用"的标准动作：`ss -tulnp | grep 端口` → 拿到 pid → `kill pid` → 再查一次确认。

## 七、验收对照

| 验收项 | 证据 |
|---|---|
| ① 能用 3 种方式找到指定进程 | 第二节：`ps aux\|grep` / `ps -ef\|grep` / `pgrep -a` 三种真机输出 |
| ② 能查出端口占用并结束 | 第六节：`ss -tulnp \| grep 8000` 拿到 pid 3693 → kill → 端口释放 |
| ③ 能说清 `kill` 与 `kill -9` 区别 | 第三节：SIGTERM 可优雅退出 vs SIGKILL 强制杀死 |
