# Linux 常用命令记录（W3 D4）

> 日期：2026-12-15 ｜ 环境：Ubuntu 24.04.5 LTS 虚拟机（用户 czy，家目录 /home/czy）｜ 参考：尚硅谷 Linux P28、P30–P35
> 练习目录：`~/linux-practice/`（不在仓库内，避免污染）｜ 共记录 25 条命令

## 一、查看帮助：man / --help / help

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 1 | `man ls` | 打开 ls 的官方手册，`q` 退出 | 想查某个选项的确切含义 |
| 2 | `ls --help` | 打印 ls 的简版帮助，直接刷屏 | 比 man 快，只想快速看一眼 |
| 3 | `help cd` | 查 **shell 内建命令** 的帮助 | cd/echo 这类命令没有 man 手册，只能用 help |

命令 1 实操（在 `man ls` 里按 `/` 搜 `-l`，再按 `n` 跳下一个，看到）：

```
-l     use a long listing format
```

> 结论：`man` 查详细手册（含 `/` 搜索、`n` 跳转、`q` 退出），`--help` 查简版，`help` 专查内建命令。三者别混用。

## 二、目录操作：pwd / ls / cd / mkdir -p / tree / rmdir

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 4 | `pwd` | 打印当前工作目录的绝对路径 | **删东西前必做**，确认自己在哪 |
| 5 | `mkdir -p ~/linux-practice/{a,b,c}/sub` | 一次递归创建多级目录，`-p` 父目录不存在也建 | 批量建嵌套目录，不用一层层 cd |
| 6 | `tree ~/linux-practice` | 树状显示目录结构 | 确认目录建对了没有 |
| 7 | `cd ~/linux-practice` | 进入练习目录 | `cd ~` 回家，`cd ..` 回上一级 |
| 8 | `ls -la` | 详细列表 + 显示隐藏文件（`.` 开头） | 看权限、看隐藏配置 |
| 9 | `cd -` | 回到上一次所在的目录 | 在两个目录间来回切 |
| 10 | `tree -L 2 ~` | 只显示家目录 2 层 | `-L` 限制深度，目录太大时避免刷屏 |
| 11 | `rmdir 空目录` | 只能删**空**目录 | 非空会报错，删非空要用 `rm -rf` |

命令 4 输出：

```
/home/czy
```

命令 5–6 输出（建完多级目录，还没建文件）：

```
/home/czy/linux-practice
├── a
│   └── sub
├── b
│   └── sub
└── c
    └── sub

6 directories, 0 files
```

命令 8 输出（节选，注意 `.` 与 `..` 两个隐藏项）：

```
total 20
drwxrwxr-x 5 czy czy 4096 Dec 15 16:20 .
drwxr-x--- 1 czy czy 4096 Dec 15 16:18 ..
drwxrwxr-x 3 czy czy 4096 Dec 15 16:20 a
drwxrwxr-x 3 czy czy 4096 Dec 15 16:20 b
drwxrwxr-x 3 czy czy 4096 Dec 15 16:20 c
```

## 三、文件操作：touch / cp -r / mv / rm / cat / head / tail -f

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 12 | `touch a/file1.txt a/file2.txt b/file3.log` | 一次建 3 个空文件 | 快速创建空文件 |
| 13 | `cp -r a c/` | **递归**复制目录 a 到 c 下，`-r` 不能省 | 复制目录必须带 `-r`，复制单文件不用 |
| 14 | `mv b/file3.log c/` | 把文件移动到 c/（同一命令也能改名） | 移动 / 重命名 |
| 15 | `rm c/file3.log` | 删除文件 | 删文件，不带 `-r` |
| 16 | `cat a/file1.txt` | 显示文件全部内容 | 小文件直接看 |
| 17 | `head -1 a/file1.txt` | 只看第 1 行 | 看表头、看开头 |
| 18 | `tail -1 a/file1.txt` | 只看最后 1 行 | 看最新一行 |
| 19 | `tail -f a/file1.txt` | **实时跟踪**文件末尾，新内容会自动刷出来 | 盯日志；另开一个终端观察，`Ctrl+C` 停 |

命令 12 后 `tree ~/linux-practice`：

```
/home/czy/linux-practice
├── a
│   ├── file1.txt
│   ├── file2.txt
│   └── sub
├── b
│   ├── file3.log
│   └── sub
└── c
    └── sub

6 directories, 3 files
```

命令 13（复制目录）后，c/ 下多出一个 a/：

```
└── c
    ├── a
    │   ├── file1.txt
    │   ├── file2.txt
    │   └── sub
    └── sub
```

## 四、重定向：`>` 覆盖 vs `>>` 追加

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 20 | `echo "hello" > a/file1.txt` | **覆盖**写入，原有内容被清掉 | 想重写整个文件 |
| 21 | `echo "world" >> a/file1.txt` | **追加**到文件末尾 | 想保留旧内容、再加一行 |
| 22 | `cat a/file1.txt` | 确认写入结果 | 验证 |

命令 20–22 输出：

```
hello
world
```

> 结论：先 `>` 后 `>>`，cat 出来正好两行。若两次都用 `>`，第二次会把 "hello" 冲掉，只剩 "world"。

`tail -f` 实操：一个终端跑 `tail -f a/file1.txt` 停住不动，另一个终端执行 `echo "again" >> a/file1.txt`，第一个终端立刻刷出：

```
hello
world
again
```

## 五、安全习惯：`rm -rf` 前先 `pwd`

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 23 | `pwd && rm -rf 目标目录` | 删之前先确认当前位置 | **每次 rm -rf 之前必做** |
| 24 | `man ls` 里搜 `-l` | 用 `/` 搜索、`n` 跳转、`q` 退出 | 查手册里的具体选项 |
| 25 | `ls /etc \| head -20` | 列目录并用管道截取前 20 行 | 目录内容太多时 |

> ⚠️ **写进笔记的铁律**：执行 `rm -rf` 前**先 `pwd` 确认路径**。`rm -rf` 不进回收站、没有确认提示，删错目录连回滚机会都没有。宁可多敲一次 `pwd`，也不要手快删错家目录。

## 六、验收自测（不看笔记能答出来）

- **① 命令记录**：上面 25 条全部在本机 `~/linux-practice/` 下实际敲过，输出已贴在上面。
- **② `>` 与 `>>` 的区别**：`>` 覆盖（清空重写），`>>` 追加（保留旧内容加新行）。
- **② `cp` 与 `mv` 的区别**：`cp` 复制（源文件还在），`mv` 移动/改名（源文件没了，等于剪切）。`cp -r` 带 `-r` 才能复制目录。
- **③ `rm -rf` 前必须做什么**：先 `pwd` 确认当前路径，再删，避免误删。
