# [sample] BlackRock 伪装 Flash Player 借 DexGuard 加固并内置俄储蓄银行协议与银行卡 CVC 覆盖层实样（a25bf4bd）

* **攻击类型**：密码框诱导（Credential Phishing） · Android 银行木马伪装多媒体播放器、DexGuard 运行期解密业务载荷、空白标签透明覆盖层 Activity 与本地俄语网银协议/银行卡 CVC 覆盖钓鱼
* **活跃时间与地区**：2024 年 · 俄语区 / 俄罗斯（内嵌 `ПАО Сбербанк` 俄罗斯联邦储蓄银行试点协议与多语种地域适配脚本） · 单个在野样本实体大小 `3,621,025` 字节（内含 `5,216,772` 字节 DEX、15 份 HTML/JS 资产与 29 项声明权限）；旧档案与本地实测未披露全网感染量与涉案金额
* **涉事软件与样本**：伪装桌面名 `Flash Player`；伪装目标品牌 `ПАО Сбербанк`（俄罗斯联邦储蓄银行）及 `Сбербанк Онлайн` 客户端；包名 `artwork.differ.kitchen`；恶意家族 `BlackRock`；壳入口 Application 类 `ALdKxTnSqDnMtXhHwBmBkNmRyLsKnChBbGdRxZbWzNpZhEhKf`；主入口 `security.sword.MainActivity`（声明 `LAUNCHER` 与 `android.app.role.SMS` 角色）；无障碍服务 `security.sword.AccesService`（无 `android:label` 与 `android:description`）；透明覆盖与敏感组件 `security.sword.Inject`、`security.sword.InjectCC`、`security.sword.Permission`、`security.sword.Admin`、`security.sword.Systems`、`security.sword.CommandService`（独立 `:cproc` 进程）、设备管理器 `Admins`、`SmsBroadcast`、`AlarmBroadcastReceiver`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_a25bf4bdb2ed9872.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Flash Player 冷启动与 DexGuard 运行期解密

* **行为序列与强迫交互**：
  1. 受害者侧载并点击桌面上的 `Flash Player` 图标启动应用（`targetSdk=28`、`debuggable=true`，主题为 `Theme.Translucent.NoTitleBar` 透明无标题样式）。
  2. 进程启动时，`Application.attachBaseContext()` 立即调用 DexGuard 运行时解密链路（`eaglehint -> figureride -> onematter -> voidnominee`），在内存中解密并装载 `security.sword.*` 业务类（静态 DEX 中完全隐藏了 `AccesService`、`Inject` 与跳转逻辑）。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装身份（`AndroidManifest.xml`）】**
> * `"Flash Player"`（伪装为常见多媒体播放器）

#### 阶段 2：跳转系统无障碍设置页与空描述服务隐蔽诱导

* **行为序列与强迫交互**：
  1. 运行期解密载荷完成装载后，拉起系统无障碍设置列表页（`Accessibility` -> `DOWNLOADED APPS`），列表中呈现名为 `Flash Player`（`Off`）的条目；因 `security.sword.AccesService` 未设置 `android:label` 与 `android:description`，系统列表与详情页均不显示任何功能用途说明（详情页显示 `No description provided.`）。
  2. 点击开关后系统弹出高危权限确认框询问是否允许 `Flash Player` 完全控制设备（`Allow Flash Player to have full control of your device?`）；真机测试中点击 `Deny` 拒绝后，应用退回桌面且未在离线环境下反复弹窗（呈 `GRACEFUL_STAY_OR_DEGRADE` 表现）。
* **真实诱骗原话 / 界面文案**：因引导 Activity 与跳转逻辑被 DexGuard 加密，静态阶段未提取到应用侧引导文字原话。

![阶段 2 实景（本样本实采）：真机测试捕获系统无障碍列表页显示 Flash Player（Off），无服务描述](../../assets/samples/android/a25bf4bdb2ed_raw_frame.png)

![阶段 2 实景（本样本实采）：真机 UTG 完整流程记录 Flash Player 从无障碍列表页进入服务详情页（无描述）、弹出系统高危授权框并点 Deny 退回桌面的全过程](../../assets/samples/android/a25bf4bdb2ed_utg_storyboard.png)

#### 阶段 3：透明覆盖 Activity 压栈与俄语储蓄银行协议/卡密表单窃密

* **行为序列与强迫交互**：
  1. 一旦用户授予无障碍权限，`security.sword.AccesService` 以 `notificationTimeout=50ms` 高频监听全局窗口状态与内容变化（`typeWindowStateChanged | typeWindowContentChanged`），并可读取窗口全部内容（`canRetrieveWindowContent="true"`）。
  2. 当监测到目标银行或金融应用切至前台时，恶意进程拉起设置了 `excludeFromRecents="true"`、`launchMode="singleTask"`、`android:label=""` 与透明背景图标（`@drawable/background`）的覆盖层容器 `security.sword.Inject` 或 `security.sword.InjectCC`，在最近任务栏完全隐身的前提下覆盖宿主应用。
  3. 覆盖层通过 WebView 加载包内本地资产：先以 `assets/offer.html` 展示伪装的俄语「俄罗斯联邦储蓄银行（`ПАО Сбербанк`）试点项目协议」获取受害者信任，随后通过 `assets/android/index.html` 呈现仿冒银行卡录入表单（结合 `getCountryCode()`/`getLanguageCode()` 地域适配脚本与多国卡组织图标），诱导输入卡号、有效期、卡片安全码 `CVC`、持卡人姓名、出生日期及地址。
* **真实诱骗原话 / 界面文案**：

> **【本地俄语银行试点协议钓鱼页（`assets/offer.html`）】**
> * `"Соглашение об участии в пилотном проекте Банка. Данное соглашение заключено между ПАО Сбербанк (далее - Банк) и клиентом ПАО Сбербанк, использующим автоматизированную систему Сбербанк Онлайн - защищенную систему дистанционного обслуживания клиента (далее - Клиент [1]) через мобильное приложение Сбербанк Онлайн"`（关于参与银行试点项目的协议。本协议由 ПАО Сбербанк（下称「银行」）与通过 Сбербанк Онлайн 移动应用使用 Сбербанк Онлайн 自动化系统（客户远程服务安全系统）的 ПАО Сбербанк 客户（下称「客户」）签订。）
>
> **【本地银行卡信息窃取表单字段（`assets/android/index.html`）】**
> * `"CVC"`（输入框占位提示，同步要求填写 `cardNumber` 卡号、`card-expiration` 有效期、`nameOnCard` 持卡人姓名、`firstname`/`lastname` 姓名及 `date-birth` 出生日期）

![阶段 3 实景（同行为序列俄语网银覆盖层参照）：仿冒俄罗斯储蓄银行 Сбербанк Онлайн 俄语登录 WebView 覆盖页，展示银行绿盾标志、手机核验提示及 ВОЙТИ В СБЕРБАНК ОНЛАЙН 登录按钮](../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

#### 阶段 4：短信验证码拦截与设备管理器持久驻留

* **行为序列与强迫交互**：
  1. 恶意软件同时声明 `android.app.role.SMS` 角色以及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 权限，并通过独立进程组件 `CommandService`（`:cproc`）及 `BOOT_COMPLETED` 自启广播接收器（`SmsBroadcast`、`AlarmBroadcastReceiver`）维持后台驻留与远控指令接收。
  2. 包内另附带 `assets/report/bank_report_for_card_template*.html` 与 `bank_statement*.html` 对账单模板，配合设备管理器 `Admins` 防止卸载，完成凭据窃取与银行短信验证拦截闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DexGuard 运行期解密与抗分析加固**：
  * `Application` 类 `artwork.differ.kitchen.ALdKxTnSqDnMtXhHwBmBkNmRyLsKnChBbGdRxZbWzNpZhEhKf` 在 `attachBaseContext()` 中经 `eaglehint -> figureride -> onematter -> voidnominee` 解密还原核心代码；`assets/*/libc763d2.so` 导出 `DebugBlocker`、`EmulatorDetector`、`HookDetector`、`RootDetector` 等反调试与反沙箱检测符号。
  * 静态 `classes.dex` 中完全检索不到 `security/sword`、`AccesService`、`ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 明文调用点；同时大量类与成员采用随机词混淆（如 `acquirefringe`、`loungedeputy`）并插入冗余算术干扰反编译。
* **隐身容器清单属性与本地资产布局**：
  * 敏感页面 `Permission`、`Admin`、`Systems`、`Inject`、`InjectCC` 的 `android:label` 均被设为空字符串 `""`，其余 Activity 使用随机小写字母串标签（如 `ayiztuoyfjnqyipjpnn`、`kybqisbosbulzxuowqghyfqmgkzha`）；`Inject` 与 `InjectCC` 叠加 `excludeFromRecents="true"`、`launchMode="singleTask"` 与 `android:icon="@drawable/background"`，避免在多任务切换栏暴露钓鱼窗。
  * `res/xml/accessibility_service_config.xml` 开启 `typeWindowContentChanged|typeWindowStateChanged`、`canRetrieveWindowContent="true"`、`notificationTimeout="50"`，未配置 `android:description`；内嵌 15 份 HTML/JS 钓鱼与模板资产（含 `assets/offer.html`、`assets/android/index.html`、`assets/report/bank_report_for_card_template*.html`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部 URL（本篇基于本地实样静态逆向与真机 UTG 实测档案重构，样本源自 `MalwareBazaar_2022_2026` 样本池）。
* **真实下载样本**：
  * SHA-256：`a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_a25bf4bdb2ed9872.apk`
