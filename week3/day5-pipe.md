# 管道 / 查找 / 打包 / 软链接（W3 D5）

> 日期：2026-12-15 ｜ 环境：Ubuntu 24.04.5 LTS 虚拟机（用户 czy，家目录 /home/czy）｜ 参考：尚硅谷 Linux P36–P40、P47–P49
> 练习目录：`~/linux-practice/`（不在仓库内，避免污染）｜ 所有命令均在真机实际执行，输出为真实回显

## 一、造练习数据：seq + for 循环

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 1 | `seq 100 > ~/linux-practice/log1.txt` | 生成 1–100 每行为一个数字，重定向写入文件 | 造连续数字的测试文件 |
| 2 | `for i in 2 3; do echo "line $i" > ~/linux-practice/log$i.txt; done` | 循环生成 log2.txt / log3.txt | 批量生成有规律的文件 |

实操输出（head -5 / tail -3 验证 log1.txt）：

```
1
2
3
4
5
...
98
99
100
```

```
$ cat ~/linux-practice/log2.txt ~/linux-practice/log3.txt
line 2
line 3
```

> `seq 100` 生成 1 到 100，配合 `>` 一次写入 100 行；`for` 循环里的 `$i` 会在每次迭代时展开成 2、3。

## 二、内容过滤：grep 与 grep -n

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 3 | `wc -l log1.txt` | 统计文件行数 | 数行数 |
| 4 | `grep "50" log1.txt` | 找出含 "50" 的行 | 按内容过滤 |
| 5 | `grep -n "50" log1.txt` | `-n` 带行号输出 | 要定位在第几行时 |

真机输出：

```
$ wc -l log1.txt
100 log1.txt

$ grep "50" log1.txt
50

$ grep -n "50" log1.txt
50:50
```

> `50:50` 的含义：冒号前是行号 50，冒号后是这一行的内容 "50"。

## 三、管道 `|`：把上游输出交给下游

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 6 | `cat log1.txt \| grep "5" \| wc -l` | 三个命令串联：先输出内容，再过滤含 5 的行，再数行数 | 多步处理不用落地临时文件 |
| 7 | `sort log1.txt \| uniq -c \| head` | 排序 → 去重计数 → 取前 10 行 | 统计每行出现次数 |

真机输出：

```
$ cat log1.txt | grep "5" | wc -l
19

$ sort log1.txt | uniq -c | head
      1 1
      1 10
      1 100
      1 11
      1 12
      1 13
      1 14
      1 15
      1 16
      1 17
```

> 关键理解：① 管道 `|` 把前一个命令的**标准输出**接到后一个命令的**标准输入**。`grep "5"` 除了 50，还匹配到 5、15、25…95 等，共 19 行。② `sort` 是**按字典序**排的，所以 1、10、100、11、12 排在一起；③ `uniq -c` 只合并**相邻**重复行，所以必须先 `sort` 才能正确计数——这里每行都是唯一的，前面都是 `1`。`cat log1.txt | grep ...` 也可简写成 `grep ... log1.txt`。

## 四、按属性查找：find

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 8 | `find ~/linux-practice -name "*.txt"` | 在目录树里按**文件名**找 | 找某个文件在哪 |
| 9 | `find . -type f -size +1k` | 按**大小**找（`-type f` 只找普通文件，`+1k` 大于 1KB） | 找大文件 |

真机输出：

```
$ find ~/linux-practice -name "*.txt"
/home/czy/linux-practice/log3.txt
/home/czy/linux-practice/log2.txt
/home/czy/linux-practice/log1.txt

$ find . -type f -size +1k
（第一次为空：log1.txt 只有 292 字节，不到 1k）
```

造一个大文件后重跑，`-size +1k` 命中：

```
$ seq 10000 > log-big.txt
$ find . -type f -size +1k
./log-big.txt

$ ls -l log1.txt log-big.txt
-rw-rw-r-- 1 czy czy   292 12月 15 19:53 log1.txt
-rw-rw-r-- 1 czy czy 48894 12月 15 19:56 log-big.txt
```

> **find 找文件（按名字/大小/时间/类型），grep 找内容（按文件内容过滤）**——这是两者最核心的区别。

## 五、打包压缩：tar

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 10 | `tar -zcvf practice.tar.gz linux-practice` | 打包并用 gzip 压缩 | 备份/传输整个目录 |
| 11 | `tar -tf practice.tar.gz` | 只查看包里有哪些文件，不解压 | 解压前先确认内容 |
| 12 | `tar -zxvf ~/practice.tar.gz -C /tmp` | 解压到指定目录 `/tmp` | 还原到别处 |

真机输出：

```
$ cd ~ && tar -zcvf practice.tar.gz linux-practice
linux-practice/
linux-practice/log3.txt
linux-practice/log2.txt
linux-practice/log1.txt

$ tar -tf practice.tar.gz
linux-practice/
linux-practice/log3.txt
linux-practice/log2.txt
linux-practice/log1.txt

$ tar -zxvf ~/practice.tar.gz -C /tmp
linux-practice/
linux-practice/log3.txt
linux-practice/log2.txt
linux-practice/log1.txt

$ ls /tmp/linux-practice
log1.txt  log2.txt  log3.txt
```

> 参数记忆：**z**=gzip 压缩、**c**=create 创建、**x**=extract 解压、**v**=verbose 显示过程、**f**=file 指定文件名、**-C**=解压到指定目录（只在解压时用）。打包时是 `-zcvf`，解压时把 `c` 换成 `x` 变成 `-zxvf`。

## 六、软链接：ln -s

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 13 | `ln -s ~/linux-practice ~/lp` | 创建软链接（相当于 Windows 快捷方式） | 给长路径起短别名 |
| 14 | `ls -l ~/lp` | 查看链接指向 | 确认 link -> 目标 |
| 15 | `rm ~/lp` | 删除**链接本身** | 删链接，不删目标 |

真机输出：

```
$ ln -s ~/linux-practice ~/lp
$ ls -l ~/lp
lrwxrwxrwx 1 czy czy 24 12月 15 19:53 /home/czy/lp -> /home/czy/linux-practice

$ head -2 ~/lp/log1.txt     # 通过链接读取，跟读原目录一样
1
2

$ rm ~/lp                   # 只删链接
$ ls -d ~/linux-practice && wc -l ~/linux-practice/log1.txt
/home/czy/linux-practice
100 /home/czy/linux-practice/log1.txt    # 原目录和文件完好无损
```

> ① 开头的 `l` 表示这是一个软链接（link），`->` 后面是它指向的目标。② 删软链接**不影响**原文件——`rm ~/lp` 之后原目录还在、100 行没变。③ ⚠️ 注意：`rm ~/lp`（不带斜杠）删的是链接；**不要写 `rm -rf ~/lp/`**，带斜杠会进入目标目录删里面的真实文件。

## 七、历史命令与时间

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 16 | `history \| tail -20` | 显示最近 20 条历史命令 | 找回之前敲过的命令 |
| 17 | `date` | 显示完整日期时间 | 看当前时间 |
| 18 | `date +%Y-%m-%d` | 按指定格式输出日期 | 给文件名加日期 |

交互式终端真机输出：

```
$ echo aaa
$ echo bbb
$ echo ccc
$ history | tail -5
   59  groups
   60  echo aaa
   61  echo bbb
   62  echo ccc
   63  history | tail -5

$ date
2026年 12月 15日 星期二 19:53:03 CST

$ date +%Y-%m-%d
2026-12-15
```

> `!n` 可以重新执行第 n 条历史命令（如 `!61` 会重跑 echo bbb），`!!` 重跑上一条，`Ctrl+R` 按关键字搜索历史。
> 常见格式：`%Y` 四位年、`%m` 两位月、`%d` 两位日；`%Y%m%d` 不带分隔符，常用于备份文件名：

```
$ echo backup-$(date +%Y%m%d).tar.gz
backup-20261215.tar.gz
```

## 八、补充：重定向与 tee（知识点覆盖）

| # | 命令 | 作用 | 什么时候用 |
|---|---|---|---|
| 19 | `wc -l < log1.txt` | 输入重定向 `<`，把文件内容作为命令输入 | 省掉文件名参数 |
| 20 | `echo "hello tee" \| tee tee-demo.txt` | `tee` 同时输出到屏幕和文件 | 既要看到又要存下来 |

真机输出：

```
$ wc -l < log1.txt
100

$ echo "hello tee" | tee tee-demo.txt
hello tee          # 屏幕显示
$ cat tee-demo.txt
hello tee          # 同时写进了文件
```

> 回顾 D4：`>` 覆盖、`>>` 追加；今天补上 `<`（输入重定向）和 `tee`（屏幕+文件双写）。`tee -a` 表示追加。

## 九、验收自测（不看笔记能答出来）

- **① `grep + 管道 + wc` 组合**：`cat log1.txt | grep "5" | wc -l` → 19；管道把上游输出接到下游输入，不用临时文件。
- **② find 按名字找文件**：`find ~/linux-practice -name "*.txt"` 找全部 txt；`find . -type f -size +1k` 按大小找。
- **③ 打包并解压到指定目录**：`tar -zcvf practice.tar.gz linux-practice` 打包，`tar -zxvf ~/practice.tar.gz -C /tmp` 解压到 /tmp。
- **④ 删软链接是否影响原文件**：不影响。`rm ~/lp` 只删链接，原目录 `~/linux-practice` 的 100 行完好；但要避免 `rm -rf ~/lp/` 这种带斜杠的写法。
