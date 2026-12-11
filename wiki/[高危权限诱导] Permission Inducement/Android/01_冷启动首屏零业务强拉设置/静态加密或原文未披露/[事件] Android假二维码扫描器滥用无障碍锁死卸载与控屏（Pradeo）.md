# [事件] Android假二维码扫描器滥用无障碍锁死卸载与控屏（Pradeo）

* **攻击类型**：高危权限诱导 · 假冒工具类应用（QR-Code Scanner）通过钓鱼链接分发并滥用 Android 无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）实施自授权限、防卸载/防恢复出厂锁死、屏幕与键盘输入窃听、OTP 拦截及短信蠕虫扩散
* **活跃时间与地区**：2024-07-09 公开披露（报告内嵌图档记录时间为 2022-10-27） · 德国/欧洲及全球 Android 移动端 · 原文未披露具体感染规模与涉案金额，分析样本由 Pradeo Security 在受保护移动设备上拦截并中和
* **涉事软件与样本**：伪装应用名 `QR-Code Scanner` ｜ 包名 `com.square.boss` ｜ 目标平台 Android ｜ 分发渠道：短信钓鱼链接（Phishing-Link）及非官方应用商店 ｜ 核心滥用权限与广播：`android.permission.BIND_ACCESSIBILITY_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.QUICKBOOT_POWERON`、`android.permission.RECEIVE_LAUNCH_BROADCASTS`、`android.permission.GET_TASKS`、`android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.RECEIVE_SMS`、`android.permission.READ_SMS`、`android.permission.WRITE_SMS`、`android.permission.SEND_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.RECEIVE_BOOT_COMPLETED`；自启动广播动作 `android.intent.action.BOOT_COMPLETED`、`com.htc.intent.action.QUICKBOOT_POWERON`、`android.intent.action.QUICKBOOT_POWERON`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与钓鱼分发

* **行为序列与强迫交互**：
  1. 攻击者通过非官方应用商店或短信（SMS）向受害者发送钓鱼链接（Phishing-Link），诱导其下载安装名为 `QR-Code Scanner`（包名 `com.square.boss`）的 Android 应用。
  2. 该应用在图标与名称上完全伪装成常规二维码扫描工具，不引发用户怀疑；此外在后期扩散阶段，已感染设备还会向受害者通讯录全部联系人发送包含同一钓鱼链接的短信，利用熟人号码提升受害者点击安装的成功率。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼短信与落地页的具体文字内容。

#### 阶段 2：端内无功能空壳与循环强迫授权限

* **行为序列与强迫交互**：
  1. 用户启动 `QR-Code Scanner` 后，应用实际上根本不提供任何二维码扫描功能。
  2. 应用立即向用户发送通知/弹窗提示，要求授予攻击所需的无障碍辅助服务权限（`android.permission.BIND_ACCESSIBILITY_SERVICE` / 系统设置中的 "Bedienungshilfen / Zugänglichkeit"）。
  3. 只要用户拒绝或未同意授权，应用就会不断重复发送相同的授权请求提示，形成持续打扰以逼迫用户放行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 启动应用后不提供任何扫码功能，立即持续推送通知/提示要求用户授予无障碍辅助服务权限（原文德语转述："Sofort sendet die Anwendung eine Benachrichtigung, die dazu auffordert, die Zugangsoption zu gewähren, die für die Ausführung des Angriffs erforderlich ist. Solange der Benutzer nicht zustimmt, sendet die Anwendung immer wieder die gleiche Aufforderung zur Genehmigung."，直译：应用立即发送一条通知，要求授予实施攻击所需的无障碍访问选项；只要用户不同意，应用就会反复发送相同的授权请求）。

#### 阶段 3：静默自授高危权限与防卸载/防重置锁死

* **行为序列与强迫交互**：
  1. 一旦用户授予无障碍权限，恶意程序即可操控整个屏幕（模拟点击、滑动等交互）与键盘，在用户完全无感知的情况下自动批准自身后续发起的各项权限请求（如短信读写与发送、悬浮窗、忽略电池优化等）。
  2. 为确保持久化驻留，恶意软件利用无障碍权限与自启动广播在设备重启后自动拉起进程，阻止系统将其休眠或强行终止，并防止自身所获权限被撤销。
  3. 当受害者察觉异常并试图从桌面或系统设置中卸载该应用，甚至尝试执行恢复出厂设置（包括通过第三方设备发起重置）时，恶意服务利用无障碍控制能力实时拦截并阻断卸载与重置操作，使受害者陷入“无法卸载也无法重置设备”的困境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：应用列表侦察、键盘屏幕窃密与银行欺诈收割

* **行为序列与强迫交互**：
  1. 恶意程序首先调用 `QUERY_ALL_PACKAGES` 等能力获取受害者设备上已安装的应用程序列表，筛选具有高价值目标的金融银行或电子商务应用（一旦发现受害者使用银行或电商 App，便重点监控其操作）。
  2. 当受害者在银行或电商等敏感界面输入或浏览数据时，恶意程序通过无障碍服务实时读取屏幕显示内容与键盘输入记录（包括登录账号、密码、信用卡号等），并将数据回传至远程服务器。
  3. 在攻击者登录受害者账户或使用其信用卡发起欺诈性银行交易/支付时，恶意程序借助短信权限（`RECEIVE_SMS`、`READ_SMS`）或通知读取能力拦截一次性临时验证码（OTP），从而绕过所有基于短信或通知验证码的身份核验与支付确认机制（Pradeo 指出仅基于生物特征的验证协议可抵御该截获）。
  4. 同时，恶意软件调用 `SEND_SMS` 权限向受害者通讯录中的所有联系人发送携带钓鱼链接的短信，借由熟人号码关系链实现横向传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

Pradeo 安全实验室披露的样本（`QR-Code Scanner`，包名 `com.square.boss`）清单权限与自启动广播配置特征如下：

* **声明及利用的核心系统权限**：
  * `android.permission.BIND_ACCESSIBILITY_SERVICE`（读取屏幕内容与键盘输入、模拟点击与手势、打开或关闭应用、静默自授权限、阻断卸载与恢复出厂）
  * `android.permission.QUERY_ALL_PACKAGES`（枚举全量已安装应用以识别银行与电商目标）
  * `android.permission.GET_TASKS`（监测前台任务栈活动）
  * `android.permission.SYSTEM_ALERT_WINDOW`（悬浮窗遮罩与界面干扰）
  * `android.permission.RECEIVE_SMS` / `android.permission.READ_SMS` / `android.permission.WRITE_SMS` / `android.permission.SEND_SMS`（拦截支付与登录短信验证码、篡改或隐藏短信、向联系人批量群发钓鱼扩散短信）
  * `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（绕过系统电池优化与休眠限制，维持后台驻留）
  * `android.permission.RECEIVE_BOOT_COMPLETED` / `android.permission.QUICKBOOT_POWERON` / `android.permission.RECEIVE_LAUNCH_BROADCASTS`（开机与快速启动保活）
* **监听的系统自启动广播动作**：
  * `android.intent.action.BOOT_COMPLETED`
  * `com.htc.intent.action.QUICKBOOT_POWERON`
  * `android.intent.action.QUICKBOOT_POWERON`
* **对抗清除特征**：因恶意服务在无障碍层主动拦截用户从主屏幕、系统设置执行的卸载及出厂重置流程，常规端侧点击卸载失效，Pradeo 在处置建议中指出需依赖支持前置拦截/强制卸载的安全方案（如 Pradeo Security / Pradeo Security for Samsung）、设备管理方案（UEM/MDM）或通过 `adb` 命令行实施强制卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pradeo (2024-07-09) — Analysis of Malware Abusing Android Accessibility Services](https://blog.pradeo.com/de/bedienungshilfen-mobilgeraeten-malware-analyse)
