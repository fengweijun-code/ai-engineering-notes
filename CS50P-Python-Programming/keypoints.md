# CS50P Key Points

> 参考课程：Harvard CS50 · [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/)（Week 0 – Week 9 核心结论速查）

---

## Week 0 · Functions, Variables

1. **`input()` 永远返回 `str`**
   - 直接相加会变成字符串拼接（`"1" + "2" == "12"`）；算术前先 `int()` / `float()`，清洗文本常链式写 `input(...).strip().title()`。
2. **`print` 参数与数字格式化**
   - 默认 `sep=" "`、`end="\n"`；同行拼接改 `end=""`；千分位用 `f"{z:,}"`，控制小数位用 `round(z, 2)` 或 `f"{z:.2f}"`。
3. **函数结构与 `return`**
   - 用 `main()` 把主逻辑放文件顶部、辅助函数放下方（最后调用 `main()`）更易读；需要复用计算结果时用 `return`，不要只 `print`。

---

## Week 1 · Conditionals

1. **互斥分支用 `if / elif / else`，少问多余问题**
   - 连续独立 `if` 会把每条都判断一遍；`elif` 命中即停；区间判断支持 Python 链式比较（如 `90 <= score <= 100`）。
2. **`=` 是赋值，`==` 才是相等比较**
   - 简单不等直接写 `x != y`，比 `x < y or x > y` 更简洁。
3. **Pythonic 布尔返回与 `match`**
   - 布尔函数直接 `return n % 2 == 0`，不必写 `if ... return True else return False`；多值分支可用 `match / case "A" | "B":` + `case _:` 兜底。

---

## Week 2 · Loops

1. **0-based 计数与匿名变量 `_`**
   - 循环计数习惯从 `0` 开始（`i = 0; while i < 3`）；循环体不用迭代变量时用 `_` 占位（`for _ in range(3):`）。
2. **`while True` 输入校验范式**
   - 不断提示直到输入合法，用 `break` 或在函数内直接 `return` 退出循环。
3. **遍历 `dict` 与 `list[dict]`**
   - `for k in d:` 默认遍历**键**；多字段记录用列表套字典表达，缺失字段显式存 `None`。

---

## Week 3 · Exceptions

1. **语法错误 vs 运行时异常**
   - `SyntaxError` 是代码没写对（运行前报错，需自己修）；`ValueError`、`NameError` 等运行时异常通过 `try / except` 防御处理。
2. **`try` 块最小化 + `else` 承接正常逻辑**
   - `try` 里只放最可能失败的那一行（如 `x = int(...)`），后续依赖 `x` 的代码放 `else:`，避免赋值未成功引发 `NameError`。
3. **精准捕获与 `pass`**
   - 只捕获具体异常（如 `except ValueError:`）；不想反复打印报错提示、直接静默重试时用 `pass`；`try` 里 `return` 可一步退出循环和函数。

---

## Week 4 · Libraries

1. **`import` 方式与原地操作陷阱**
   - `import random` 避免命名冲突，`from random import choice` 调用更短；注意 `random.shuffle(cards)` 是**原地修改**，返回 `None`。
2. **命令行参数 `sys.argv` 与切片**
   - `sys.argv[0]` 是脚本名，用户输入从 `sys.argv[1]` 开始；遍历全部参数用 `sys.argv[1:]`，参数错误尽早用 `sys.exit("...")` 退出，让错误检查与主逻辑分离。
3. **第三方包 & API / JSON**
   - 第三方包通过 `pip install <pkg>` 从 PyPI 安装；`requests.get(url).json()` 直接把 JSON 响应转为 Python 字典/列表，美化查看结构用 `json.dumps(obj, indent=2)`。

---

## Week 5 · Unit Tests

1. **入口保护 `if __name__ == "__main__":`**
   - 模块顶部封装 `main()` 并加该守卫，测试文件 `import` 被测函数时才不会误触发主程序。
2. **测试返回值，而不是副作用**
   - 只 `print()` 不 `return` 的函数返回 `None`，难以断言；把核心逻辑改为 `return` 值，把 `print()` 留在 `main()`。
3. **`pytest` 拆组测试与目录组织**
   - 同一测试函数内首个 `assert` 失败会中止后续断言，应按正数/负数/零等拆成多个 `test_*` 函数；校验预期异常用 `with pytest.raises(TypeError):`；测试目录里放空 `__init__.py` 后可直接 `pytest test` 运行整包测试。

---

## Week 6 · File I/O

1. **一律用 `with open(...)` 管理文件**
   - 自动关闭文件句柄；`"w"` 覆盖写入、`"a"` 追加写入（需手动加 `\n`）；逐行读取用 `.rstrip()` 去掉行尾换行符避免打印空行。
2. **字典列表排序用 `key=lambda`**
   - `sorted(students, key=lambda s: s["name"])` 按指定字段排序，免写一次性命名函数。
3. **用 `csv` 标准库替代手写 `.split(",")`**
   - 字段里出现带引号的逗号（如 `"Number Four, Privet Drive"`）会把 `.split(",")` 拆坏；优先用带表头的 `csv.DictReader` / `csv.DictWriter`，对列顺序变化更稳健；图片等二进制文件用 `PIL`（Pillow）读写。

---

## Week 7 · Regular Expressions

1. **原始字符串 `r"..."` 与首尾锚点 `^` / `$`**
   - 正则一律加 `r` 前缀（避免 `\` 被 Python 提前转义）；做完整格式校验必须加 `^` 和 `$`，否则字符串里夹带合法子串也会匹配通过。
2. **高频元字符与标志位**
   - `.`（任意非换行）、`*`（0+）、`+`（1+）、`?`（0/1）、`{m,n}`、`[^@]`（取反集合）、`\w`（`[a-zA-Z0-9_]`）、`\d`（数字）、`\s`（空白）；忽略大小写传 `re.IGNORECASE`。
3. **捕获组、`(?:...)` 与海象运算符 `:=`**
   - `(...)` 按左括号顺序捕获（`matches.group(1)` 起），仅分组不捕获写 `(?:...)`；`if matches := re.search(...):` 可一步完成赋值与判空；替换清洗用 `re.sub(pattern, repl, string)`。

---

## Week 8 · Object-Oriented Programming

1. **`tuple` / `list` / `dict` / `class` 选型**
   - `tuple` 不可变（适合防御性返回多值）；需要把**数据 + 校验规则 + 专属方法**封装在一起时用 `class`。
2. **`@property` 与 `@<attr>.setter` 守住数据边界**
   - 只在 `__init__` 里校验挡不住外部 `obj.house = "invalid"` 篡改；用属性 getter/setter 统一拦截读写，真实底层属性按约定加单下划线（`self._house`）。
3. **类方法、继承与运算符重载**
   - `@classmethod` 接收类 `cls`（适合无需先实例化就能调用的工厂方法如 `Student.get()` 或单例类如 `Hat.sort()`）；子类通过 `super().__init__(...)` 复用父类初始化（Python 异常体系本身也是继承树）；重载 `+` 等运算符实现 `__add__(self, other)`。

---

## Week 9 · Et Cetera

1. **`set`、`global` 与常量约定**
   - 去重直接用 `set()`；函数内给全局变量重新赋值必须声明 `global`（否则报 `UnboundLocalError`），工程上更推荐用类封装状态；Python 无真常量，靠全大写 `ALL_CAPS` 约定。
2. **类型注解、Docstring 与 `argparse`**
   - Type Hints（`n: int -> str`）供 `mypy` 静态检查，运行时不会自动报错；用三引号 Docstring 规范记录参数/返回值；多选项命令行工具用 `argparse` 替代手写 `sys.argv` 判断（自动生成 `--help` 与默认值）。
3. **解包（`*` / `**`）与 `*args` / `**kwargs`**
   - 调用侧 `*list` 拆为位置参数、`**dict` 拆为关键字参数；定义侧 `*args` 收集为 `tuple`、`**kwargs` 收集为 `dict`。
4. **推导式、`enumerate` 与生成器 `yield`**
   - `map` / `filter` 常见场景可用更直观的列表/字典推导式替代；同时要下标和元素用 `enumerate()`；处理海量数据用 `yield` 写成生成器逐个产出，避免一次性建大列表撑爆内存。

---

## 面试高频概念定性速查（“XX 是什么？”）

| 概念 | 准确身份 | 一句话核心作用 |
| :--- | :--- | :--- |
| **PyPI / `pip`** | 包仓库 / 包管理工具 | Python 官方第三方库生态，负责安装与管理项目依赖 |
| **`pytest`** | 第三方测试框架 | 自动化单元测试与异常断言工具，现代 Python 测试事实标准 |
| **Regex（正则表达式）** | 字符串模式匹配语言 | 跨语言通用的文本格式校验、提取与清洗规则 |
| **JSON** | 轻量级数据交换格式 | 前后端 API 与跨语言通信的事实标准（对应 Python `dict`/`list`） |
| **OOP（面向对象）** | 编程范式 | 将“数据 + 校验规则 + 方法”封装成类与对象，支持继承与复用 |
| **Type Hints / `mypy`** | 类型注解语法 / 静态检查工具 | 在运行前提前发现类型错误（FastAPI / Pydantic 的核心基石） |
| **Generator（`yield`）** | 惰性求值迭代机制 | 按需逐条产出数据，处理大文件或流式输出时避免撑爆内存 |
