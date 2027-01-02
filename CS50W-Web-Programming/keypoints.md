# CS50W Key Points

> 参考课程：Harvard CS50 · [CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/2020/)（Week 0 – Week 8 核心结论速查）

---

## Week 0 · HTML and CSS

1. **DOM 树与表单基础**
   - 浏览器将 HTML 解析为树状 **DOM（Document Object Model）**；表单 `<form action="..." method="GET|POST">` 中每个输入项依靠 `name` 属性作为提交参数键名。
2. **CSS 选择器优先级与组合器**
   - 优先级：`inline style` > `#id` > `.class` > `element`；区分后代选择器 `a b` 与直接子元素选择器 `a > b`，配合伪类 `:hover` 与属性选择器 `input[type="text"]` 精准命中节点。
3. **响应式布局三剑客（`@media` + Flexbox + Grid）**
   - 响应式必加 `<meta name="viewport" content="width=device-width, initial-scale=1.0">` 与 `@media` 断点；一维弹性换行用 **Flexbox**（`display: flex; flex-wrap: wrap`），二维行列划分用 **CSS Grid**（`grid-template-columns`）；**Sass** 提供变量 `$var`、嵌套与 `%placeholder` 继承。

---

## Week 1 · Git

1. **快照提交流程与分支隔离**
   - `HEAD` 指向当前所在分支的最新提交；日常开发在独立功能分支（`git checkout -b feature`）推进，验证无误后再 `git merge` 合回主干 `main`。
2. **合并冲突（Merge Conflicts）拆解**
   - 当两个分支修改了同一文件的同一行区域时触发冲突：`<<<<<<< HEAD` 到 `=======` 是当前分支内容，`=======` 到 `>>>>>>> branch` 是待合入分支内容；手动删去标记保留目标代码后再 `git add` + `git commit`。
3. **远端同步与 GitHub 协作**
   - `git pull` = `git fetch` + `git merge`；`git reset --hard <commit>` 会丢弃未提交修改强行回退（慎用）；开源/团队协作通过 **Fork / Branch → Pull Request (Code Review) → Merge** 完成。

---

## Week 2 · Python

1. **函数是一等公民与 `@decorator` 装饰器**
   - Python 函数可作为参数传入另一函数并返回包装后的新函数；`@login_required` 写在 `def view():` 上方等价于 `view = login_required(view)`，是 Django 权限拦截与 FastAPI/Flask 路由注册的核心机制。
2. **通用装饰器透传 `*args, **kwargs`**
   - Web 视图通常接收不定参数（如 `request`, `id`），装饰器内部 `def wrapper(*args, **kwargs): return f(*args, **kwargs)` 可无损适配任意函数签名。
3. **`lambda` 匿名函数与类状态封装**
   - `list.sort(key=lambda x: x["name"])` 简洁指定排序键；用 `class` 将容量校验等业务不变量（如 `Flight.open_seats()`）内聚封装，直接衔接 Django ORM 模型方法。

---

## Week 3 · Django

1. **HTTP 状态码、App 注册配置与请求链路**
   - 牢记 `200 OK`、`301/302 Redirect`、`400 Bad Request`、`403 Forbidden`、`404 Not Found`、`500 Internal Server Error`；新建 App 后须在 `settings.py` 的 `INSTALLED_APPS` 注册，并在总 `urls.py` 用 `include()` 挂载分发，请求再沿 App 的 `urls.py`（动态参数 `<str:name>`、`app_name` 命名空间）→ `views.py` → `templates/<app>/*.html` 流转。
2. **模板继承、自动转义与服务端表单校验**
   - 用 `layout.html` + `{% extends %}` + `{% block %}` 消除重复 HTML；`{{ var }}` 默认做 HTML 转义防 XSS；永远不可只信前端 HTML 校验，后端必须用 `form.is_valid()` 二次校验并在 POST 成功后 `HttpResponseRedirect`（防刷新重复提交）。
3. **`request.session` 会话隔离**
   - 绝不能用模块全局变量存用户数据（所有访客会互相串数据）；`request.session` 基于浏览器 `sessionid` Cookie 为每位访客隔离独立状态（需先执行 `migrate` 创建 `django_session` 表）。

---

## Week 4 · SQL, Models, and Migrations

1. **ORM 映射与两步迁移口诀**
   - 每个继承 `models.Model` 的 Python 类对应一张数据库表；每次修改 `models.py` 后，先执行 `python manage.py makemigrations`（生成迁移脚本），再执行 `python manage.py migrate`（真正建表/改表）。
2. **`ForeignKey`、`ManyToManyField` 与 `related_name`**
   - `ForeignKey(..., on_delete=models.CASCADE, related_name="departures")` 支持从父对象直接 `airport.departures.all()` 反向查询；`ManyToManyField` 自动在底层维护多对多中间关联表；熟记 `.all()` / `.filter()`（返回 QuerySet）与 `.get()`（返回单对象，0 或多条均抛异常）。
3. **Django Admin 与内置认证体系**
   - 在 `admin.py` 注册模型即可获得可视化管理后台；`authenticate()` / `login()` / `logout()` 开箱支持密码加盐慢哈希校验与安全会话管理。

---

## Week 5 · JavaScript

1. **事件驱动与 DOM 精准操控**
   - 置于 `<head>` 的脚本需监听 `DOMContentLoaded`；通过 `querySelector` / `querySelectorAll` 获取节点，善用 HTML `data-*` 属性配合 `element.dataset.xxx` 批量解耦事件逻辑。
2. **拦截默认刷新与客户端动态增删**
   - 在 `form.onsubmit` 中 `return false`（或 `event.preventDefault()`）阻止整页重载，配合 `document.createElement()` 与 `.append()` 实现丝滑的纯前端局部更新。
3. **`localStorage` 与 `fetch()` 异步通信（AJAX）**
   - `localStorage.getItem/setItem` 在浏览器本地持久化键值状态；`fetch(url).then(r => r.json()).then(data => ...)` 异步拉取后端 JSON 接口，实现无刷新数据交互。

---

## Week 6 · User Interfaces

1. **单页应用（SPA）与 History API**
   - SPA 通过按需 `fetch` + 显隐 DOM 容器避免整页重载；配合 `history.pushState(state, "", url)` 更新地址栏，并用 `window.onpopstate` 监听浏览器后退键恢复对应视图。
2. **无限滚动公式与 CSS `@keyframes` 动画**
   - 触底判定：`window.innerHeight + window.scrollY >= document.body.offsetHeight`；元素移除前可先播放 `@keyframes` 折叠动画，监听 `animationend` 事件后再调用 `.remove()`。
3. **React 声明式状态驱动 UI**
   - 告别手动找节点改 DOM：用函数组件拆分界面，通过 `props` 向下传参，通过 `const [state, setState] = React.useState(...)` 管理内部状态——状态一变，React 自动重绘视图。

---

## Week 7 · Testing, CI/CD

1. **边界值单元测试与 `unittest.TestCase`**
   - 重点覆盖边界输入（如负数、`0`、`1`、完全平方数对 `int(sqrt(n)) + 1` 的考验），用 `unittest.TestCase` 将断言固化为可重复一键回归的自动化脚本。
2. **Django `TestCase` / `Client` 与 Selenium**
   - `python manage.py test` 自动创建并销毁独立的临时测试数据库；`Client().get(...)` 直接校验状态码与模板 `context`；涉及前端 JS 交互的端到端测试交给 **Selenium** 驱动浏览器完成。
3. **GitHub Actions (CI/CD) 与 Docker 容器化**
   - `.github/workflows/*.yml` 在每次 `push` / `PR` 时自动跑全量测试守护主干质量；`Dockerfile` + `docker-compose.yml` 将运行环境与多服务（Web + DB）标准化打包，彻底消灭环境差异。

---

## Week 8 · Scalability and Security

1. **负载均衡器与多机 Session 一致性**
   - 水平扩展通过 Load Balancer（轮询 / 最少连接）分发流量并靠 Heartbeat 剔除故障节点；多机部署切忌把 Session 存在单机内存，应改用集中式存储（Redis/DB）或 Sticky Sessions，避免用户轮询到新节点时掉线。
2. **多级缓存减负**
   - 客户端靠 `Cache-Control` 与 `ETag`（`304 Not Modified`）省带宽；服务端靠页面/片段/数据缓存（Django Cache / Redis）拦截重复昂贵的数据库查询。
3. **Web 安全底线（HTTPS + 慢哈希 + 防 XSS + 防 CSRF）**
   - 密钥走环境变量禁入 Git，传输走 **HTTPS/TLS**，密码存 **PBKDF2/Argon2 加盐哈希**；**防 XSS** 靠输出自动 HTML 转义（慎用 `|safe` 与 `innerHTML`）；**防 CSRF** 靠“状态修改绝不用 `GET` + 所有 `POST` 强制校验 `{% csrf_token %}`”。

---

## 面试高频概念定性速查（“XX 是什么？”）

| 概念 | 准确身份 | 一句话核心作用 |
| :--- | :--- | :--- |
| **DOM** | 浏览器内存对象树模型 | 浏览器把静态 HTML 解析成的活对象树，供 JS 动态查询与修改页面 |
| **Git / PR（Pull Request）** | 分布式版本控制工具 / 代码协作评审流程 | 分支隔离与历史回滚；PR 通过 Diff 审查 + CI 门禁安全合入主分支 |
| **Decorator（`@decorator`）** | Python 高阶函数语法机制 | 无侵入式给函数外挂鉴权、路由、缓存、重试等通用横切逻辑 |
| **HTTP（`GET`/`POST`/状态码）** | 客户端-服务端通信协议 | 无状态请求/响应规范：`GET` 只读查询，`POST` 改状态或传敏感数据 |
| **Django vs FastAPI** | Python Web 后端框架 | Django 大而全自带后台与 ORM；FastAPI 轻量异步 + Pydantic，是 AI/API 工程首选 |
| **ORM & Migration** | 对象关系映射层 & 表结构版本控制机制 | 用类操作 SQL 表；Migration 像 Git 一样可回溯地演进线上数据库结构 |
| **Cookie & Session** | 浏览器键值存储 & 服务端会话状态机制 | 弥补 HTTP 无状态，为每位访客隔离独立的登录态与用户数据 |
| **TypeScript vs JavaScript** | 带编译期静态类型的 JS 超集 / 浏览器运行语言 | TS 在编码与构建期查错，运行时擦除类型为纯 JS 执行 |
| **API & `fetch()`（`async/await`）** | 前后端通信接口 & 浏览器异步请求机制 | 不阻塞界面、不刷新整页拉取后端 JSON 数据并局部更新 DOM |
| **SPA & React** | 前端单页架构 & Meta 开源的 UI 库（Library） | 组件化 + 声明式 `UI = f(State)`；完整项目常配 **Next.js** 框架与 **Tailwind CSS** |
| **CI/CD（GitHub Actions）& Docker** | 自动化流水线服务 & 容器化打包工具 | Push/PR 自动跑测试部署；Docker 打包一致运行环境消灭“在我电脑能跑” |
| **Load Balancer / Cache / HTTPS / XSS & CSRF** | 高可用扩展与 Web 安全核心机制 | 水平扩展分发与共享 Session、多级缓存减负、TLS 加密、转义防脚本注入、Token 防跨站伪造 |
