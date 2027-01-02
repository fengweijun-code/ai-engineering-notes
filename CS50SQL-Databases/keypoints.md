# CS50SQL Key Points

> 参考课程：Harvard CS50 · [CS50's Introduction to Databases with SQL](https://cs50.harvard.edu/sql/)（Week 0 – Week 6 核心结论速查）

---

## Week 0 · Querying

1. **标识符双引号 `"` vs 字符串单引号 `'`**
   - 表名、列名用双引号（如 `"title"`），文本值用单引号（如 `'hardcover'`）；数字不加引号；约定关键字全大写（`SELECT`）、表列名小写。
2. **`NULL` 判断与 `LIKE` 模糊匹配**
   - `NULL` 不能用 `=` / `!=` 比较，必须写 `IS NULL` / `IS NOT NULL`；`LIKE` 中 `%` 匹配任意多字符、`_` 匹配单个字符（SQLite 中 `LIKE` 默认忽略大小写，`=` 区分大小写）。
3. **范围、排序与聚合陷阱**
   - `BETWEEN a AND b` 是**双闭区间**（含端点）；`ORDER BY` 默认 `ASC`，多列排序需为每列分别写 `ASC`/`DESC`；`COUNT(*)` 计所有行，`COUNT("col")` 自动跳过 `NULL`，去重计数用 `COUNT(DISTINCT "col")`。

---

## Week 1 · Relating

1. **主键、外键与多对多关联表**
   - 主键（Primary Key）唯一标识本表行；外键（Foreign Key）引用他表主键实现 1:N 关联；M:N 关系（如作者与图书）必须拆出中间关联表（Junction Table，如 `authored`）。
2. **子查询与 `IN` vs `=`**
   - 嵌套子查询从最内层向外逐层求值；当子查询可能返回**多行**时，外层必须用 `IN` 而不能用 `=`。
3. **`JOIN` 家族与集合运算**
   - 默认 `JOIN` 即 `INNER JOIN`（丢弃未匹配行）；保留左侧/右侧/双侧未匹配行用 `LEFT` / `RIGHT` / `FULL JOIN`（空缺补 `NULL`）；集合运算 `UNION`（并）、`INTERSECT`（交）、`EXCEPT`（差）要求各 `SELECT` 列数与类型一致。
4. **`WHERE` vs `HAVING`**
   - `WHERE` 在分组**前**过滤原始单行；`HAVING` 在 `GROUP BY` 分组**后**过滤聚合结果（如 `HAVING AVG("rating") > 4.0`）。

---

## Week 2 · Designing

1. **归一化（Normalizing）消除冗余**
   - 每个独立实体单独建表，只把属于该实体的属性放进自身表，通过主键/外键关联，避免改一次名称要改几百行。
2. **SQLite 存储类与类型亲和性（Type Affinity）**
   - 5 大存储类：`NULL`、`INTEGER`、`REAL`、`TEXT`、`BLOB`（无原生 Boolean，用 `0`/`1` 代替）；SQLite 并非强类型，而是按亲和性尝试转换输入值（未指定类型默认为 `NUMERIC`）。
3. **表级约束与列级约束**
   - 表级：`PRIMARY KEY`（支持复合主键）、`FOREIGN KEY(...) REFERENCES ...`；列级：`NOT NULL`、`UNIQUE`、`DEFAULT`（如 `DEFAULT CURRENT_TIMESTAMP`）、`CHECK(...)`；改表结构用 `ALTER TABLE`（重命名表、增/改/删列）。

---

## Week 3 · Writing

1. **`INSERT` 批量写入与 CSV 临时表导入**
   - 省略 `id` 时 SQLite 自动取当前最大主键 `+1`；单条多行 `INSERT` 具有原子性（任一行违约整条回滚）；导入无 ID 的 CSV 先入 `temp` 表，再 `INSERT INTO ... SELECT ... FROM "temp"` 自动生成主键，并把空串 `''` 洗为 `NULL`。
2. **`DELETE` / `UPDATE` 与外键级联**
   - `DELETE` / `UPDATE` 漏写 `WHERE` 会误伤全表！删除被引用的父记录会触发外键报错，需先删子表或建表时设置 `ON DELETE CASCADE` / `SET NULL` / `RESTRICT`。
3. **触发器（Trigger）与软删除**
   - `CREATE TRIGGER ... BEFORE DELETE / AFTER INSERT` 自动响应写操作，通过 `OLD."col"` / `NEW."col"` 访问旧/新行（常用于审计日志）；软删除用 `deleted = 1` 标记保留历史，但隐私合规场景仍需硬删除。

---

## Week 4 · Viewing

1. **视图（View）的四大核心用途**
   - 视图是不占存储空间的**虚拟表**（每次查实时拉底层表最新数据），用于：① **简化**多表 `JOIN`；② 封装**聚合**；③ 逻辑**分区**（如按年份）；④ **脱敏/隐藏**敏感列（PII）。
2. **`VIEW` vs `TEMPORARY VIEW` vs `CTE (WITH)`**
   - 普通 `VIEW` 永久存入 schema；`TEMPORARY VIEW` 仅当前连接存活；`CTE`（`WITH ... AS (...)`）仅在**当前单条查询**中生效，最适合拆解一次性复杂查询。
3. **`INSTEAD OF` 触发器操作视图**
   - 视图不能直接 `INSERT` / `DELETE`，可通过 `INSTEAD OF DELETE` / `INSTEAD OF INSERT`（配合 `WHEN` 条件）把操作透明重定向到底层表（实现软删除与恢复）。

---

## Week 5 · Optimizing

1. **索引、B-Tree 与覆盖索引（Covering Index）**
   - 普通列默认全表 `SCAN`，建索引（底层 **B-Tree**）后变为 `SEARCH`（用 `EXPLAIN QUERY PLAN` 验证）；若复合索引包含查询所需的全部列，则升级为**覆盖索引**（免回表，极快）。
2. **索引权衡、部分索引与 `VACUUM`**
   - 索引以**额外空间 + 更慢的写入**换取查询加速，切忌每列盲目建索引；只查热点子集可用部分索引（`CREATE INDEX ... WHERE ...`）；删数据/删索引后需运行 `VACUUM;` 才能真正缩减数据库体积。
3. **ACID 事务、竞态条件与锁**
   - 多步资金/库存操作必须包在 `BEGIN TRANSACTION ... COMMIT` 中，任一步失败即 `ROLLBACK`；事务通过锁（`UNLOCKED` / `SHARED` / `EXCLUSIVE`）串行化写操作，防止并发竞态条件（Race Condition）。

---

## Week 6 · Scaling

1. **MySQL & PostgreSQL 进阶差异**
   - 二者是独立数据库服务器（支持常驻内存、严格类型、行级锁与用户权限）；MySQL 用反引号 `` ` ``、`INT AUTO_INCREMENT`、`ENUM`、`DECIMAL(5,2)`、`delimiter //` 存储过程；PostgreSQL 用双引号 `"`、`SERIAL`、`CREATE TYPE ... AS ENUM`、`NUMERIC(5,2)`、`DEFAULT now()`。
2. **垂直扩展 vs 水平扩展（复制 & 分片）**
   - 垂直扩展升单机配置；水平扩展靠**主从复制**（Single-Leader 主写从读；金融选**同步**保强一致，社交选**异步**保低延迟）与**分片（Sharding）**（警惕热点分片，且必须配合复制避免单点故障）。
3. **最小权限与防 SQL 注入（Prepared Statements）**
   - 用 `CREATE USER` + `GRANT SELECT ON db.view` 只开放脱敏视图（补齐 SQLite 权限短板）；**绝不用字符串拼接（f-string）拼 SQL**，一律使用参数化查询 / 预处理语句（`?` 占位符），彻底阻断 `' OR '1'='1` 与 `UNION SELECT` 注入攻击。

---

## 面试高频概念定性速查（“XX 是什么？”）

| 概念 | 准确身份 | 一句话核心作用 |
| :--- | :--- | :--- |
| **SQLite vs PostgreSQL / MySQL** | 嵌入式文件库 vs 独立关系型数据库服务（RDBMS） | SQLite 适合本地/轻量原型；Postgres/MySQL 支持高并发、强类型与细粒度权限，是生产主力 |
| **Primary Key / Foreign Key** | 表级约束机制 | 主键唯一标识本表行；外键建立跨表关联并守住引用完整性 |
| **Normalization（归一化）** | 数据库表设计原则 | 拆表分离独立实体，消除数据冗余与更新不一致 |
| **View（视图）vs CTE（`WITH`）** | 虚拟表对象 vs 单条查询临时结果集 | 简化多表 `JOIN`、封装聚合与脱敏隐藏敏感列（PII） |
| **Index / B-Tree（索引）** | 辅助查询数据结构 | 用额外存储与写开销换取查询从全表 `SCAN` 跃升为快速 `SEARCH` |
| **Transaction / ACID（事务）** | 并发与一致性保障机制 | 让多步读写要么全成功、要么全回滚，配合锁防止并发竞态条件 |
| **Replication & Sharding** | 数据库水平扩展架构策略 | 主从复制提升读吞吐与高可用；分片拆分数据突破单机存储/写入瓶颈 |
| **Prepared Statement（参数化查询）** | 防 SQL 注入执行机制 | 将 SQL 语法结构与用户输入数据物理隔离，彻底阻断注入篡改 |
