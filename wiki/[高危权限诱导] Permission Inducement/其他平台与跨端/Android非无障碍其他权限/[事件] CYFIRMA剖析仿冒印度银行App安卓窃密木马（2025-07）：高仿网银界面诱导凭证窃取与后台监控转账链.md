# [事件] CYFIRMA剖析仿冒印度银行App安卓窃密木马（2025-07）：高仿网银界面诱导凭证窃取与后台监控转账链

* **攻击类型**：仿冒金融应用侧载钓鱼与权限滥用（两阶段 Dropper 投递、未知来源安装诱导、高仿网银登录与借记卡信息收割、短信 OTP 截获与 USSD 呼叫转移滥用）
* **活跃时间与地区**：2025-04-03（观测样本日期）至 2025-07-25（报告发布日期） · 印度（仿冒印度正规银行应用；单包体积 7,074,816 字节，报告未披露具体感染设备数或涉案金额）
* **涉事软件与样本**：
  * **伪装形态**：高仿印度正规银行移动应用（含假更新弹窗与网银账号/借记卡核验界面）
  * **Dropper（Base Payload）SHA-256**：`ee8e4415eb568a88c3db36098b7ae8019f4efe565eb8abd2e7ebba1b9fb1347d`（内置 `assets/app-release.apk`）
  * **Main Payload SHA-256**：`131d6ee4484ff3a38425e4bc5d6bd361dfb818fe2f460bf64c2e9ac956cfb13d`
  * **C2 基础设施**：Firebase Realtime Database（`user/<userID>` 节点，分析时处于需鉴权活跃状态）与 Firebase Cloud Messaging（FCM，硬编码 Sender ID、API Key、App ID、Crash Reporting Key 与 Storage Bucket）
  * **核心类与布局文件**：`PermissionActivity`、`MainActivity`、`Account`、`Debit`、`AutostartHelper`；布局 `activity_account.xml`、`activity_debit.xml`、`activity_customer.xml`、`activity_finalscreen.xml`
  * **高危权限**：Dropper 申请 `ACCESS_NETWORK_STATE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`；主载荷申请 `READ_SMS`、`SEND_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_PHONE_STATE`、`READ_PHONE_NUMBERS`、`POST_NOTIFICATIONS`、`RECEIVE_BOOT_COMPLETED`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印度银行品牌引流与 Dropper 侧载安装

* **行为序列与强迫交互**：
  1. 攻击者以印度主流正规银行的图标、应用名称与视觉主题封装一阶段 Dropper APK，绕过 Google Play 官方商店审核分发至受害者设备（样本于 2025-04-03 被观测）。
  2. 报告指出，此类针对印度银行用户的恶意 APK 通常经由短信钓鱼（Smishing）、伪造银行邮件、WhatsApp 等即时通讯链接、假冒客服电话（Vishing）、高仿银行网站、SEO 投毒、仿冒第三方应用商店及二维码/NFC 等渠道诱骗下载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（报告列举的常见短信钓鱼诱饵）】**
> * 报告在分析此类印度银行木马常见分发手法时指出，短信钓鱼常以账户异常触发恐慌，例如发送 `"Your bank account is locked. Click here to verify."`（“您的银行账户已被锁定。点击此处进行验证。”）；针对该样本本身的具体引流短信原文未在报告中披露。

#### 阶段 2：假更新弹窗诱导开启「安装未知应用」并静默释放主载荷

* **行为序列与强迫交互**：
  1. 受害者启动 Dropper 后，应用立即弹出伪造的应用更新提示框诱导点击。
  2. `PermissionActivity` 检测 `REQUEST_INSTALL_PACKAGES` 权限状态；在 Android 8.0（API 26）及以上设备若尚未授权，应用直接跳转至系统“管理未知应用来源（Manage Unknown App Sources）”设置页诱导用户开启权限。
  3. Dropper 利用 `Handler` 延迟重试检测授权结果；一旦权限获批，立即启动携带 `INSTALL_NOW` 标志的 `MainActivity`，将 `assets` 目录中的 `app-release.apk` 写入外部存储并通过 `FileProvider` 生成 URI 触发安装二阶段主载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 动态分析显示，Dropper 执行后先展示伪造更新弹窗（fake update popup）诱使用户点击确认，随后弹出并引导用户开启系统“Install Unknown Apps”（安装未知应用）开关。

#### 阶段 3：主载荷隐藏图标、索取高危权限与高仿网银表单收割

* **行为序列与强迫交互**：
  1. 主载荷安装完成后，通过在 Manifest 中将主 Activity 的 category 设为 `INFO` 替代 `LAUNCHER`，使其从设备桌面与应用列表中隐身，并在后台申请读写与发送短信（`READ_SMS`、`SEND_SMS`、`RECEIVE_SMS`）、`READ_PHONE_STATE`、`READ_PHONE_NUMBERS`、`POST_NOTIFICATIONS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `RECEIVE_BOOT_COMPLETED`。
  2. 应用随后加载高度仿冒印度正规银行界面的本地钓鱼视图（对应 `activity_account.xml`、`activity_debit.xml`、`activity_customer.xml` 等页面），按模块实施强迫格式校验以提升欺骗性：
     * `Account` 模块验证用户输入至少 10 位手机号与至少 4 位移动银行 PIN（MPIN），格式不符则提示错误；
     * `Debit` 模块校验 19 位银行卡号、3 位 CVV 与 4 位 ATM PIN，任一项不符合长度要求即弹出 Toast 警告并阻止提交。
  3. 捕获的数据在本地通过 `SharedPreferences`（键值对 `"check" = "false"`、`"id"`）暂存，并同步写入 Firebase Realtime Database 的 `user/<userID>` 路径。
* **真实诱骗原话 / 界面文案**：原文未披露主载荷高仿银行登录及借记卡核验表单上的逐字文本，仅确认其仿冒正规银行 UI 并对手机号、MPIN、卡号、CVV 及 ATM PIN 实施前端输入校验提示。

#### 阶段 4：实时 OTP 短信截获、SIM 信息画像与 FCM 驱动呼叫转移

* **行为序列与强迫交互**：
  1. 主载荷注册短信监听逻辑实时解析入站短信 PDU，提取发件人号码、短信正文与接收时间戳，同时调用 `SubscriptionManager` 采集当前活动 SIM 卡槽索引、运营商名称与本机号码存入 `LinkedHashMap`。
  2. `sendMessage` 方法异步将包含发件人、收件人、短信内容、时间戳及消息类型的完整数据上传至 Firebase Realtime Database，使攻击者实时截获银行 OTP 验证码绕过双因素认证。
  3. 应用接收来自 FCM 的推送指令并解析 `title`、`message`、`number` 与 `carrier` 字段，利用远程呼叫及 USSD 能力自动构造执行 `**21*<number>#`（启用无条件呼叫转移）或 `##21#`（停用呼叫转移），将银行来电与语音验证静默转接至攻击者号码；同时借 `AutostartHelper` 与 `RECEIVE_BOOT_COMPLETED` 维持重启自启与持久后台运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **模块化两阶段投递结构**：
  * Dropper 借助 `ACCESS_NETWORK_STATE` 仅在联网稳定时外传，利用 `QUERY_ALL_PACKAGES` 探测已安装银行及安全应用画像；核心投递逻辑位于 `PermissionActivity` 与 `MainActivity`，通过 `INSTALL_NOW` 标志与 `FileProvider` 将内置 `assets/app-release.apk` 落地安装。
* **隐身、持久化与独立功能类**：
  * 主载荷将入口 Activity 类别设置为 `INFO` 而非 `LAUNCHER` 实现桌面隐藏；内置 `AutostartHelper` 配合 `RECEIVE_BOOT_COMPLETED` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 防止系统休眠查杀。
  * 业务模块拆分明确：`Account` 类负责手机号与 MPIN 校验收割，`Debit` 类负责借记卡号、CVV 与 ATM PIN 校验收割，UI 依赖 `activity_account.xml`、`activity_debit.xml`、`activity_customer.xml`、`activity_finalscreen.xml` 等资源文件。
* **Firebase 混合 C2 与电信劫持**：
  * 硬编码 Firebase 配置（Sender ID、API Key、App ID、Crash Reporting Key、Storage Bucket）连接 Realtime Database（`user/<userID>`）与 FCM；`sendMessage` 负责实时短信回传，FCM 下发远控参数驱动 USSD 呼叫转移（`**21*number#` / `##21#`）与未授权外呼。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ANDROID MALWARE POSING AS INDIAN BANK APPS - CYFIRMA](https://www.cyfirma.com/research/android-malware-posing-as-indian-bank-apps)
