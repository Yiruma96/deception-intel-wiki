# [事件] Android官方Custom Permissions规范（2026-10更新）揭示恶意应用抢注同名自定义权限降级protectionLevel劫持跨包能力

* **攻击类型**：高危权限诱导与跨应用自定义权限抢注（Permission Squatting / 拼写错误、孤立权限及 `protectionLevel` 时序竞态提权）
* **活跃时间与地区**：2026 年 10 月文档更新/追踪 · 全球（Android Developers 安全风险规范，归属 OWASP `MASVS-CODE: Code Quality`；提及历史提权漏洞 `CVE-2019-2200`，已在 Android 10 修复；原文未披露具体在野发案数、感染量或涉案金额）
* **涉事软件与样本**：自定义权限配置载体 `AndroidManifest.xml`（`<permission>`、`<uses-permission>`、`<provider>`、`android:readPermission`、`android:writePermission`、`<activity>`、`<receiver>`、`<service>`）及动态广播注册 `registerReceiver()`；涉及缺陷模式包括自定义权限拼写错误示例 `READ_CONACTS`（本意为 `READ_CONTACTS`）、无效布尔属性 `android:permission=True`/`false`、未定义的孤立权限（Orphaned Permissions，如 `my.app.provider.READ` / `my.app.provider.WRITE`）、弱保护级别 `android:protectionLevel="normal"` 或 `"dangerous"`（对比推荐的 `"signature"` 级别及 `.MyActivity` / `my.custom.permission.MY_PERMISSION` 示例）（原文未点名具体在野恶意包名、域名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用 Manifest 遗漏定义、拼写错误或误配自定义权限边界

* **行为序列与强迫交互**：
  1. 合法应用为了实现两款或多款应用间的跨进程通信（IPC）控制、接入第三方服务或限制应用共享数据访问，使用自定义权限保护导出组件（`provider`、`receiver`、`activity`、`service` 或运行时 `registerReceiver()`），但在工程配置中引入了以下四类风险之一：
     - **权限名拼写错误或无效赋值**：例如声明了正确权限，却在导出组件上误拼为 `READ_CONACTS`（原意为 `READ_CONTACTS`），或将 `android:permission` 设为 `True`/`false` 等无效布尔字符串；此类拼写错误名称既不归属系统也不归属任何合法应用。
     - **孤立权限（Orphaned Permissions）**：由于清单更新与代码不同步、构建漏打入权限定义 APK、版本错配或名称拼写不一致，组件或动态广播引用了一个在设备所有已安装 APK 的 `<permission>` 标签中均未定义的权限。
     - **误用 `android:protectionLevel`**：将自定义权限的保护级别设为 `normal`（任意应用仅需声明即可获批）或 `dangerous`（多数用户会点击授予），导致权限形同虚设。
     - **安装/卸载时序竞态与旧版提权（Race Condition & `CVE-2019-2200`）**：合法应用 A 定义了 `signature` 级别自定义权限供生态内其他应用 X 使用，但应用 A 尚未安装或随后被卸载（在 Android < 10 环境下还存在因卸载/更新移除自定义权限后导致权限检查被绕过的 `CVE-2019-2200` 提权漏洞）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意应用抢先安装或趁空窗期抢注同名自定义权限

* **行为序列与强迫交互**：
  1. 攻击者通过分析已发布应用的清单、或预先预测后续版本/常见拼写错误，构造恶意应用 B。
  2. 恶意应用 B 抢在定义该权限的正版应用 A 安装之前（或趁正版应用 A 被卸载后的时序空窗期）诱导用户安装落地，亦或直接抢注孤立权限/拼写错误权限名。
  3. 恶意应用 B 在自身 `AndroidManifest.xml` 中使用 `<permission>` 标签抢先声明与目标组件受保护权限完全同名的自定义权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：将 `android:protectionLevel` 降级为 `normal` 实现零弹窗获权

* **行为序列与强迫交互**：
  1. 抢注同名权限时，恶意应用 B 将 `<permission>` 的 `android:protectionLevel` 属性恶意指定为 `normal` 等低保护级别（而非原设计意图中的 `signature`）。
  2. 随后恶意应用 B 在同一或关联恶意包中通过 `<uses-permission>` 请求该权限；由于 `normal` 级别只需声明即可由系统自动批准且无需同签名证书校验，也无需任何运行时弹窗确认，恶意应用即刻无声获得该自定义权限的完整持有身份。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨包接管受保护 IPC 组件并诱骗特权应用反向信任

* **行为序列与强迫交互**：
  1. 凭借抢注成功的自定义权限，恶意应用 B 可直接启动目标应用或生态应用 X 中原本受该自定义权限保护的 `Activity`、读写受保护的 `ContentProvider`、或向受孤立权限保护的 `BroadcastReceiver` 发送恶意广播，完全绕过原本的跨包访问隔离或同签名限制。
  2. 在孤立权限场景下，该漏洞还会引发反向信任危机：原本依赖该自定义权限鉴权的特权应用会被欺骗，误将恶意应用视为可信合法应用，进而主动加载恶意应用提供的文件或内容。
  3. 官方据此明确建议：使用 Android Lint（含 `CustomPermissionTypo` 检查）与统一命名规范排查拼写错误；确保所有用于保护组件的权限均在自身清单中显式声明 `<permission>`；在 Android >= 10 上为自定义权限使用专用且独立签名证书配合 `android:protectionLevel="signature"`；若仅需向同签名应用开放组件，推荐直接采用运行时签名校验替代自定义权限，彻底规避时序竞态风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android Developers 官方文档披露的自定义权限正确声明与防抢注清单配置模板（`AndroidManifest.xml`）：

* **1. 防止孤立权限：保护 `ContentProvider` 时必须同步显式定义并声明对应 `<permission>`**
```xml
<provider
    android:name="my.app.database.CommonContentProvider"
    android:readPermission="my.app.provider.READ"
    android:writePermission="my.app.provider.WRITE"
    android:exported="true"
    android:process=":myappservice"
    android:authorities="my.app.database.contentprovider"/>
```
同步在清单中声明 `<permission>` 与 `<uses-permission>`，防止其他恶意应用抢先注册该权限名：
```xml
<permission android:name="my.app.provider.READ"/>
<permission android:name="my.app.provider.WRITE"/>
<uses-permission android:name="my.app.provider.READ" />
<uses-permission android:name="my.app.provider.WRITE" />
```

* **2. 强制同签名隔离（Android >= 10）：使用 `android:protectionLevel="signature"`**
```xml
<permission
    android:name="my.custom.permission.MY_PERMISSION"
    android:protectionLevel="signature"/>
```
绑定至受保护组件（如 `.MyActivity`）：
```xml
<activity
    android:name=".MyActivity"
    android:permission="my.custom.permission.MY_PERMISSION"/>
```
同签名生态应用需在其清单中声明使用该权限：
```xml
<uses-permission android:name="my.custom.permission.MY_PERMISSION" />
```

* **3. 已知缺陷模式与历史 CVE 特征**
  * 无效权限名赋值特征：`android:permission=True` / `false`（任意大小写均视为无效输入，等效于拼写错误）。
  * 历史漏洞关联：`CVE-2019-2200`（Android < 10 环境下应用卸载或更新移除自定义权限后仍可被恶意应用绕过检查的提权漏洞，已在 Android 10 修复；但安装先后顺序与卸载空窗期导致的 `normal` 级抢注竞态风险依然存在，同签名场景官方优先推荐直接比对签名证书）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Custom Permissions | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/custom-permissions)
