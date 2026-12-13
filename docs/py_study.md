# Python 学习笔记：从函数到工程化

> 学习顺序编排：函数与作用域 → 面向对象 → 异常 → 文件 → 模块与包 → 环境 → 数据进阶 → 工程化

---

## 目录

1. [函数与作用域](#一函数与作用域)
2. [面向对象](#二面向对象)
3. [异常处理](#三异常处理)
4. [文件操作](#四文件操作)
5. [模块与包](#五模块与包)
6. [环境与依赖](#六环境与依赖)
7. [数据与迭代进阶](#七数据与迭代进阶)
8. [工程化实践](#八工程化实践)
9. [速查表](#九速查表)

---

## 一、函数与作用域

### 1.1 常用内置函数

| 函数 | 作用 | 例子 |
|---|---|---|
| `len` / `sum` / `abs` / `round` | 长度 / 求和 / 绝对值 / 四舍五入 | `round(3.14159, 2)` → 3.14 |
| `max` / `min` | 最大 / 最小 | `max([3,1,5])` → 5 |
| `sorted(x, key=, reverse=)` | 排序，返回新列表 | `sorted(x, key=len)` |
| `reversed(x)` | 反转，返回迭代器 | `list(reversed([1,2]))` |
| `enumerate(x)` | 索引 + 值 | `for i, v in enumerate(lst)` |
| `zip(a, b)` | 拉链式配对 | `for x, y in zip(a, b)` |
| `map(f, x)` / `filter(f, x)` | 批量转换 / 筛选，返回迭代器 | `list(map(str, [1,2]))` |
| `any` / `all` | 有一个真 / 全部真 | `any([False, True])` → True |
| `isinstance(a, T)` | 类型判断（支持继承） | 优先于 `type()` |

```python
students = [("张三", 90), ("李四", 78)]
sorted(students, key=lambda s: s[1], reverse=True)   # 按分数降序
```

### 1.2 列表推导式

```python
nums = [1, 2, 3, 4, 5]
squares = [n * n for n in nums]              # [1, 4, 9, 16, 25]
evens   = [n for n in nums if n % 2 == 0]    # [2, 4]

{k: v for k, v in zip("ab", [1, 2])}         # 字典推导
{n for n in nums if n > 2}                   # 集合推导
```

**结构**：`[表达式 for 变量 in 可迭代对象 if 条件]`

> 坑：超过两层嵌套或条件过多，退回普通 for 循环，可读性优先。
> 直接喂给 `sum`/`max`/`any` 时用生成器表达式（圆括号）更省内存。

### 1.3 四种作用域（LEGB）

| 级别 | 名称 | 位置 |
|---|---|---|
| **L**ocal | 局部 | 当前函数内部 |
| **E**nclosing | 嵌套外层 | 外层函数内部 |
| **G**lobal | 全局 | 模块顶层 |
| **B**uilt-in | 内置 | `len`、`print` 等 |

```python
count = 0
def add():
    global count        # 改全局变量
    count += 1

def outer():
    n = 0
    def inner():
        nonlocal n      # 改外层函数变量
        n += 1
    inner()
    return n
```

> 要点：`global` 改模块级变量，`nonlocal` 改外层函数变量。函数尽量只操作自己的局部变量。

### 1.4 闭包

```python
def counter():
    n = 0
    def add():
        nonlocal n
        n += 1
        return n
    return add          # 返回函数本身，不是调用结果

c = counter()
c(), c(), c()           # 1 2 3
```

**三个条件**：有嵌套函数；内层用到外层变量；外层返回内层函数。

**价值**：不用定义类就能保存状态，是装饰器的基础。

> 坑：循环里创建闭包，所有内层函数共用同一个循环变量。用默认参数抓当前值：`def f(x=i): ...`

### 1.5 装饰器

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)                      # 保留原函数名和注释
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} 耗时 {time.perf_counter()-start:.3f}s")
        return result
    return wrapper

@timer                                # 等价于 work = timer(work)
def work(n):
    time.sleep(n)
```

**本质**：接收一个函数、返回一个新函数，`@` 是语法糖。

**带参数的装饰器**要三层：

```python
def repeat(times):           # 第 1 层：接收装饰器参数
    def decorator(func):     # 第 2 层：接收被装饰函数
        @wraps(func)
        def wrapper(*a, **kw):   # 第 3 层：真正的包装
            for _ in range(times):
                r = func(*a, **kw)
            return r
        return wrapper
    return decorator

@repeat(3)
def hello(): print("hi")
```

> 要点：`*args, **kwargs` 不能省（否则被装饰函数一有参数就报错）；`@wraps` 不能省（否则 `__name__` 变成 `wrapper`）。

### 1.6 类型注解

```python
def greet(name: str, times: int = 1) -> str:
    return f"你好，{name}" * times

age: int = 18
names: list[str] = ["张三"]
scores: dict[str, int] = {"语文": 90}
```

| 老写法（`typing`） | 新写法（3.9+/3.10+） | 含义 |
|---|---|---|
| `List[int]` | `list[int]` | 整数列表 |
| `Dict[str, int]` | `dict[str, int]` | 键 str 值 int |
| `Optional[str]` | `str \| None` | str 或 None |
| `Union[int, str]` | `int \| str` | 两者之一 |

> 要点：注解**运行时不生效**（`add("字符串")` 照样跑），只提供 IDE 提示、`mypy` 检查和文档价值。无返回值要写 `-> None`。

---

## 二、面向对象

### 2.1 类的定义与实例属性

```python
class Dog:
    def __init__(self, name, age=0):
        self.name = name        # 实例属性，每个对象一份
        self.age = age

    def bark(self):             # 实例方法
        return f"{self.name}：汪汪"
```

> 要点：`self` 就是当前对象，`d.bark()` 等价于 `Dog.bark(d)`。

### 2.2 类属性

```python
class Dog:
    species = "犬科"            # 类属性，所有实例共享
    def __init__(self, name):
        self.name = name
```

> 坑一：`d1.species = "x"` 不会改类属性，只是给 d1 加了同名实例属性（属性遮蔽）。要改必须 `Dog.species = "x"`。
> 坑二：**可变对象不能当类属性**，`items = []` 会被所有实例共享，须写 `self.items = []`。
> 用途：常量、全局配置、计数器。

### 2.3 三种方法

| | 第一个参数 | 装饰器 | 访问实例属性 | 用途 |
|---|---|---|---|---|
| 实例方法 | `self` | 无 | ✅ | 绝大多数业务逻辑 |
| 类方法 | `cls` | `@classmethod` | ❌ | 替代构造函数 |
| 静态方法 | 无 | `@staticmethod` | ❌ | 相关工具函数 |

```python
class Date:
    def __init__(self, y, m, d):
        self.y, self.m, self.d = y, m, d

    def show(self):                      # 实例方法
        return f"{self.y}-{self.m}-{self.d}"

    @classmethod
    def from_string(cls, s):             # 类方法：替代构造函数
        return cls(*map(int, s.split("-")))

    @staticmethod
    def is_leap(y):                      # 静态方法：工具函数
        return y % 4 == 0 and y % 100 != 0 or y % 400 == 0
```

> 口诀：要用对象数据 → 实例方法；要造对象 → 类方法；只是借地方放函数 → 静态方法。
> 类方法里用 `cls(...)` 而不是类名，继承后能返回子类实例。

### 2.4 继承

```python
class Animal:
    def __init__(self, name):
        self.name = name
    def eat(self):
        print(f"{self.name} 在吃")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)      # 先初始化父类部分
        self.breed = breed
```

> 要点：`super()` 按 MRO 查找父类，多继承下也正确；`isinstance(子类对象, 父类)` 为 True；Python 3 所有类默认继承 `object`。

### 2.5 方法重写

```python
class Dog(Animal):
    def eat(self):            # 同名即重写
        super().eat()         # 保留父类逻辑时先调
        print("还想吃肉")
```

> 坑：**Python 没有方法重载**。同名不同参数的多个定义，只有最后一个生效。

### 2.6 多重继承与 MRO

```python
class Flyable:
    def fly(self): print("会飞")
class Swimmable:
    def swim(self): print("会游")

class Duck(Flyable, Swimmable):
    pass

Duck.__mro__    # (Duck, Flyable, Swimmable, object)
```

> 要点：同名方法按括号内**从左到右**在 MRO 中查找，命中即停。
> 菱形继承时 `super()` 沿 MRO 走，保证共同祖先只初始化一次。
> 实践：少用多继承，需要组合能力用 **Mixin**（只提供单一能力、不带状态的小类）。

### 2.7 三种访问权限

| 写法 | 名称 | 实际效果 |
|---|---|---|
| `name` | 公开 | 无限制 |
| `_name` | 受保护 | 纯约定；`from module import *` 时不导入 |
| `__name` | 私有 | 名字改编为 `_ClassName__name`，仍可绕过 |

```python
class Person:
    def __init__(self):
        self.__salary = 8000

p._Person__salary    # 8000，能拿到，但不是真私有
```

> 要点：Python 靠约定不靠强制。`__` 真正的作用是防止子类意外覆盖、避免命名冲突。前后双下划线（`__name__`）是系统保留，别自创。

### 2.8 property（getter / setter）

```python
class Person:
    def __init__(self):
        self._age = 0

    @property
    def age(self):                 # 读 p.age
        return self._age

    @age.setter
    def age(self, v):              # 写 p.age = 20
        if not 0 <= v <= 150:
            raise ValueError("年龄不合理")
        self._age = v
```

> 要点：不要写 Java 式 `get_age()`，Python 用 `@property`。
> 核心价值：**接口不变，逻辑可加**——以后加校验，外部代码一行不用改。
> 只写 `@property` 不写 setter 就是只读属性；内部变量用 `_age` 避免无限递归。

### 2.9 魔法方法

| 方法 | 触发时机 |
|---|---|
| `__init__` | 创建对象后初始化 |
| `__str__` / `__repr__` | `print()` / 调试显示 |
| `__len__` | `len(obj)` |
| `__getitem__` / `__setitem__` | `obj[key]` / `obj[key] = v` |
| `__iter__` / `__next__` | 迭代 |
| `__contains__` | `x in obj` |
| `__eq__` / `__lt__` | `==` / `<`（可用于排序） |
| `__call__` | `obj()` |
| `__enter__` / `__exit__` | `with` 语句 |

```python
class Playlist:
    def __init__(self, songs): self.songs = songs
    def __len__(self):         return len(self.songs)
    def __getitem__(self, i):  return self.songs[i]
    def __str__(self):         return "、".join(self.songs)

pl = Playlist(["晴天", "稻香"])
len(pl); pl[0]; print(pl); [s for s in pl]     # 全部可用
```

> 要点：魔法方法只负责实现，**永远不要手调**。写 `len(obj)`，Python 自己找 `obj.__len__()`。
> 实现了 `__getitem__` 就自动支持切片和 `for`。

### 2.10 object 类

```python
class A: pass
A.__mro__                     # (A, object)
isinstance(A(), object)       # True
```

> 要点：`object` 提供 `__init__`、`__str__`、`__eq__`、`__hash__`、`__dict__` 等默认能力。
> 默认 `==` 比的是内存地址（是不是同一对象），要按内容比较必须重写 `__eq__`。
> **重写 `__eq__` 后实例变成不可哈希**，不能当 dict 的 key，除非同时定义 `__hash__`。

### 2.11 多态：标准多态 vs 鸭子多态

```python
# 标准多态：靠继承 + 重写
class Animal:
    def speak(self): raise NotImplementedError

class Dog(Animal):
    def speak(self): return "汪汪"
class Cat(Animal):
    def speak(self): return "喵喵"

def make_sound(a): print(a.speak())

# 鸭子多态：不要求继承，只要有这个方法
class Robot:
    def speak(self): return "哔哔"

make_sound(Robot())      # 哔哔，照样能跑
```

| | 标准多态 | 鸭子多态 |
|---|---|---|
| 前提 | 必须有共同父类 | 不要求继承关系 |
| 依据 | 是不是这个类型 | 有没有这个方法 |
| 错误暴露 | 早 | 晚（运行到才报错） |

> 价值：调用方只依赖抽象接口，加新子类不用改函数。
> 鸭子多态更自由，代价是错误发现晚，建议配类型注解 + `mypy`。

### 2.12 抽象类

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

    def describe(self):              # 普通方法可以有实现
        return f"面积 {self.area()}"

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14 * self.r ** 2

Shape()        # TypeError：抽象类不能实例化
```

> 要点：抽象类不能实例化，唯一用途是当父类；子类必须实现所有 `@abstractmethod`，漏一个就不能创建对象。
> 本质是一份**接口契约**，适合团队协作定义规范。

---

## 三、异常处理

### 3.1 错误与异常的区别

| 类型 | 发生时机 | 能否捕获 |
|---|---|---|
| 语法错误 `SyntaxError` | 编译阶段，代码没跑起来 | ❌ 当前文件捕获不到 |
| 运行时异常 `Exception` | 执行到某一步出错 | ✅ |
| 逻辑错误 | 跑完了但结果不对 | ❌ 不报错，靠测试发现 |

> 口诀：语法错误改代码，运行时异常做处理，逻辑错误靠测试。

### 3.2 常见异常类型

```
BaseException
├── SystemExit / KeyboardInterrupt / GeneratorExit   ← 裸 except 会误吞
└── Exception
    ├── TypeError / ValueError / AttributeError / NameError
    ├── LookupError → IndexError / KeyError
    ├── ArithmeticError → ZeroDivisionError
    └── OSError → FileNotFoundError / PermissionError
```

| 异常 | 触发条件 | 例子 |
|---|---|---|
| `TypeError` | 类型不对 | `"1" + 1` |
| `ValueError` | 类型对、值不对 | `int("abc")` |
| `KeyError` | 字典没有这个键 | `d["nokey"]` |
| `IndexError` | 下标越界 | `[1,2][5]` |
| `FileNotFoundError` | 文件不存在 | `open("nope.txt")` |
| `JSONDecodeError` | JSON 格式非法 | `json.loads("{'a':1}")` |
| `AttributeError` | 对象没这个属性 | `"abc".foo()` |

> 注意：`JSONDecodeError` 是 `ValueError` 的子类，`except ValueError` 也能抓到它，但不精准。
> 读 Traceback **从下往上看**：最后一行是异常类型和原因，往上是出错代码行，再往上是调用链。

### 3.3 try / except / else / finally

| 关键字 | 执行时机 |
|---|---|
| `try` | 永远执行 |
| `except` | 出错时，且只执行**第一个匹配**的 |
| `else` | 没出错时 |
| `finally` | 无论如何都执行 |

| 情况 | 执行顺序 |
|---|---|
| 没出错 | `try` → `else` → `finally` |
| 出错被捕获 | `try`（中断）→ 匹配的 `except` → `finally` |
| 出错未捕获 | `try`（中断）→ `finally` → 异常继续上抛 |

```python
try:
    with open("config.json", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    data = {}
except JSONDecodeError as e:
    print(f"第 {e.lineno} 行格式错误")
else:
    print("读取成功")            # 没出错才执行
finally:
    print("收尾")                # 一定执行
```

> 要点：**`try` 范围越小越好**，只包住真正会抛异常的几行，其余放 `else`。
> **`finally` 里不要写 `return`**：会覆盖返回值，还会吞掉正在传播的异常。
> 可以只写 `try...finally`（不写 except），用于"不处理错误但一定做清理"。

### 3.4 捕获多个异常与 `as e`

```python
try:
    port = int(config["port"])
except (KeyError, ValueError, TypeError) as e:
    print(f"{type(e).__name__}: {e}")
    port = 8000
```

> 要点：多个异常用**元组**，括号不能省。
> 匹配**自上而下、命中即停**，**子类必须写在父类前面**。
> `e` 的作用域只在 `except` 块内，出了块被自动删除；要留存就 `err = e`。
> 换异常类型但保留原因：`raise ConfigError("...") from e`。

### 3.5 raise 与异常传递

```python
def set_priority(p):
    if p not in ("high", "mid", "low"):
        raise ValueError(f"优先级不合法：{p}")
    return p
```

三种写法：`raise ValueError`（传类）、`raise ValueError("msg")`（传实例，推荐）、`raise`（在 except 里重新抛出）。

**异常传递**：函数里不处理，异常沿调用栈一层层往上抛，直到有人接住或到最外层打印 Traceback。

```python
def a(): raise ValueError("最里层出错")
def b(): a()                     # 没 try，异常穿过它继续上抛
def c():
    try:
        b()
    except ValueError as e:
        print("接住了：", e)
```

> 设计原则：**底层只管抛、不负责显示；顶层统一接住、翻译成人话。**
> 为什么不用 `return None`：`return None` 是建议可无视，`raise` 是强制的。

### 3.6 自定义异常

```python
class TodoError(Exception):
    """本项目所有业务异常的父类。"""

class TaskNotFoundError(TodoError):
    def __init__(self, task_id):
        self.task_id = task_id
        super().__init__(f"任务 {task_id} 不存在")

class StorageError(TodoError):
    """数据文件读写失败。"""
```

> 要点：必须继承 `Exception`（不要继承 `BaseException`）；重写 `__init__` 时要调 `super().__init__(提示语)`，否则 `print(e)` 是空的。
> 命名以 `Error` 结尾、PascalCase。
> **建一个基类让所有子类继承**，顶层一行 `except TodoError` 就能接住所有业务异常。

### 3.7 为什么不要写裸 except

裸 `except:` 等价于 `except BaseException:`，会吞掉：

- `KeyboardInterrupt` → Ctrl+C 失效，程序退不掉
- `SystemExit` → `sys.exit()` 失效
- `GeneratorExit` → 生成器/协程关闭信号被吞

```python
# ✅ 推荐
except KeyError:
    port = 8000
except ValueError:
    raise ConfigError("PORT 必须是数字")

# ✅ 兜底也要记录并抛出
except Exception as e:
    logger.exception("处理失败：order_id=%s", order_id)
    raise

# ❌ 绝对不要
except:
    pass
```

> 要点：兜底请写 `except Exception as e:`，并且**永远不要 `pass` 了事**——至少记日志或 `raise` 出去。

---

## 四、文件操作

### 4.1 路径与编码

**文本操作一律显式写 `encoding="utf-8"`。**

- 不写时用系统默认编码：Windows 中文版是 **GBK**，macOS/Linux 通常是 UTF-8
- 换台机器可能报 `UnicodeDecodeError: 'gbk' codec can't decode ...`

**相对路径是相对于"当前工作目录"，不是脚本所在目录：**

```python
# ❌ 换个目录运行就找不到文件
open("data/tasks.json")

# ✅ 用 __file__ 定位，与运行位置无关
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "tasks.json"
```

> `pathlib` 用 `/` 拼路径，自动处理 Windows 反斜杠，不会出现 `\t` 被当制表符。

### 4.2 open() 的模式

| 模式 | 含义 | 不存在 | 已存在 | 指针 |
|---|---|---|---|---|
| `"r"` | 只读（默认） | ❌ 报错 | 正常读 | 开头 |
| `"w"` | 只写 | ✅ 新建 | ⚠️ **立刻清空** | 开头 |
| `"a"` | 追加 | ✅ 新建 | ✅ 保留，末尾续写 | 末尾 |
| `"x"` | 独占创建 | ✅ 新建 | ❌ 报错 | 开头 |

加 `b` 为二进制（不能带 `encoding`），加 `+` 为可读写。

**`w` / `a` / `cp` 式覆盖的区别：**

- **`w`（覆盖写）**＝撕掉整页重写。**打开那一瞬间就清空**，即使还没写一个字
- **`a`（追加写）**＝在页面末尾续写。原内容一字不动，文件只会变长
- **`cp` 式覆盖**＝整份文件替换。不存在"文件先变空"的中间状态，原文件在被替换前始终完好

> 对 JSON 的影响：保存整个列表**必须用 `w`**。用 `a` 会拼成 `[...][...]`，`json.load` 直接报 `JSONDecodeError`。
> 适用场景：`w` 全量保存；`a` 日志、流水、审计；`cp` 部署、备份、批量替换。

### 4.3 读取文件的几种方式

```python
with open("notes.txt", encoding="utf-8") as f:
    text = f.read()          # 一次性读成字符串（小文件）
    # f.read(100)            # 读 n 个字符
    # f.readline()           # 读一行，到头返回 ''
    # f.readlines()          # 读成列表，含 \n

with open("big.log", encoding="utf-8") as f:
    for line in f:            # ✅ 最推荐：惰性读取，内存友好
        if "ERROR" in line:
            ...
```

> 要点：`read()` / `readlines()` 会把整个文件塞进内存，大文件会爆。
> 读完"到头"了再读是空的，需要 `f.seek(0)` 回到开头。
> 每行带 `\n`，用 `line.strip()` 或 `line.rstrip("\n")` 处理。

### 4.4 with 与上下文管理器

```python
with open("data/tasks.json", "r", encoding="utf-8") as f:
    content = f.read()
# 出了缩进块文件已自动关闭
```

等价于：

```python
f = open(...)
try:
    ...
finally:
    f.close()
```

> 为什么必须用：忘记关会耗尽句柄；出异常时 `close()` 根本执行不到。
> 能同时管多个资源：`with open(a) as fa, open(b) as fb:`
> 实现 `__enter__` 和 `__exit__` 的对象都能跟在 `with` 后面。

### 4.5 目录操作

| 写法 | 单级 | 多级 | 已存在时 |
|---|---|---|---|
| `Path("data").mkdir()` | ✅ | ❌ | ❌ 抛 `FileExistsError` |
| `Path("data").mkdir(exist_ok=True)` | ✅ | ❌ | ✅ 跳过 |
| `Path("a/b").mkdir(parents=True)` | ✅ | ✅ | ❌ 抛错 |
| `Path("a/b").mkdir(parents=True, exist_ok=True)` | ✅ | ✅ | ✅ 跳过 |

`os.makedirs("a/b/c", exist_ok=True)` 等价于 `parents=True + exist_ok=True`。

> 要点：`open(..., "w")` 能自动建**文件**，但**不能建目录**，目录不存在会报 `FileNotFoundError`。
> `exist_ok=True` 保证反复运行不报错（幂等）。
> 通用写法：`DATA_FILE.parent.mkdir(parents=True, exist_ok=True)`

### 4.6 JSON 读写

```python
import json

with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(tasks, f, ensure_ascii=False, indent=2)

with open(DATA_FILE, "r", encoding="utf-8") as f:
    tasks = json.load(f)
```

| 参数/函数 | 作用 |
|---|---|
| `ensure_ascii=False` | 不写则中文变 `\u4e70\u83dc` 转义 |
| `indent=2` | 缩进美化，方便阅读和 git diff |
| `json.dump(obj, f)` | 序列化并写入**文件对象** |
| `json.dumps(obj)` | 序列化并返回**字符串** |
| `json.load(f)` | 从**文件对象**读取并反序列化 |
| `json.loads(s)` | 从**字符串**反序列化 |

> 记法：带 `s` 的处理 String，不带的是文件 Stream。
> 三件套：`encoding="utf-8"` + `ensure_ascii=False` + `indent=2`。

### 4.7 数据「读 → 改 → 写」闭环

```
① 读：文件 → json.load → 内存 list[dict]
② 改：在内存里 append / 改字段 / 删除
③ 写：json.dump → 文件（"w" 全量覆盖）
```

```python
def add_task(title):
    tasks = load_tasks()              # ① 读
    tasks.append({"title": title})    # ② 改
    save_tasks(tasks)                 # ③ 写
```

> 要点：内存数据是唯一真相，文件只是快照。
> JSON 是纯文本结构，**没法"只改某一行"**，必须全量重写，所以用 `"w"`。
> **每个写操作后立刻保存**，否则退出内存就丢。

---

## 五、模块与包

### 5.1 模块与 import 三种写法

**一个 `.py` 文件就是一个模块**，模块名 = 文件名去掉 `.py`。

```python
import mytool                    # ① 用前缀访问
mytool.add(1, 2)

from mytool import add, PI       # ② 直接用
add(1, 2)

from mytool import *             # ③ 全导入（不推荐）

import mytool as mt              # ④ 别名
```

| 写法 | 适合 | 代价 |
|---|---|---|
| `import mod` | 大多数情况 | 每次写前缀 |
| `from mod import x` | 只用一两个名字、名字不常见 | 有重名覆盖风险 |
| `import mod as m` | 名字太长 | 无 |
| `from mod import *` | 基本不用 | 污染命名空间 |

> 要点：模块**只加载一次**，存在 `sys.modules` 缓存里，重复 import 不重复执行。
> 搜索顺序：内置模块 → `sys.path`（当前脚本目录 → `PYTHONPATH` → site-packages）。

### 5.2 `__name__ == "__main__"`

```
python mytool.py    →  __name__ == "__main__"     （直接执行）
import mytool       →  __name__ == "mytool"       （被当库引用）
```

```python
# mytool.py
def add(a, b):
    return a + b

if __name__ == "__main__":
    print(add(1, 2))       # 只有直接运行才执行，被 import 时跳过
```

> 执行时机：模块**顶层代码**在第一次被导入或执行时运行一遍；`__main__` 保护块只在直接运行时执行。
> 价值：一个文件两用（既能当库，又能自己跑测试）；防止别人 import 时被迫执行你的测试代码。
> `python -m 包.模块` 也会把 `__name__` 设为 `"__main__"`。

### 5.3 包与 `__init__.py`

```
grade_system/
├── main.py
└── utils/                 ← 包（文件夹）
    ├── __init__.py        ← 包的标志
    ├── text.py
    └── number.py
```

`__init__.py` 的四个作用：

1. **标记这个目录是包**（3.3+ 可省略，但常规项目建议保留）
2. **被首次导入时执行一次**，可放初始化代码、`__version__`
3. **定义对外接口（最实用）**：

```python
# utils/__init__.py
from .text import clean
from .number import average
__all__ = ["clean", "average"]      # 控制 from utils import * 的行为
```

4. 有些包只需要一个文件就够，那就别建包

> 要点：`import utils` **只执行 `__init__.py`**，不会自动加载子模块，除非里面写了 `from .text import ...`。
> 模块是文件，包是文件夹；`import utils.text` 后用 `utils.text.clean()`。

### 5.4 绝对导入 vs 相对导入

| | 起点 | 例子 |
|---|---|---|
| 绝对导入 | 项目根（`sys.path`） | `from utils.text import clean` |
| 相对导入 | 当前模块所在包 | `from .text import clean` |

```python
# 位于 utils/text.py 内部
from . import number          # . 当前包
from .number import average   # 同包的兄弟模块
from ..core import config     # .. 上一级
```

**硬限制**：相对导入只能用于"包内、被导入"的模块。直接运行带相对导入的文件会报：

```
ImportError: attempted relative import with no known parent package
```

解决：用 `python -m utils.text` 以包内模块方式运行，或从入口 `python main.py` 启动。

> 建议：PEP 8 推荐优先绝对导入；相对导入适合包内深层嵌套。

### 5.5 从"一个文件"到"一个包"的重构

**五步：**

1. **按职责分类画草图**：数据来源 / 纯计算 / 展示 / 入口 / 配置
2. **搬代码，一个函数一个函数挪**。原则：**计算模块不碰 I/O，只接受输入返回结果**
3. **写 `__init__.py` 定对外接口**（最重要的一步）
4. **改入口，顶层执行代码关进 `__main__`**。模块顶层只允许定义，不允许执行
5. **验收**：`python main.py`、`python -m 包.模块` 都能跑；检查有无循环导入、import 副作用

> 什么时候该拆：单文件超过 300~500 行；出现明显职责边界；有第二处需要复用其中一部分。
> 反例：几十行的小脚本别拆包，过度分包比不分包更糟。

---

## 六、环境与依赖

### 6.1 虚拟环境

**为什么必须用**：全局环境所有项目共用一份 Python，A 项目要 `flask 2.0`、B 项目要 `flask 3.0`，装一起必然打架。

```bash
python -m venv .venv               # 创建

source .venv/bin/activate          # 激活（macOS / Linux）
.venv\Scripts\activate             # 激活（Windows CMD）
.venv\Scripts\Activate.ps1         # 激活（Windows PowerShell）

deactivate                         # 退出
```

> 看到命令行前面出现 `(.venv)` 就表示激活成功。
> **铁律**：每个项目一个虚拟环境；`.venv/` 不提交到 git。

### 6.2 pip 与 requirements

```bash
pip install requests
pip install requests==2.31.0            # 指定版本
pip install -r requirements.txt         # 按清单安装
pip freeze > requirements.txt           # 导出当前环境
pip list / pip show requests            # 查看

# 国内加速
pip install 包名 -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 6.3 常见问题

**情况一：权限不足**

```
ERROR: Could not install packages due to an OSError: [WinError 5] 拒绝访问
```

原因：非管理员 CMD 没有权限写入 Python 安装目录的 `site-packages`。

```bash
pip install --user 包名                                   # 1. 装到用户目录
python -m venv .venv && .venv\Scripts\activate            # 2. 用虚拟环境（最规范）
# 3. 管理员身份运行（不推荐，只是把问题藏起来）
```

**情况二：`'pip' 不是内部或外部命令`**

不是权限问题，是 **PATH 没配**。解决：安装时勾选 "Add Python to PATH"，或用万能写法 `python -m pip install 包名`。

> 记：`WinError 5` 是权限 → `--user` 或虚拟环境；`不是内部或外部命令` 是 PATH → `python -m pip`。

---

## 七、数据与迭代进阶

### 7.1 浅拷贝与深拷贝

```python
import copy

a = [1, 2, [3, 4]]
b = a                      # 赋值：同一个对象，多一个名字
c = a.copy()               # 浅拷贝：外层新，内层共用
d = copy.deepcopy(a)       # 深拷贝：层层独立

a[2].append(5)
# b → [1, 2, [3, 4, 5]]
# c → [1, 2, [3, 4, 5]]   ← 内层被连带改了
# d → [1, 2, [3, 4]]      ← 完全不受影响
```

| 方式 | 说明 |
|---|---|
| `=` 赋值 | 不复制，两个名字指向同一份数据 |
| 浅拷贝 `copy()` / `[:]` / `list(a)` / `dict(a)` | 只复制第一层 |
| 深拷贝 `copy.deepcopy()` | 层层复制，彻底独立（慢、占内存） |

> 经典坑：`[[0] * 3] * 3` 得到的三行是同一个列表，改一行全变。正确写法 `[[0] * 3 for _ in range(3)]`。
> 判断：元素都是不可变类型时浅拷贝够用；**嵌套了可变对象就必须 deepcopy**。

### 7.2 迭代器与生成器

**可迭代对象**：能被 `for` 遍历的（列表、字符串、字典、文件），有 `__iter__`。
**迭代器**：真正吐元素的指针，同时有 `__iter__` 和 `__next__`。

```python
nums = [1, 2, 3]
it = iter(nums)        # 拿到迭代器
next(it)               # 1
next(it)               # 2
next(it)               # 3
next(it)               # StopIteration
```

**`for` 循环的真相**：`iter()` 拿迭代器 → 不停 `next()` → 捕获 `StopIteration` 结束。

```python
# 自定义迭代器
class Counter:
    def __init__(self, n):
        self.n, self.i = n, 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.i > self.n:
            raise StopIteration
        v = self.i
        self.i += 1
        return v

# 生成器：写迭代器最省事的方式
def counter(n):
    i = 1
    while i <= n:
        yield i        # 每次 next() 吐一个然后暂停在这
        i += 1
```

> 要点：迭代器**只能往前走，不能回头**，用完就空；重新遍历要重新 `iter()`。
> 生成器表达式 `(x*2 for x in nums)` 比列表推导式省内存。

### 7.3 正则 re 够用速查

正则表达式是“用一种小型语言描述字符串模式”。日常开发够用即可，不必背完整语法。

```python
import re
```

**常用函数：**

| 函数 | 作用 | 返回 |
|---|---|---|
| `re.search(p, s)` | 在任意位置找第一个匹配 | `Match` 或 `None` |
| `re.match(p, s)` | 只从开头匹配 | `Match` 或 `None` |
| `re.fullmatch(p, s)` | 整串完全匹配 | `Match` 或 `None` |
| `re.findall(p, s)` | 找出所有匹配 | 字符串/元组列表 |
| `re.sub(p, repl, s)` | 替换匹配内容 | 新字符串 |
| `re.split(p, s)` | 按模式切分 | 列表 |
| `re.compile(p)` | 预编译Pattern，循环里用更快 | `Pattern` |

**常用元字符：**

| 写法 | 含义 |
|---|---|
| `\d` / `\D` | 数字 / 非数字 |
| `\w` / `\W` | 字母数字下划线 / 非 |
| `\s` / `\S` | 空白 / 非空白 |
| `.` | 任意字符（默认不含换行） |
| `^` / `$` | 开头 / 结尾 |
| `*` / `+` / `?` | 0+ / 1+ / 0或1次 |
| `{m,n}` | 重复 m 到 n 次 |
| `[abc]` / `[^abc]` | 字符集合 / 排除 |
| `()` | 分组，可用 `group(1)` 取值 |
| `\|` | 或 |

**实践例子：**

```python
# 1）归一化空白：压缩连续空白 + 去首尾（项目里已用）
title = re.sub(r"\s+", " ", "  买  牛奶  ").strip()   # "买 牛奶"

# 2）提取所有数字
re.findall(r"\d+", "订单 12 金额 345 元")              # ['12', '345']

# 3）分组提取
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "日期 2026-12-13")
m.group(1), m.group(2), m.group(3)                    # ('2026', '12', '13')

# 4）贪婪 vs 非贪婪
re.findall(r"<.*>", "<a><b>")       # ['<a><b>']  贪婪
re.findall(r"<.*?>", "<a><b>")      # ['<a>', '<b>'] 非贪婪
```

**常用标志：**

```python
re.search("abc", "ABC", re.I)       # 忽略大小写
re.findall("^日志", text, re.M)     # 多行模式，^ 匹配每行开头
re.sub("<.*?>", "", html, flags=re.S)  # . 也匹配换行
```

> 要点：模式里的 `\d`、`\s` 前面要加 `r` 前缀写原始字符串，否则 Python 会先解释反斜杠。
> 复杂正则可读性差，能写清楚的字符串处理就别硬上正则。
> 本项目在 `todo/advanced.py` 的 `normalize_title()` 中用 `re.sub(r"\s+", " ", title).strip()` 归一化任务标题。

---

## 八、工程化实践

### 8.1 logging 五个级别

| 级别 | 数值 | 用途 |
|---|---|---|
| `DEBUG` | 10 | 调试细节：变量值、内部状态 |
| `INFO` | 20 | 正常关键动作："新增任务 #3" |
| `WARNING` | 30 | 有点不对但能跑 |
| `ERROR` | 40 | 操作失败 |
| `CRITICAL` | 50 | 程序无法继续 |

**规则**：只输出级别 ≥ 设定级别的日志。

> 最大的坑：**默认级别是 `WARNING`**，所以 `logging.info()` / `logging.debug()` 默认看不到，必须 `setLevel(logging.DEBUG)`。

### 8.2 logging 四个组件

```
Logger（记录器，要不要记）
   ├─ Handler A（去哪：控制台） ─ Formatter（长什么样）
   └─ Handler B（去哪：文件）   ─ Formatter
```

- **Logger**：调 `logger.info()` 的对象，按级别过滤
- **Handler**：决定去哪（`StreamHandler` 控制台、`FileHandler` 文件、`RotatingFileHandler` 自动切分）
- **Formatter**：决定格式，用 `%(字段)s`

常用字段：`%(asctime)s` `%(levelname)s` `%(name)s` `%(message)s` `%(filename)s` `%(lineno)d`

### 8.3 实战配置（控制台与文件不同级别）

```python
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE = LOG_DIR / "app.log"

_FORMAT = logging.Formatter(
    "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

def setup_logging(level: int = logging.DEBUG) -> logging.Logger:
    logger = logging.getLogger("todo")
    if logger.handlers:                      # 防止重复添加 Handler
        return logger

    logger.setLevel(level)                   # 总闸：放行 DEBUG 及以上

    console = logging.StreamHandler()
    console.setLevel(logging.INFO)           # 终端只看 INFO 以上，避免刷屏
    console.setFormatter(_FORMAT)

    fh = RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    fh.setLevel(logging.DEBUG)               # 文件里全记
    fh.setFormatter(_FORMAT)

    logger.addHandler(console)
    logger.addHandler(fh)
    return logger
```

**原理**：`logger.debug()` 先过 Logger 总闸（≥ DEBUG 通过），再过两个 Handler 的闸——控制台那道（≥ INFO）拦下，文件那道（≥ DEBUG）放行。**终端干净，文件完整。**

> 三个易踩点：
> ① `if logger.handlers: return` 必须加，否则重复输出多遍
> ② 模块内用 `logger = logging.getLogger(__name__)`
> ③ **不要用 f-string 拼日志**：`logger.info("新增 %s", task_id)`，惰性格式化性能更好
> 约定：**结果用 `print`（stdout），过程用 `logger`（stderr / 文件）**

### 8.4 argparse 基础用法

```python
import argparse

parser = argparse.ArgumentParser(prog="todo", description="命令行待办事项工具")
parser.add_argument("title", help="任务内容")                 # 位置参数（必填）
parser.add_argument("-n", "--num", type=int, default=1)      # 可选参数
parser.add_argument("--level", choices=["high", "mid", "low"])
args = parser.parse_args()
```

> 要点：位置参数（不带 `-`）必须传；可选参数不传用 `default`；`type=int` 自动转换，失败自动报错；`-h` / `--help` 自动生成，`description` 和 `help` 的文字会出现在帮助里。

### 8.5 argparse 子命令

```python
parser = argparse.ArgumentParser(prog="todo", description="一个命令行待办事项工具")
sub = parser.add_subparsers(dest="command", required=True)

p_add = sub.add_parser("add", help="添加一条任务")
p_add.add_argument("title", help="任务内容")

sub.add_parser("list", help="列出全部任务")

p_done = sub.add_parser("done", help="把任务标记为已完成")
p_done.add_argument("id", type=int, help="任务 id")
```

```python
def main() -> int:
    logger = setup_logging()
    args = build_parser().parse_args()

    try:
        if args.command == "add":
            task = add_task(args.title)
            logger.info("新增任务 #%d：%s", task["id"], task["title"])
            print(f"✅ 已添加 #{task['id']}")
        elif args.command == "list":
            tasks = list_tasks()
            logger.debug("列出 %d 条任务", len(tasks))
            for t in tasks:
                print(f"[{'✔' if t['done'] else ' '}] {t['id']}. {t['title']}")
        elif args.command == "done":
            complete_task(args.id)
            logger.info("完成任务 #%d", args.id)
    except TodoError as e:
        logger.error("%s", e)
        print(f"❌ {e}")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())      # 用返回值当退出码：成功 0，失败非 0
```

> 要点：`dest="command"` 把子命令名存进 `args.command`，用 `if/elif` 分发；`required=True` 保证不写子命令直接报错。

### 8.6 可交付项目的标准结构

```
todo_project/
├── todo/                    # 包：全部业务代码
│   ├── __init__.py          # 门面：对外接口 + 版本号
│   ├── models.py            # 数据模型
│   ├── storage.py           # JSON 读写
│   ├── service.py           # 业务逻辑
│   ├── errors.py            # 自定义异常
│   └── logger.py            # 日志配置
├── data/tasks.json          # 示例数据（要提交）
├── logs/                    # 运行日志（*.log 被忽略）
├── tests/test_storage.py    # 测试
├── main.py                  # 入口：只做解析 + 调用 + 打印
├── requirements.txt         # 依赖清单
├── README.md                # 陌生人看的第一份文件
└── .gitignore
```

**七个要素**：包（装代码）、入口（薄薄一层）、依赖文件、README、`.gitignore`、示例数据、测试。

**`.gitignore` 模板：**

```
.venv/
__pycache__/
*.py[cod]
logs/*.log
.env
.idea/
.vscode/
.DS_Store
```

> 注意：`data/` **不要**忽略（示例数据要提交），`logs/*.log` 必须忽略。

**README 结构**：项目简介 → 功能列表 → 环境要求 → 快速开始（命令）→ 使用示例 → 目录结构 → 开发/测试。

> README 的验收标准：一个没看过项目的人，只看 README 能不能跑起来。

### 8.7 复现别人项目的四步

```bash
# 1. 拿到代码
git clone https://github.com/xxx/todo_project.git
cd todo_project

# 2. 建独立环境
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate

# 3. 装依赖
pip install -r requirements.txt

# 4. 运行
python main.py list
```

| 步骤 | 解决什么 | 不做会怎样 |
|---|---|---|
| `clone` | 拿到代码 | 没代码 |
| `venv` | 隔离依赖 | 版本冲突，污染全局 |
| `pip install -r` | 补齐第三方库 | `ModuleNotFoundError` |
| `run` | 验证能跑 | 不知道装没装对 |

> 第 0 步是读 README——四条命令都该写在里面，不需要猜。

### 8.8 复盘方法

1. **合上教程从零默写**（最有效）：新建空目录，不看笔记把项目搭一遍，卡住的地方就是没懂的地方
2. **费曼式自述**：用自己的话讲一遍，判断标准是不能用"就是那个""大概是这样"
3. **错题本**：按错误类型归类，每类记"原因 + 修法"
4. **验收标准自检表**：把每天的"做到什么算完成"逐条打勾
5. **`git log --oneline --since="7 days ago"`**：看这周改了什么，哪个 commit 最难写
6. **写 README 反推**：能给陌生人写清运行步骤，说明真懂了

---

## 九、速查表

### 9.1 三种方法

| | 第一个参数 | 装饰器 | 访问实例属性 | 用途 |
|---|---|---|---|---|
| 实例方法 | `self` | 无 | ✅ | 业务逻辑 |
| 类方法 | `cls` | `@classmethod` | ❌ | 替代构造函数 |
| 静态方法 | 无 | `@staticmethod` | ❌ | 工具函数 |

### 9.2 拷贝方式

| 方式 | 外层 | 内层（嵌套可变对象） |
|---|---|---|
| `=` 赋值 | 共用 | 共用 |
| `copy()` / `[:]` / `list()` | 新对象 | 共用 |
| `deepcopy()` | 新对象 | 新对象 |

### 9.3 open 模式

| 模式 | 不存在 | 已存在 | 指针 |
|---|---|---|---|
| `r` | 报错 | 读 | 开头 |
| `w` | 新建 | **清空** | 开头 |
| `a` | 新建 | 追加 | 末尾 |
| `x` | 新建 | 报错 | 开头 |

### 9.4 logging 级别

| 级别 | 数值 |
|---|---|
| DEBUG | 10 |
| INFO | 20 |
| WARNING | 30（默认门槛） |
| ERROR | 40 |
| CRITICAL | 50 |

### 9.5 import 写法

| 写法 | 用法 | 适合 |
|---|---|---|
| `import mod` | `mod.func()` | 通用 |
| `from mod import func` | `func()` | 少量名字 |
| `import mod as m` | `m.func()` | 名字长 |
| `from mod import *` | — | 避免使用 |

### 9.6 高频错误对照

| 报错 | 原因 | 修法 |
|---|---|---|
| `ModuleNotFoundError: todo` | 在错误目录运行 / 缺 `__init__.py` | 在项目根目录运行 |
| `UnicodeDecodeError: 'gbk'` | 没写 `encoding="utf-8"` | 所有 open 都加上 |
| `JSONDecodeError` | 用 `"a"` 追加写 JSON | 改用 `"w"` 全量覆盖 |
| 日志看不到 INFO | 默认级别是 WARNING | `setLevel(logging.DEBUG)` |
| `attempted relative import` | 直接运行了带相对导入的文件 | 用 `python -m 包.模块` |
| `FileNotFoundError: data/tasks.json` | 目录不存在 | 先 `mkdir(parents=True, exist_ok=True)` |
| 日志重复输出 | 重复添加 Handler | `if logger.handlers: return` |

### 9.7 常用命令

```bash
python -m venv .venv                        # 建虚拟环境
source .venv/bin/activate                   # 激活（Win: .venv\Scripts\activate）
pip install -r requirements.txt             # 装依赖
pip freeze > requirements.txt               # 导出依赖
python -m pip install --user 包名            # 权限不足时
git clone <url> && cd <dir>                 # 拿代码
git tag v0.1 && git push --tags             # 打标签
```

---

> **总纲**：函数技巧省代码（推导式 + 闭包 + 装饰器）→ 类是模板（属性 + 方法 + 继承 + 多态）→ 异常分层处理 → 文件读写走"读→改→写"闭环 → 模块与包组织结构 → venv 隔离环境 → logging 记录过程 → argparse 提供入口 → README + requirements 让别人能跑起来。
