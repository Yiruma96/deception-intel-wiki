# [sample] Sova（`com.card.gift` / `f3fc80a8`）仿 PancakeSwap 钱包与动画鼠标高仿系统设置诱导凭据窃取样本剖析

* **攻击类型**：Android 移动银行与加密钱包覆盖层木马 · 离线 HTML 动画引导无障碍授权 + 死链假拒绝暗黑模式 + 交易密码/OTP 收割
* **活跃时间与地区**：2023 年 3 月（样本首次记录 `2023-03-12`） · 多语种投放（内置英语、波兰语、法语、土耳其语提示资源，并附带面向印度 NPCI 支付体系的 OTP 提取规则） · 原文未披露具体发案数量与涉案金额
* **涉事软件与样本**：伪装桌面与无障碍服务名称 `PancakeSwap`（加密资产 DeFi 钱包）、离线引导页伪装 `Chrome` | 包名 `com.card.gift`（内部组件沿用 `com.tapston.burgerking.*`） | `minSdk=24` / `targetSdk=32`（大小 `4,679,716` 字节） | 调试自签证书 `CN=Android Debug, OU=Android, O=Unknown, C=US` | 所属恶意家族 `Sova` | 高危组件与权限：`AppAccessibilityService`、`MyAdminReceiver`、`NotificationService`，声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等共 44 项权限 | SHA-256：`f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc` | 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sova_f3fc80a8793e_f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_f3fc80a8793e60a9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒品牌落地与多身份伪装

* **行为序列与强迫交互**：
  1. 样本以 `com.card.gift` 包名落盘安装，桌面显示名称与无障碍服务名称均伪装为加密资产 DeFi 钱包 `PancakeSwap`，同时内部代码结构沿用仿冒汉堡王应用的 `com.tapston.burgerking.*` 命名空间。
  2. 样本使用标准调试证书（`CN=Android Debug, OU=Android, O=Unknown, C=US`）签名，安装后立即将入口指向 `AccessibilityGuideActivity` 引导页准备后续诱权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装前投放渠道的具体引流话术。

#### 阶段 2：离线 HTML 仿 Chrome 更新页、动画鼠标教学与拒权死困

* **行为序列与强迫交互**：
  1. 用户启动应用后即进入 `AccessibilityGuideActivity`，加载本地内置的 `assets/chrome.html`（452 KB）与 `assets/unique.html`，将界面伪装为 Google Chrome 更新成功引导页，通过编号步骤清单要求用户点击 `CONTINUE` 前往系统设置开启无障碍服务。
  2. 离线页面内嵌自动移动的动画鼠标光标，分步演示点击开关路径；页面虽看似提供 `Reject` 拒绝按钮，但该按钮实为无响应的死链（Fake Reject），唯一有效交互出口是通过 JavaScript 桥接函数 `Android.finishInject()` 跳转至真实系统无障碍设置界面。
  3. 同步在通知栏持续悬挂高优先级通知横幅要求启用 `PancakeSwap` 访问权限，并在系统无障碍服务列表描述中伪装为 `Accessibility Insights for Android` 合规检测扫描工具以降低戒心。
  4. 真机实测中，即便用户点击拒绝并返回，应用仍在 0.8 秒、2.0 秒及 10.5 秒后持续将界面拉回并死锁在仿 Chrome 诱导页（`TRAPPED_ON_LURE_SCREEN`），无法跳过或退出。
* **真实诱骗原话 / 界面文案**：

> **【仿 Chrome 更新引导页（真机实拍与本地 HTML 提取）】**
> * `"Welcome to Chrome"`（欢迎使用 Chrome）
> * `"Browser updated successfully"`（浏览器已成功更新）
> * `"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“继续”按钮，然后启用 Chrome 服务。）
> * `"1 Open settings / 2 Select Accessibility / 3 Slide the switch to enable / CONTINUE"`（1 打开设置 / 2 选择无障碍 / 3 滑动开关以启用 / 继续）
>
> **【通知栏催权横幅与多语种资源话术】**
> * `"Update app accesses"`（更新应用访问权限）
> * `"Enable access for \"PancakeSwap\""`（为“PancakeSwap”启用访问权限）
> * `"Checking system"`（正在检查系统）
>
> **【系统无障碍服务描述伪装文案】**
> * `"Service allows Accessibility Insights for Android to scan your device for accessibility issues"`（服务允许 Accessibility Insights for Android 扫描您的设备以排查无障碍问题）

![阶段 2 实景（本机实拍）：真机 UTG 多步流转图展示 `AccessibilityGuideActivity` 仿 Chrome 更新引导页、顶部 `PancakeSwap` 催权通知横幅、系统无障碍列表页以及拒权返回后死困诱导页的完整闭环](../../../../assets/samples/android/f3fc80a8793e_utg_storyboard.png)

![阶段 2 实景（本机实拍）：真机单帧画面展示顶部持久悬挂的 `Update app accesses / Enable access for "PancakeSwap" / Activate` 通知横幅与底部授权引导按钮](../../../../assets/samples/android/f3fc80a8793e_raw_frame.png)

#### 阶段 3：特权联锁与持久驻留（设备管理器与通知监听）

* **行为序列与强迫交互**：
  1. 一旦获得 `AppAccessibilityService` 无障碍服务授权，木马即可结合 `MyAdminReceiver`（设备管理器）与 `NotificationService`（通知监听服务）建立防卸载、防撤权与消息拦截能力。
  2. 通过声明 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 等 44 项高危权限，为后续监听目标金融应用及截获动态验证码做好准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外弹窗的逐字话术。

#### 阶段 4：金融覆盖层窃密与 NPCI 交易密码/OTP 收割

* **行为序列与强迫交互**：
  1. 样本利用无障碍服务与全量应用查询能力监测目标银行及加密钱包应用切换至前台，准备通过 WebView 覆盖层窃取钱包助记词或网银登录凭据。
  2. 针对传统网银与印度 NPCI 支付场景，调用内置规则文件 `assets/npci/npci_otp_rules.json`，自动匹配拦截到的短信或通知内容中的关键字，精确抽取 6 至 8 位动态口令（OTP）及交易密码。
* **真实诱骗原话 / 界面文案**：原文未披露运行时远程下发的覆盖层具体文案；包内 OTP 正则规则匹配关键字为 `"OTP"`（一次性密码）与 `"Your Transaction Password"`（您的交易密码）。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与打包结构**：未加壳标准 APK（含 2 个未加壳 DEX，合计 `1,881,092` 字节），总包体 `4,679,716` 字节，`minSdk=24` / `targetSdk=32`，签名证书为调试默认证书 `CN=Android Debug, OU=Android, O=Unknown, C=US`。
* **核心特权组件与权限声明**：Manifest 注册无障碍服务 `AppAccessibilityService`、设备管理器 `MyAdminReceiver` 与通知监听服务 `NotificationService`，共声明 44 项权限（涵盖 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等）。
* **离线 HTML 暗黑模式与 JS 桥接**：内嵌 4 份 HTML/JS 资产，其中 `assets/unique.html` 与 `assets/chrome.html`（452 KB）高仿系统无障碍设置界面并嵌入自动移动鼠标动画演示点击；页面内提供伪装 `Reject` 死链按钮（点击无实际退出作用），仅通过 `Android.finishInject()` 桥接调用拉起系统无障碍设置页。
* **多语种资源与 OTP 正则资产**：`strings.xml` 同时内置英语、波兰语、法语、土耳其语四语种催权模板；`assets/npci/npci_otp_rules.json` 定义针对 6–8 位数字 `OTP` 与 `Your Transaction Password` 的自动化抽取规则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本篇基于本地捕获样本静态逆向与真机动态实测归档，关联事件见 [Sova v5 防卸载 Cookie 窃取与勒索加密 Android 银行木马](<./[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md>)）。
* **真实下载样本**：
  * SHA-256：`f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc`
  * 本地样本总库路径（归档压缩包）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sova_f3fc80a8793e_f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.zip`
  * 本地样本总库路径（APK 载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_f3fc80a8793e60a9.apk`
