# W4 D4 · Shell 脚本进阶（条件判断与流程控制）

- **日期**：2026-12-19（计划日 2026-12-31，提前完成）
- **环境**：Ubuntu 24.04.5 LTS（主机名 czy-VirtualBox，用户 czy），经 SSH 免密登录真机采集
- **共享目录**：`/media/sf_ai-roadmap` ↔ Windows `D:\ai-roadmap`
- **主题**：运算符、条件判断、文件判断、if/elif/else、case、for、while、read

---

## 一、今日知识点

### 1. 运算符
- 算术运算：`$(( 表达式 ))`，如 `sum=$(( sum + i ))`、`$(( 10 / 3 ))`（整数除法截断）、`$(( 10 % 3 ))`（取余）。
- `expr`：`expr 3 + 5`（运算符两边必须有空格），乘号需转义 `expr 10 \* 3`。
- 数值比较（test）：`-eq` 等于、`-ne` 不等于、`-gt` 大于、`-ge` 大于等于、`-lt` 小于、`-le` 小于等于。
- 字符串比较：`=`、`!=`、`-z`（空串为真）、`-n`（非空为真）。

### 2. 条件判断 `test` / `[ ]` / `[[ ]]`
- `test 条件` ⇔ `[ 条件 ]` ⇔ `[[ 条件 ]]`，条件成立返回退出码 0，否则非 0。
- `[` 两边必须有空格；`[ ]` 里变量建议加引号 `"$var"`，避免空值/空格出错。
- **`[ ]` 与 `[[ ]]` 的区别（验收点）**：
  - `[` 是外部命令（test 的链接），`[[` 是 bash 关键字；
  - `[[ ]]` 支持正则匹配 `=~` 和 `&&`/`||`，`[ ]` 里 `>` `<` 要转义；
  - `[[ ]]` 里变量不分词、不做路径名展开，`[ ]` 里变量不加引号遇空格会拆词。
  - 本日 `grade.sh` 用 `[[ "$score" =~ ^[0-9]+$ ]]` 做数字校验，展示了 `[[ ]]` 的正则能力。

### 3. 文件判断
| 符 | 含义 | 符 | 含义 |
|---|---|---|---|
| `-e` | 路径存在 | `-f` | 普通文件 |
| `-d` | 目录 | `-s` | 文件非空 |
| `-r` | 可读 | `-w` | 可写 |
| `-x` | 可执行 | | |

### 4. 流程控制
- `if`/`elif`/`else`：`if [ 条件 ]; then ... elif [ 条件 ]; then ... else ... fi`，从上往下匹配。
- `case`：`case $var in 模式) ...;; 模式2) ...;; *) ...;; esac`，`;;` 结束分支，`*)` 兜底。
- `for`：`for i in ...; do ...; done` 或 `for ((i=1;i<=10;i++)); do ...; done`。
- `while`：`while [ 条件 ]; do ... done`，循环体必须改变条件变量否则死循环。
- `read -p "提示: " var` 读控制台输入。

---

## 二、脚本源码

### check_file.sh
```bash
#!/bin/bash
# 用法: ./check_file.sh <路径>
# 判断传入路径是普通文件、目录还是不存在（用 -f / -d / -e）
path="$1"

if [ -z "$path" ]; then
    echo "用法: $0 <路径>"
    exit 1
fi

if [ -f "$path" ]; then
    echo "【$path】是一个普通文件"
elif [ -d "$path" ]; then
    echo "【$path】是一个目录"
elif [ ! -e "$path" ]; then
    echo "【$path】不存在"
else
    echo "【$path】存在，但既不是普通文件也不是目录"
fi
```

### grade.sh
```bash
#!/bin/bash
# 用法: ./grade.sh  然后按提示输入分数
read -p "请输入分数: " score

# 简单校验：必须是纯数字（这里用 [[ ]] 的正则匹配 =~）
if ! [[ "$score" =~ ^[0-9]+$ ]]; then
    echo "输入错误：分数必须是 0-100 的整数"
    exit 1
fi

if [ "$score" -ge 90 ]; then
    echo "优秀"
elif [ "$score" -ge 80 ]; then
    echo "良好"
elif [ "$score" -ge 60 ]; then
    echo "及格"
else
    echo "不及格"
fi
```

### menu.sh
```bash
#!/bin/bash
# 用法: ./menu.sh  循环菜单，输入 0 退出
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
```

### loop.sh
```bash
#!/bin/bash
# 用法: ./loop.sh  for 打印 1-10，while 累加 1-100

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
```

---

## 三、真机运行记录（2026-12-19 15:00:28 CST，czy-VirtualBox / czy）

### 1) check_file.sh 三种输入 + 无参数
```
$ ./check_file.sh hello.sh
【hello.sh】是一个普通文件
$ ./check_file.sh .
【.】是一个目录
$ ./check_file.sh /this/path/does/not/exist
【/this/path/does/not/exist】不存在
$ ./check_file.sh   (无参数)
用法: ./check_file.sh <路径>
退出码=1
```

### 2) grade.sh 四个分数 + 非法输入
```
$ echo 95 | ./grade.sh
优秀
$ echo 85 | ./grade.sh
良好
$ echo 75 | ./grade.sh
及格
$ echo 50 | ./grade.sh
不及格
$ echo abc | ./grade.sh   (非法输入)
输入错误：分数必须是 0-100 的整数
退出码=1
```

### 3) menu.sh 菜单循环（选 1/2/3/0）
```
$ printf '1\n2\n3\n0\n' | ./menu.sh
========== 菜单 ==========
1) 查时间
2) 查磁盘
3) 查当前用户
0) 退出
===========================
2026年 12月 19日 星期六 15:00:29 CST
========== 菜单 ==========
1) 查时间
2) 查磁盘
3) 查当前用户
0) 退出
===========================
文件系统        大小  已用  可用 已用% 挂载点
tmpfs           392M  2.0M  390M    1% /run
/dev/sda2        59G   13G   44G   23% /
tmpfs           2.0G     0  2.0G    0% /dev/shm
tmpfs           5.0M  8.0K  5.0M    1% /run/lock
ai-roadmap      652G  124G  529G   19% /media/sf_ai-roadmap
tmpfs           392M  120K  392M    1% /run/user/1000
/dev/sr0         51M   51M     0  100% /media/czy/VBox_GAs_7.2.22
========== 菜单 ==========
1) 查时间
2) 查磁盘
3) 查当前用户
0) 退出
===========================
czy
========== 菜单 ==========
1) 查时间
2) 查磁盘
3) 查当前用户
0) 退出
===========================
已退出，再见！
```

### 4) loop.sh
```
$ ./loop.sh
=== for 循环打印 1 到 10 ===
1
2
3
4
5
6
7
8
9
10
=== while 循环累加 1 到 100 ===
1 到 100 的和 = 5050
```

---

## 四、验收对照

| 验收标准 | 结果 | 证据 |
|---|---|---|
| ① 4 个脚本全部跑通 | ✅ 真机通过 | 上面四节真实输出，退出码 0 |
| ② check_file.sh 三种输入正确 | ✅ 真机通过 | 文件/目录/不存在分别输出中文提示，无参数提示用法并 exit 1 |
| ③ 能说出 `[ ]` 与 `[[ ]]` 的一个区别 | ⏳ 待本人确认 | 笔记第 2 节已列三条区别；属知识点掌握，需本人复述 |

> 说明：①② 由 AI 经 SSH 真机采集验证；③ 是本人理解项，AI 代写笔记不等于本人掌握，留待蔡宗耀本人确认。

---

## 五、本次新增文件
- `week4/scripts/check_file.sh`
- `week4/scripts/grade.sh`
- `week4/scripts/menu.sh`
- `week4/scripts/loop.sh`
- `week4/day4-shell-advanced.md`（本笔记）

四个脚本均已 `chmod +x`（git mode 100755）。
