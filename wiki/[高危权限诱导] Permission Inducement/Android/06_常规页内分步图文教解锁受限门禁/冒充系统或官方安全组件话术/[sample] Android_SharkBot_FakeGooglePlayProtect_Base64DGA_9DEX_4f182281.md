# [sample] Android_SharkBot_FakeGooglePlayProtect_Base64DGA_9DEX_4f182281（SharkBot 仿冒 Google Play Protect 木马：15 权限 9 项高危原语与 Base64 伪随机 C2 域实样）

* **攻击类型**：高危权限诱导 · 假冒系统级安全引擎 `Google Play Protect` + 推送通知与 WebView 分步图文诱开无障碍 + 9 项 DEX 原语自动填单转账（ATS）
* **活跃时间与地区**：首次捕获日期 `2021-11-18` · 在野银行木马投放样本（`live_malwarebazaar` 归档实样）
* **涉事软件与样本**：
  * **恶意家族**：`SharkBot`
  * **伪装桌面名称 / 包名**：`Google Play Protect` / `com.esqftazog8dbotp2fx.fihbgevw2svjeq0d`（随机双段包名，`targetSdk=30`，APK 体积 `4,353,808` 字节）
  * **残余换皮马甲名**：ARSC 及内置 WebView 引导页中残留 `Weather PRO++` / `Weather PRO+` 图文指引
  * **签名证书**：泄露的 AOSP 测试签名（`android@android.com`）
  * **C2 域名（含 Base64 编码特征）**：`hxxp://c2hhcmtlzdq3cg9qqkk[.]info/`（Base64 解码呈现 `sharked47poqb` 特征）、`hxxp://nddwb2pcstlmsedgzgz[.]top/`
  * **声明高危权限（核心启用 15 项，Manifest 含 20 项声明）**：`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES` 等（并启用无障碍与通知访问能力）
  * **SHA-256**：`4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee`
  * **本地样本总库路径**：
    * 原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_4f1822817690_4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip`
    * 拆包实体 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_4f1822817690d899.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充系统官方安全品牌 `Google Play Protect` 诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者将木马桌面名称与通知身份直接伪装为 Android 系统官方安全防护品牌 `Google Play Protect`，同时使用随机生成的双段长包名 `com.esqftazog8dbotp2fx.fihbgevw2svjeq0d` 与泄露的 AOSP 测试证书（`android@android.com`）进行签名打包。
  2. 应用在安装阶段仅呈现紧凑的 15 项核心权限足迹（Manifest 共声明 20 项权限），利用受害者对系统自带防护组件的天然信任诱导侧载安装。
* **真实诱骗原话 / 界面文案**：
  * 应用以系统内置安全品牌 `Google Play Protect` 名义作为桌面图标与通知发送方身份，原文未单独披露安装落地页话术。

#### 阶段 2：推送催促与内嵌 WebView 残余换皮图文分步导权

* **行为序列与强迫交互**：
  1. 应用启动并向受害者发送伪装为 `Google Play Protect` 的推送消息，催促用户前往系统设置开启无障碍服务与通知访问权限。
  2. 端内弹出内嵌 HTML/JS 构造的白色 WebView 引导页。值得注意的是，尽管应用对外品牌切为 `Google Play Protect`，其 ARSC 资源文本与内嵌 WebView 引导页仍残留早期批量换皮马甲 `Weather PRO++` / `Weather PRO+` 的图文步骤：标题要求开启无障碍服务，中间以三步带手势图标的示意图（`1. Accessebility`［拼写错误］→ `2. Weather PRO++ Off` → `3. Use service` 开关）手把手演示点击路径，底部设置醒目的绿色 `GO TO SETTINGS` 跳转按钮。
* **真实诱骗原话 / 界面文案**：

> **【WebView 引导页与 ARSC 残余诱导文案】**
> * `"ENABLE WEATHER PRO+ SERVICE IN ACCESSIBILITY SETTINGS!"`（在无障碍设置中启用 WEATHER PRO+ 服务！）
> * `"GO TO SETTINGS AND FOLLOW THESE STEPS:"`（前往设置并按以下步骤操作：）
> * `"1. Accessebility — Screen readers, display, interaction controls"`（1. 无障碍［原文拼作 Accessebility］——屏幕阅读器、显示、交互控制）
> * `"2. Weather PRO++ — Off"`（2. Weather PRO++ —— 关闭状态）
> * `"3. Use service"`（3. 使用服务）
> * `"GO TO SETTINGS"`（前往设置）
> * `"Enable service in order to use Weather..."`（ARSC 残余换皮提示文本：启用服务以使用 Weather……）

![阶段 2 实景（本样本实采）：模拟器运行期间呈现的 Weather PRO++ 残余换皮无障碍引导页全屏实景](../../../../assets/samples/android/4f1822817690_emu_step1.png)

![阶段 2 实景（本样本包内实提）：内嵌白色 WebView 三步图文指引与底部 GO TO SETTINGS 按钮原始资产画面](../../../../assets/samples/android/4f1822817690_apk_webview_overlay.png)

#### 阶段 3：跳转系统设置完成无障碍与通知访问授权

* **行为序列与强迫交互**：
  1. 受害者点击底部的 `GO TO SETTINGS` 按钮后被引导跳转至 Android 系统无障碍设置列表。
  2. 受害者按照三步图文指示在列表中定位对应条目并打开 `Use service` 开关，同时在后续引导中开启通知监听/访问能力，使恶意应用同时掌握窗口读取、手势派发、无障碍悬浮层绘制及通知拦截权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统页内的额外独立施害方文案。

#### 阶段 4：全栈 ATS 自动填单转账与 Base64 域 C2 回传收割

* **行为序列与强迫交互**：
  1. 获权后，木马借助 `TYPE_ACCESSIBILITY_OVERLAY`（`type_accessibility_overlay`）悬浮覆盖层遮蔽目标银行应用界面，并调用无障碍手势派发（`a11y_dispatch_gesture`）、节点查找（`a11y_find_by_id` / `a11y_find_by_text`）、窗口内容读取（`a11y_window_content`）及全局动作（`a11y_global_action`）原语，在用户银行 App 中全自动填单发起转账（ATS）。
  2. 期间利用锁屏 PIN 检测（`keyguard_pin_check`）与短信/通知权限静默拦截双因素认证（2FA）短信及银行通知，同时结合 `webview_js_interface` 与 `dynamic_dex_loader` 动态加载远端扩展逻辑，并与 Base64 构造的伪随机 C2 域名（`hxxp://c2hhcmtlzdq3cg9qqkk[.]info/`、`hxxp://nddwb2pcstlmsedgzgz[.]top/`）通信回传窃密数据与接收指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（获权后由无障碍叠加层与后台自动化脚本执行静默拦截与转账）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳 DEX 与高危原语实测**：样本含 1 个未加壳 `classes.dex`（`7,198,012` 字节），无商用加壳特征；Manifest 声明 20 项权限（核心启用 15 项），内嵌 HTML/JS 资产 2 份。
* **DEX 一次性命中的 9 项高危原语**：
  * 无障碍控制 5 项：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`。
  * 叠加、锁屏与动态扩展 4 项：`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader`。
* **Base64 编码特征 C2 与伪造身份痕迹**：
  * 主 C2 域 `c2hhcmtlzdq3cg9qqkk[.]info` 的子域前缀为 Base64 编码构造（解码呈现 `sharked47poqb` 家族特征），辅域为 `nddwb2pcstlmsedgzgz[.]top`。
  * 外部展示名称强行切标为 `Google Play Protect`，但包名 `com.esqftazog8dbotp2fx.fihbgevw2svjeq0d` 为随机生成且签名为泄露 AOSP 测试钥 `android@android.com`，ARSC 与 WebView 资产则残留未清理干净的 `Weather PRO++` / `Weather` 批量换皮文本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本篇为本地样本深度静态/动态实证档案）
* **真实下载样本**：
  * 家族归档样本 `SharkBot`（`live_malwarebazaar` 在野实样）｜SHA-256：`4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee`
  * 本地样本总库原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_4f1822817690_4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip`
  * 本地样本总库拆包 APK：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_4f1822817690d899.apk`
