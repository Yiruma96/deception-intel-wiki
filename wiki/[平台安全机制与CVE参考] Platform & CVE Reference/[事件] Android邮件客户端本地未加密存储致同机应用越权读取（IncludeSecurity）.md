# [事件] Android邮件客户端本地未加密存储致同机应用越权读取（IncludeSecurity）

* **攻击类型**：高危权限诱导与跨应用数据隔离失灵 · 本地未加密存储与共享外部存储明文缓存越权读取
* **活跃时间与地区**：2013 年 11 月发现，2014 年 5 月 21 日公开披露（同期对比测试 2014 年 5 月 6 日发布的最新版本） · 全球 · 覆盖 Android 4.0.4 等当时仍占较大市场份额且尚未默认隔离开外部存储的 Android 设备；应用自带的“PIN 码（Pincode）”锁仅保护图形界面，未对底层落盘邮件与附件实施任何加密
* **涉事软件与样本**：
  * **受影响应用**：Outlook.com Android 客户端（Microsoft 联合/委托 Seven Networks 开发，Google Play 页面 `com.outlook.Z7`，进程名 `com.outlook.Z7:client`）
  * **实测版本与 APK SHA-1**：
    * 初始研究版本 `7.8.2.12.49.2176`：`com.outlook.Z7-1.apk`（SHA-1：`14b76363ebe96954151965676cfc15761650ef7e`）、`com.outlook.Z7-2.apk`（SHA-1：`41339b21ba5aac7030a9553ee7f341ff6f0a6cf2`）
    * 2014 年 5 月 4 日构建、5 月 6 日发布的新版 `7.8.2.12`（Build `28.49.5701.3`）：`com.outlook.Z7-1.apk`（SHA-1：`4ee3dc145f199357540a14e0f2ea7b8eb346401e`，核验相关类哈希未发生变化）
  * **恶意/同机窃密所需权限**：仅需 Android 常见安装权限 `READ_EXTERNAL_STORAGE` 与 `INTERNET`（针对 `/sdcard/attachments` 中的附件窃取）；或通过开启 USB 调试的 ADB / 物理提权 / `adb backup` 技巧提取 `/data/data/com.outlook.Z7/databases/email.db`
  * **敏感本地路径**：`/sdcard/attachments`（或 `/sdcard/Attachments/`，用户亦可手动改至 `/sdcard/external_sd`）、`/data/data/com.outlook.Z7/databases/email.db`、`/data/data/com.outlook.Z7/shared_prefs/com.outlook.Z7_preferences.xml`、`/data/data/com.outlook.Z7/files/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用安装诱导与隐私保护误解建立

* **行为序列与强迫交互**：
  1. 受害者在 Android 设备（如 Android 4.0.4 及早于 Android 4.4 KitKat 的系统，在 2014 年报告发布时仍占据大量市场份额）上安装并登录 Microsoft Outlook.com 免费邮件客户端（`com.outlook.Z7`）。
  2. 为保护邮件隐私，部分安全意识较强的用户手动进入设置开启应用的“PIN 码（Pincode）”功能（该功能默认未开启）；Include Security 团队在非技术人员访谈中证实，普通用户普遍以为启用 Pincode 即可“保护整个应用，包括邮件内容本身（protect the whole thing, including the emails）”。
  3. 与此同时，用户在安装同机其他第三方恶意或流氓应用时，往往在安装界面习惯性授予其最常见的基础权限组合——`READ_EXTERNAL_STORAGE`（读取外部存储）与 `INTERNET`（访问网络）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：邮件正文与附件明文落盘共享存储

* **行为序列与强迫交互**：
  1. 用户在 Outlook.com 客户端内正常收发邮件并下载邮件附件。
  2. 客户端默认将所有下载的邮件附件直接写入外部存储分区 `/sdcard/attachments`；在 Android 4.4 以前的大多数 Android 版本中，该目录对全系统全局可读（world-readable），同机任何拥有 `READ_EXTERNAL_STORAGE` 权限的应用均无需 Root 即可直接访问。
  3. 邮件正文及联系人信息则被缓存于 `/data/data/com.outlook.Z7/databases/email.db` SQLite 数据库中：其中 `Preview` 表以纯文本存放每封邮件开头数行摘要，`html_body` 表存放含完整 HTML 标记的邮件全文，完全未加密；应用配置 `com.outlook.Z7_preferences.xml` 与 `files/` 日志中也以明文保留 `email_addresses`、`email_default_from_address` 及包含账号真实姓名的 `connector` 记录。
  4. 用户所依赖的 Pincode 功能仅作用于图形用户界面（GUI）启动或切回前台时的遮罩拦截（连续输错 10 次将触发清除账号，但仍不影响底层已存文件），既不调用系统加密，也不对数据库或附件加密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：同机低权限应用越权读取或物理/ADB 静默收割

* **行为序列与强迫交互**：
  1. **同机低权限恶意应用远程窃取（无需 Root、无需触碰 Outlook.com 界面）**：同机持有 `READ_EXTERNAL_STORAGE` 与 `INTERNET` 权限的恶意应用，参照 Bas Bosschert 披露的 SD 卡数据库窃取手法，直接遍历读取 `/sdcard/attachments` 中的明文邮件附件并通过网络回传至远程服务器，全程绕过 Outlook.com 的 Pincode 界面锁与登录认证。
  2. **物理接触 / USB 调试与未 Root 备份提取**：若设备被盗或遭物理接触且开启了 USB 调试（`Settings => Developer Options => USB debugging`），攻击者（或取证人员）可直接在未 Root 设备上通过 `adb` 拉取 `/sdcard/attachments` 附件，或在 Root 设备（或利用 Sergei Shvetsov 披露的非 Root `adb backup` 技巧）中提取 `/data/data/com.outlook.Z7/databases/email.db`。
  3. **自动化批量提取敏感邮件正文**：攻击者使用 `sqlite3` 直接查询 `email.db` 中的 `Preview` 列瞬间获取短邮件或邮件首段敏感凭据；对于更长的邮件（报告示例为邮件 `#18` 末尾附带凭据），直接导出 `html_body` 表并用浏览器渲染即可完整读取全部往来邮件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Include Security 对 `com.outlook.Z7` 进行逆向工程后，还原出以下核心类、存储结构及未启用的加密脚手架：

1. **Pincode 仅做界面校验而非数据加密（`com.seven.Z7.app.AppLock`）**：
   * 用户创建 PIN 码时调用 `AppLock.createHashedPassword()` 生成自定义 Base64 编码的 SHA-1 摘要，并通过 `AppLock.saveHashPassword()` 存入偏好设置缓存。
   * 每次解锁时，`AppLockPasswordEntry.validatePassword()` 调用 `AppLock.testMatchExistingPassword()` 对输入 PIN 码做同样哈希后比对；整个过程未派生任何文件或数据库加密密钥。
2. **本地明文存储与取证路径拓扑（`/data/data/com.outlook.Z7`）**：
   * `databases/email.db`：缓存邮件内容与联系人信息，邮件正文分别存储在 `Preview`（纯文本短预览）和 `html_body`（完整 HTML 正文）字段中。
   * `shared_prefs/com.outlook.Z7_preferences.xml`：明文保存 `email_addresses`、`email_default_from_address` 等用户选项与账号邮箱。
   * `files/`：客户端与引擎日志文件，搜索关键字 `connector` 可直接还原账户持有人的真实姓名与账户信息。
   * `/sdcard/attachments`（可通过 `Settings -> general -> Attachments Settings -> Attachment Folder` 修改，默认落盘全局可读 SD 卡分区）。
3. **残缺且被关闭的加密实现（`DecryptingSQLiteCursor`）**：
   * 逆向发现代码中实际存在 `DecryptingSQLiteCursor` 类及 `AndroidManifest.xml` 中的 `Z7MetaData.ClientConfig.UseEncryption` 配置开关，但正式发布版将其设为关闭状态（`false`）。
   * 研究人员强行将其改为 `true` 并重编译测试后发现，该半成品机制仅能覆盖 `subject` 与 `html_body` 列（`body` 列未使用），而**并未加密**数据库中的 `preview` 列，表明加密特性尚未完善。
4. **合规自检缺失**：
   * 客户端未调用 `getSystemService()` 获取 `DevicePolicyManager` 并通过 `getStorageEncryptionStatus()` 检查设备是否开启原生全盘加密（Full Disk Encryption），也未采用 SQLCipher 加密 SQLite 数据库或使用 Opaque Binary Blobs（OBB / JOBB）隔离附件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Include Security (2014-05-21) — Mobile App Data Privacy: The Outlook.com Android Example](https://blog.includesecurity.com/2014/05/mobile-app-data-privacy-the-outlook-com-example)
