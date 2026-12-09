# [事件] Android官方备份安全建议（2026-10更新）封堵不当allowBackup配置致ADB与跨机迁移导出应用私有凭据与令牌

* **攻击类型**：应用备份与迁移配置缺陷 · 非标准导出目录暴露、云备份与设备到设备（D2D）/ADB 迁移规则缺失或未强制端到端加密导致应用私有敏感数据泄露
* **活跃时间与地区**：2026-10（原始档案追踪时间） / 原文抓取于 2026-12-08 · 全球 Android 设备（OWASP 分类对应 `MASVS-CODE: Code Quality`；官方安全建议未披露具体发案数或财务损失数据）
* **涉事软件与样本**：涉事机制涵盖 Android Auto Backup（默认启用）、key-value backup、`allowBackup` 属性、Android 12（API 31）+ `android:dataExtractionRules`（含云备份与 `<device-transfer>` D2D 迁移规则）、Android 11（API 30）及以下 `android:fullBackupContent`、`res/xml/backup_rules.xml`、`requireFlags="clientSideEncryption"` / `disableIfNoEncryptionCapabilities="true"`、自研“导出/备份”共享目录写入机制，以及关联资源中提及的 ADB 与开发者选项（Developer options）（官方安全规范文档，无具体恶意软件家族、包名、C2 或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏应用备份排除规则与端到端加密配置缺失

* **行为序列与强迫交互**：
  1. Android 自动备份（Auto Backup）默认开启；若应用使用标准 Android 备份系统（Standard Android Backup），数据传输与静态存储均默认加密，且自 Android 9 起在设备设置锁屏密码时采用 Google 不掌握密钥的锁屏口令端到端加密。
  2. 然而，部分应用存在三类典型配置与实现缺陷：
     - **缺陷 A（非标准自研导出/备份）**：未采用标准 Android 备份系统，而是自行提供“export”或“backup”功能，将应用数据副本写入其他第三方应用可读的公共/共享目录中。
     - **缺陷 B（排除规则缺失或版本覆盖不全）**：仅在 Android 12+ 配置 `android:dataExtractionRules` 而遗漏针对 Android 11（API 30）及以下的 `android:fullBackupContent`；或在 `backup_rules.xml` 中未设置 `<device-transfer>` 属性，导致在设备到设备（D2D）迁移过程中将全部应用数据无差别传输。
     - **缺陷 C（未强制端到端加密）**：当敏感数据无法从备份中排除时，未在规则中配置仅允许在 Android 9+ 且已设锁屏的条件下启用客户端加密（`requireFlags="clientSideEncryption"` / Android 12+ `disableIfNoEncryptionCapabilities="true"`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发跨应用读取、D2D 跨机迁移或非标准导出路径

* **行为序列与强迫交互**：
  1. 对于自研“导出/备份”写入外部可读目录的应用，用户执行本地备份导出后，敏感副本直接暴露于第三方应用可访问边界内，可被直接读取或通过其他漏洞窃取。
  2. 对于未在 `backup_rules.xml` 中正确配置排除项或 `<device-transfer>` 限制的应用，当发生云端备份恢复、跨设备 D2D 数据迁移或经由开发者选项/ADB 备份测试通道导出数据时，敏感业务数据会被整体纳入备份提取范围。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：敏感认证凭据与私有数据批量提取

* **行为序列与强迫交互**：
  1. 攻击者或同设备恶意程序从暴露的非标准备份目录、未排除敏感项的迁移/备份归档或未开启端到端加密保护的备份流中提取目标应用的私有数据。
  2. 在标准备份系统被绕过或代码级自定义备份排除逻辑出错的场景下，应用数据与凭据缺乏系统级目录隔离与密钥保护，导致敏感信息被完整导出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：信息泄露、身份冒充与经济损失

* **行为序列与强迫交互**：
  1. 官方文档在 Impact 节明确指出，备份中包含的敏感数据一旦泄露，视具体数据类型与攻击者意图，将直接导致**信息泄露（information disclosure）、用户身份冒充（user impersonation）以及财务损失（financial loss）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Security recommendations for backups》明确要求对不同 Android API 级别同时声明独立备份规则，并在无法排除敏感数据时强制端到端加密：

1. **Android 12（API level 31）及以上配置 `android:dataExtractionRules`（`AndroidManifest.xml`）**：
   需在对应规则文件中同时规范 Cloud 与 Device-To-Device（D2D）传输，特别注意显式设置 `<device-transfer>`，否则 D2D 迁移默认转移全部应用数据：
```xml
<application android:name="com.example.foo" android:dataExtractionRules="@xml/backup_rules_extraction">
    …
</application>
```

2. **Android 11（API level 30）及以下兼容配置 `android:fullBackupContent`（`AndroidManifest.xml`）**：
   即便目标应用 `targetSdk` 为 Android 12 或更高版本，仍必须为运行 Android 11 及以下的设备单独指定 `fullBackupContent` 规则文件：
```xml
<application android:name="com.example.foo" android:fullBackupContent="@xml/backup_rules_full">
    …
</application>
```

3. **强制端到端加密（Client-Side Encryption）配置标识**：
   * Android 9 – 11：在备份规则中启用 `requireFlags="clientSideEncryption"`。
   * Android 12 及以上：该标识更名为 `disableIfNoEncryptionCapabilities` 并须设为 `true`，确保仅在系统具备锁屏保护端到端加密能力时才允许执行备份。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Security recommendations for backups | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/backup-best-practices)
