# [sample] BankBot「Postegro」空壳 DEX 加 Native 解密高熵载荷并英土双语强推无障碍案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、Native 层高熵密文动态加载、空壳 DEX 对抗、英土双语 WebView 分步引导、拒权循环重拉与设备管理器反卸载
* **活跃时间与地区**：2023 年（归档于 `MalwareBazaar_2022_2026` 样本池） · 土耳其（通知横幅、无障碍服务说明及按钮提示采用土耳其语，权限与引导卡片正文混用英文） · 原生 Native 加固 APK，体积 `699,239` 字节（明文壳 `classes.dex` 仅 `7,168` 字节 / `30` 个类，核心载荷藏于 `460,684` 字节高熵资源与 50 个加密 `assets` 分片）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：虚构应用外壳名称 `Postegro` / 包名 `com.themdont25`
  * **伪装无障碍服务名 / 服务类**：`Postegro`（复用 `@string/a`） / `com.themdont25.p075h`（配置资源 `res/xml/fpvlq.xml`，声明 `typeAllMask`、`canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows`、`isAccessibilityTool="false"`，全局通配监听）
  * **Native 解密与设备管理器配置**：`lib/arm64-v8a/libZyRnrN.so`（导出 `Java_com_themdont25_KJzpnjM_JDLxIs`）；设备管理器策略 `res/xml/sznlbpvzx.xml`（申请 `wipe-data`、`reset-password`、`force-lock`、`disable-camera`）
  * **恶意家族**：`BankBot`
  * **声明高危权限（Manifest 实测声明 33 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SMS_DELIVER` 高优先级接收器与通知监听服务
  * **样本 SHA-256**：`a8c0df9563d945f286f7a5e73ec5a134362a28b6abe9400b2589b7eef91726cf`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_a8c0df9563d945f2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：空壳启动 Native 解密载荷并连续索取电话与短信运行时权限

* **行为序列与强迫交互**：
  1. 样本以 `Postegro` 为名伪装诱导安装。进程冷启动时，自定义 `Application` 类 `com.themdont25.KJzpnjM` 在 `attachBaseContext` 中立即调用 Native 方法 `JDLxIs`（位于 `libZyRnrN.so`），动态解密高熵密文资源 `res/raw/dciwqlhgujksf`（`460,684` 字节）与 50 个随机长名 `assets` 分片，通过反射在内存中释放并还原全套业务组件（`GrantPermissionsActivity`、`p012p` 等）。
  2. 解密载荷接管后，首先进入 `GrantPermissionsActivity` 连续弹窗索取高危运行时权限：先请求拨打与管理通话权限（`Allow Postegro to make and manage phone calls?`），随即请求发送与查看短信权限（`Allow Postegro to send and view SMS messages?`），为后续拦截短信验证码与通话状态放行通道。
* **真实诱骗原话 / 界面文案**：

> **【启动期连续运行时权限请求弹窗（真机 UTG 实采）】**
> * 通话权限弹窗：`"Allow Postegro to make and manage phone calls?"`（“允许 Postegro 拨打和管理电话吗？”）
> * 短信权限弹窗：`"Allow Postegro to send and view SMS messages?"`（“允许 Postegro 发送和查看短信吗？”）

![阶段 1 实景（本机实拍）：SHA-256 前缀 a8c0df9563d9 样本真机 UTG 首帧实采画面，在启动期即由 GrantPermissionsActivity 弹出通话权限请求对话框 Allow Postegro to make and manage phone calls?](../../../../assets/samples/android/a8c0df9563d9_raw_frame.png)

#### 阶段 2：桌面悬挂土耳其语通知横幅与 WebView 分步引导页（`p012p`）

* **行为序列与强迫交互**：
  1. 完成通话与短信授权后，应用切回桌面并立即在顶部通知栏挂出不可忽略的土耳其语常驻通知卡片：标题 `"Servisi etkinleştirin"`（启用服务），副标题 `"Postegro"`。
  2. 紧接着自动拉起名为 `p012p` 的空白白底 `WebView` 诱导页面，页面未提供任何业务功能，在顶部持续压栈显示 `"Servisi etkinleştirin / Postegro"` 通知横幅的同时，中央直接用英文分步指示用户开启无障碍服务并设置单一蓝色按钮 `"Open Settings"`，底部另附灰色胶囊提示条提醒启用 `Postegro` 设置，全程不提供任何“取消”或“跳过”按钮。
* **真实诱骗原话 / 界面文案**：

> **【常驻通知横幅与 `p012p` WebView 引导页文案（真机 UTG 实采）】**
> * 顶部常驻通知横幅：`"Servisi etkinleştirin / Postegro"`（“启用服务 / Postegro”）
> * WebView 诱导卡片正文：`"Enable Accessibility Service / • Find 'Postegro' / • Set switch ON"`（“启用无障碍服务 / • 找到 ‘Postegro’ / • 将开关拨至开启”）
> * 主引导按钮：`"Open Settings"`（“打开设置”）
> * 底部灰色提示条：`"Lütfen Postegro ayarını etkinleştirin"`（“请启用 Postegro 设置”）

#### 阶段 3：进驻系统无障碍列表、服务说明充当指令及拒权循环重拉

* **行为序列与强迫交互**：
  1. 点击 `"Open Settings"` 后，页面跳转至系统 `Accessibility`（无障碍）服务列表，列表 `DOWNLOADED APPS` 下展示 `Postegro (Off)` 条目，期间顶部 `"Servisi etkinleştirin / Postegro"` 通知横幅仍持续驻留。
  2. 点入 `Postegro` 服务详情页后，界面展示 `"Use Postegro"` 开关与 `"Postegro shortcut (Hold volume keys)"`；其底部服务说明栏（对应 `AndroidManifest.xml` 中 `res/xml/fpvlq.xml` 引用的 `android:description` `@string/hssaAnk`）并未解释服务用途，而是赤裸填写一句命令式土耳其语 `"Erişebilirlik Servisileri Etkinleştirme"`（“启用无障碍服务”）。
  3. 真机 UTG 实测（共 `11` 帧）显示，当用户拒绝授权并退回后，样本在 2.0 秒与 10.5 秒内**反复重拉 `p012p` WebView `"Enable Accessibility Service / Open Settings"` 诱导弹窗**（`RELAUNCHED_LURE_DIALOG`），且顶部通知横幅始终不消失，形成无退路的强迫重试闭环。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务说明及重复拉起引导文案（`strings.xml` / 真机 UTG 实采）】**
> * 系统无障碍服务名称（`@string/a`）：`"Postegro"`
> * 系统无障碍服务说明（`@string/hssaAnk`）：`"Erişebilirlik Servisileri Etkinleştirme"`（“启用无障碍服务”）
> * 拒权后重复弹窗：`"Enable Accessibility Service / • Find 'Postegro' / • Set switch ON / Open Settings"`（“启用无障碍服务 / • 找到 ‘Postegro’ / • 将开关拨至开启 / 打开设置”）

![阶段 3 实景（本机实拍）：SHA-256 前缀 a8c0df9563d9 样本 11 帧真机 UTG 完整流转图，完整记录通话与短信权限申请、桌面悬浮通知 Servisi etkinleştirin、p012p WebView 引导页（Enable Accessibility Service / Open Settings）、系统无障碍列表 Postegro 项、命令式说明 Erişebilirlik Servisileri Etkinleştirme，以及拒权返回后 2s 与 10.5s 持续重拉诱导弹窗的逼权循环](../../../../assets/samples/android/a8c0df9563d9_utg_storyboard.png)

#### 阶段 4：全局交互接管与设备管理器反卸载驻留

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `Postegro` 无障碍服务，实现了隐蔽加载的 `com.themdont25.p075h` 服务随即绑定并激活 `typeAllMask`、`canRetrieveWindowContent="true"` 与 `flagRetrieveInteractiveWindows` 全窗口读取与跨应用交互能力。
  2. 结合配套高优先级 `SMS_DELIVER` 短信接收器、通知监听服务及设备管理器策略 `res/xml/sznlbpvzx.xml`（包含 `wipe-data`、`reset-password`、`force-lock`、`disable-camera`）与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，木马可在后台实施银行业务覆盖层凭据窃取、短信 OTP 截获及防撤权反卸载抵抗。
* **真实诱骗原话 / 界面文案**：原文未披露获权后覆盖层或防卸载阶段的具体界面文本。

---

### 真实样本静态逆向与代码对抗特征

* **空壳 DEX 与 Native 高熵解密架构**：
  * 样本 APK 体积 `699,239` 字节，静态可见的 `classes.dex` 仅为 `7,168` 字节（仅含 30 个类，除 `KJzpnjM`、`R`、`BuildConfig` 外其余为空壳类）；`AndroidManifest.xml` 中声明的无障碍服务 `com.themdont25.p075h` 与引导 `Activity`（`p012p`、`p015k`、`p020a`、`p016j` 等）在静态 DEX 字符串表中均零命中。
  * 真正核心逻辑与 UI 流转全部加密存储于高熵二进制文件 `res/raw/dciwqlhgujksf`（`460,684` 字节，无 ZIP/ELF/DEX 魔数）及 50 个随机命名的 `assets` 分片（如 `assets/com5.cgZz`）中，并在 `Application.attachBaseContext` 阶段由 `lib/arm64-v8a/libZyRnrN.so` 导出的混淆 C++ 函数 `Java_com_themdont25_KJzpnjM_JDLxIs` 完成解密并经 `CallStaticObjectMethod` / `NewObject` 反射加载运行。
* **Manifest 与资源层静态锚点**：
  * `res/values/strings.xml` 静态仅保留 2 条核心字符串：`a` = `Postegro`（桌面名、无障碍服务名与设备管理器名三者复用）、`hssaAnk` = `Erişebilirlik Servisileri Etkinleştirme`。
  * `res/xml/fpvlq.xml`：无障碍配置声明 `typeAllMask`、`canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows`；未声明 `android:isAccessibilityTool`。
  * `res/xml/sznlbpvzx.xml`：设备管理器权限列表涵盖 `wipe-data`、`reset-password`、`force-lock`、`disable-camera`，Manifest 实测共声明 33 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS` 等高危能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与真机 UTG 实采分析；关联主线事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md`）
* **真实下载样本**：
  * 样本归属：`MalwareBazaar_2022_2026` 样本池
  * 样本 SHA-256：`a8c0df9563d945f286f7a5e73ec5a134362a28b6abe9400b2589b7eef91726cf`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_a8c0df9563d945f2.apk`
