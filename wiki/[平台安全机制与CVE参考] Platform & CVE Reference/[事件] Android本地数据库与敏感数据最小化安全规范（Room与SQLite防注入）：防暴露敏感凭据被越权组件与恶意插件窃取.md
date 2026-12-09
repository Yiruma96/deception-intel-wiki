# [事件] Android本地数据库与敏感数据最小化安全规范（Room与SQLite防注入）：防暴露敏感凭据被越权组件与恶意插件窃取

* **攻击类型**：高危权限诱导与跨组件越权窃密 · Android SQLite 数据库与导出 ContentProvider SQL 注入（OWASP MASVS-CODE: Code Quality）
* **活跃时间与地区**：Android 平台通用安全风险与编码规范（关联 OWASP Top Ten 与 OWASP MASVS-CODE 标准） · 全球
* **涉事软件与样本**：涉及框架组件与 API `ContentProvider`、`android.database.sqlite`（`SQLiteDatabase`、`SQLiteQueryBuilder`、`rawQuery`、`query`）、`PreparedStatement`、`Room Persistence Library`（Database、Data Entities、DAOs）；文档示例表名与列名 `users`（`email`、`order_number`）、`purchases`（`EMAIL`、`ORDER_NUMBER`）、`EMPLOYEES`（`ROLE`、`ID`）、`FeedEntry`（`TABLE_NAME`、`COLUMN_NAME_TITLE`、`COLUMN_NAME_SUBTITLE`、`BaseColumns._ID`）；推荐密码学标准 256-bit AES、224-bit 或 256-bit ECC 公钥、强单向加盐哈希（无特定恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：宿主应用动态拼接 SQL 与共享数据库 ContentProvider 边界暴露

* **行为序列与强迫交互**：
  1. 目标 Android 应用在本地数据库操作或导出组件中，通过直接拼接未经转义的用户输入或调用方输入来动态构造 SQL 查询字符串（例如直接将输入框中的 `order_number` 拼接进 `SELECT * FROM users WHERE email = 'example@example.com' AND order_number = '...' LIMIT 1`）。
  2. 目标应用导出 `ContentProvider` 与其他应用共享数据，且出现以下两类高危权限架构模式：
     - **多个 `ContentProvider` 共享同一个 SQLite 数据库文件**：原本不同数据表各自对应独立 `ContentProvider` 的权限隔离边界；一旦其中任意一个权限较宽的 `ContentProvider` 存在 SQL 注入，攻击者即可借其跨表访问同一 SQLite 文件中的其余所有数据表。
     - **单个 `ContentProvider` 对同一数据库内不同内容设置多级权限**：若该 `ContentProvider` 存在 SQL 注入漏洞，仅具备低权限的调用方可突破局部权限分级，直接读取或篡改本受更高权限/隐私设置保护的数据库内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意查询参数与 SQL 语法载荷注入

* **行为序列与强迫交互**：
  1. 攻击者或同机恶意组件向存在拼接漏洞的输入框或 `ContentProvider` 查询参数投递包含引号闭合与布尔恒真逻辑的恶意载荷（如 `'OR 1=1–` 或 `295094 OR 1=1`）。
  2. 当应用将 `'OR 1=1–` 拼接进订单号校验语句时，先引发数据库语法异常暴露注入点特征，随后恒真条件 `1=1` 使整个 `WHERE` 子句在数据库求值时恒为 `True`，从而绕过邮箱与订单号校验。
  3. 当攻击者构造 `SELECT * FROM purchases WHERE email = 'admin@app.com' OR 1=1;` 时，数据库无视 `email = 'admin@app.com'` 约束，直接返回 `purchases` 表中的所有记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：本地敏感数据拖库、越权绕过与库表破坏

* **行为序列与强迫交互**：
  1. 注入载荷越过应用原本有意暴露的接口边界直接访问底层 SQLite 数据库，读取受限表中的敏感用户数据或应用数据。
  2. 攻击者借此绕过本地身份认证与权限控制限制，甚至破坏或删除本地数据库内容；在部分关联后端服务的场景中，还可能进一步危及后端基础设施安全。
  3. 个人数据泄露会对最终用户造成长期隐私损害，并导致应用及服务提供方蒙受知识产权流失与用户信任丧失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：官方安全加固与敏感数据最小化治理（参数化、Room 与加密）

* **行为序列与强迫交互**：
  1. **使用可替换参数（Replaceable parameters）**：在 `selection` 子句中使用 `?` 占位符，并通过独立的 `selectionArgs` 字符串数组传递输入值（无论是 `db.rawQuery()` 还是 `db.query()`），使系统在组合前对参数进行转义并直接绑定为数据值而非 SQL 语法片段。
  2. **使用 `PreparedStatement` 预编译**：预编译带 `?` 占位符的 SQL 语句；即便传入 `295094 OR 1=1`，也会被整体视为单一 ID 参数值而无法改写 `WHERE` 语义。
  3. **严格配置 `SQLiteQueryBuilder`**：启用 `setStrict()` 进行查询校验、启用 `setStrictColumns()` 校验返回列是否在 `setProjectionMap` 白名单内，并启用 `setStrictGrammar()` 限制子查询。
  4. **迁移至 Room 持久化库**：以 Room 作为 SQLite 抽象层，借助 Database、Entity 与 DAO 实现**SQL 查询的编译期校验**、减少易错样板代码并简化数据库迁移。
  5. **纵深最小化与密码学保护最佳实践**：使用强单向加盐哈希加密口令；商业应用采用 256 位 AES 加密，非对称场景采用 224 位或 256 位椭圆曲线密码（ECC）公钥；遵循最小权限原则限制导出 `ContentProvider` 读写权限；严格校验数据格式；尽量避免存储个人或敏感数据（能通过哈希实现业务逻辑时不留存或传输明文）；最小化可访问敏感数据的 API 与第三方应用面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 易受攻击的动态 SQL 拼接模式与注入载荷**

```sql
-- 订单号未转义拼接导致语法错误，注入 'OR 1=1– 后恒为 True
SELECT * FROM users WHERE email = 'example@example.com' AND order_number = '251542'' LIMIT 1;

-- 绕过条件返回整张购买记录表
SELECT * FROM purchases WHERE email = 'admin@app.com' OR 1=1;
```

* **2. 安全参数化查询（`rawQuery`、`PreparedStatement` 与 `SQLiteDatabase.query` Kotlin 实现）**

```kotlin
// 方式 A：使用 ? 占位符与 selectionArgs
val selectionClause = "var = ?"
val selectionArgs: Array<String> = arrayOf("")
selectionArgs[0] = userInput

fun validateOrderDetails(email: String, orderNumber: String): Boolean {
    val cursor = db.rawQuery(
        "select * from purchases where EMAIL = ? and ORDER_NUMBER = ?",
        arrayOf(email, orderNumber)
    )
    val bool = cursor?.moveToFirst() ?: false
    cursor?.close()
    return bool
}

// 方式 B：使用 PreparedStatement 预编译（输入 "295094 OR 1=1" 仅作为字面量处理）
val pstmt: PreparedStatement = con.prepareStatement(
    "UPDATE EMPLOYEES SET ROLE = ? WHERE ID = ?"
).apply {
    setString(1, "Barista")
    setInt(2, 295094)
}

// 方式 C：使用 SQLiteDatabase.query() 参数分离
val db: SQLiteDatabase = dbHelper.getReadableDatabase()
val projection = arrayOf(
    BaseColumns._ID,
    FeedEntry.COLUMN_NAME_TITLE,
    FeedEntry.COLUMN_NAME_SUBTITLE
)
val selection: String = FeedEntry.COLUMN_NAME_TITLE.toString() + " = ?"
val selectionArgs = arrayOf("My Title")
val sortOrder: String = FeedEntry.COLUMN_NAME_SUBTITLE.toString() + " DESC"

val cursor = db.query(
    FeedEntry.TABLE_NAME,
    projection,
    selection,
    selectionArgs,
    null,
    null,
    sortOrder
).use {
    it.moveToFirst()
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SQL injection | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sql-injection)
