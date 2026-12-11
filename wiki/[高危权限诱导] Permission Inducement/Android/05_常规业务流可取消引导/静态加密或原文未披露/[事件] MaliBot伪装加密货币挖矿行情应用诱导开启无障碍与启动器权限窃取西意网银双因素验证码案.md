# [事件] MaliBot伪装加密货币挖矿行情应用诱导开启无障碍与启动器权限窃取西意网银双因素验证码案

* **攻击类型**：高危权限诱导 · Android 银行木马伪装与无障碍服务滥用（网页覆盖层注入 / 会话劫持 / 短信钓鱼分发）
* **活跃时间与地区**：2022 年 6 月公开披露（原档案记录时间；F5 Labs 报告指出其关联 C2 基础设施自 2020 年 6 月起即活跃于短信钓鱼活动） · 主要针对**西班牙与意大利**网上银行用户，同时波及全球 Android 终端（C2 服务器位于**俄罗斯**） · 原文未披露具体感染规模与涉案金额，仅披露被仿冒的正版 `TheCryptoApp` 在 Google Play 拥有超过 **100 万次**下载量
* **涉事软件与样本**：
  * **恶意家族**：`MaliBot`（基于 `SOVA` 银行木马深度改造，在追踪 `FluBot` 期间被发现）。
  * **伪装载体**：主要伪装为加密货币挖矿与行情应用 **`Mining X`** 与 **`The CryptoApp`**（钓鱼活动 **`TheCryptoApp`** 仿冒 Google Play 同名正版应用），部分变体亦伪装为 **`MySocialSecurity`** 与 **`Chrome`**。
  * **目标平台与机构**：西班牙与意大利金融机构网银应用；8 款受监控 Google 应用（`com.android.vending`、`com.google.android.apps.maps`、`com.google.android.gm`、`com.google.android.youtube`、`com.google.android.apps.photos`、`com.google.android.apps.docs`、`com.google.android.apps.youtube.music`、`com.google.android.music`）；加密货币钱包 **`Binance`** 与 **`Trust`**；以及 `Gmail`、`Google Pay`、`Google Passwords`、`Google Authenticator`。
  * **C2 与网络通信**：俄方 C2 基础设施复用曾分发 `Sality` 的服务器；内置类 VNC 远控模块通过 **HTTP 1080 端口**与硬编码 IP 通信。
  * **高危权限与系统能力**：诱导开启 **无障碍服务（Accessibility Service）**、**默认桌面启动器（Launcher）权限**及 **屏幕截取（Screen Capture）** 能力，并检测调用 **`SEND_SMS`** 权限。
  * **哈希与本地样本**：F5 Labs 原文正文未列出样本 SHA-256/MD5 哈希、包名、签名证书或具体域名/IP 列表；本案无关联本地下载实样。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒加密应用站点与短信钓鱼定向投递

* **行为序列与强迫交互**：
  1. 攻击者分别搭建 **`TheCryptoApp`** 与 **`Mining X`** 两个仿冒分发站点（另有变体伪装为 `MySocialSecurity` 或 `Chrome`），或下发 `sendsms` 指令利用受控终端向目标号码列表群发钓鱼短信（Smishing）。
  2. `TheCryptoApp` 站点通过前端 JavaScript 校验访客 `User-Agent`：仅对 Android 设备下发恶意 APK 下载链接，非 Android 访问则跳转至 Google Play 正版应用页以规避安全核查；`Mining X` 站点无对应正版应用，直接展示二维码引导扫码下载恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文未逐字披露钓鱼站点页面宣传语或短信诱骗原文；报告转述攻击者借知名加密行情应用 `The CryptoApp`、虚构挖矿应用 `Mining X` 及 `MySocialSecurity`、`Chrome` 等名义，诱骗 Android 用户通过浏览器下载链接或扫描二维码侧载安装恶意安装包。

#### 阶段 2：冷启动入网注册与通知循环诱导双高危权限

* **行为序列与强迫交互**：
  1. 应用启动并完成动态解包加载后，`Background Service` 立即连接 C2 服务器注册受控端，上报设备 IP、`AndroidID`、机型、语言、已安装应用列表、锁屏及权限状态，并维持保活心跳。
  2. 木马向受害者请求授予 **无障碍服务（Accessibility）** 与 **桌面启动器（Launcher）** 权限，并在远控阶段配合启用 **屏幕截取（Screen Capture）** 服务。
  3. 后台 **`Notify Service`** 持续检测无障碍权限授权状态：一旦发现尚未开启，即不断弹出系统通知催促受害者启用该权限并直接跳转至系统设置页面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文以间接引语转述：恶意应用加载并向 C2 注册设备后，向受害者请求授予无障碍权限与启动器权限；若无障碍权限未开启，其 `Notify Service` 会持续推送提醒通知引导开启并自动跳转系统设置页（原文未披露应用内弹窗或通知栏的逐字文本）。

#### 阶段 3：锁死返回键网页覆盖层注入与防卸载/防撤权拦截

* **行为序列与强迫交互**：
  1. 根据受控端上报的已安装应用列表，C2 通过 `injectlist` 指令回传目标金融应用及对应的仿冒 HTML 覆盖层链接。
  2. 当无障碍服务或启动器活动监测到受害者打开西班牙/意大利目标银行应用或 8 款受监控 Google 应用时，立即拉起全屏 `WebView` 展示高度仿真的钓鱼登录页或 Google 登录页（依次监测 `signin/v2/identifier`、`accountlookup`、`challenge` 与 `myaccount.google[.]com` 状态流转）。
  3. 在 Google 登录覆盖层等场景中，木马**禁用系统返回键**使受害者无法退出 `WebView` 而被迫输入账号密码；同时若受害者试图在系统中卸载应用或关闭权限，无障碍服务会匹配屏幕特定文字或标签并自动触发返回键加以阻断。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原文未收录西班牙、意大利目标网银覆盖层的逐字页面文本，仅说明其呈现与正版金融应用或 Google 账号登录页高度一致的 `WebView` 仿冒登录界面，并通过屏蔽返回键强迫受害者完成凭据输入。

#### 阶段 4：凭据/Cookie/MFA 自动收割、加密钱包盗取与类 VNC 远控接管

* **行为序列与强迫交互**：
  1. **凭据与会话 Cookie 窃取**：木马借助 `WebView` 的 `shouldInterceptRequest` 追踪登录阶段，通过无障碍接口采集账号密码及 `Google Passwords` 内保存的密码，并在同一 `WebView` 内静默重定向至 `Gmail`、`Google Pay` 与 `Google Passwords` 抓取会话 Cookie 回传 C2。
  2. **多维度 MFA 绕过与窃取**：攻击者利用窃得凭据在 C2 端登录受害者 Google 账号触发两步验证提示后，木马识别提示界面自动点击 `"Yes"` 按钮，并从 C2 拉取攻击端显示的验证码数字完成匹配点击；收到 `2factor` 指令时打开 `Google Authenticator` 以正则匹配 `XXX XXX` 格式的 6 位动态口令，同时通过短信接收器拦截短信验证码。
  3. **加密货币钱包窃取与远控扩散**：通过无障碍接口自动点击遍历 **`Binance`** 提取总余额，遍历 **`Trust`** 钱包提取总余额及去除序号后的助记词（Seed Phrases）；同步开放类 VNC 远程控制（支持点击、滑动、滚屏、按键模拟、截屏及启停应用）与按需发送短信（可用于继续传播钓鱼短信或扣费短信）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向受害者展示的具体话术或外发钓鱼短信逐字文本。

---

### 真实样本静态逆向与代码对抗特征

* **加壳与同源演进架构**：部分 `MaliBot` 样本使用 Tencent 加壳器，在运行时从 `assets` 目录解密 DEX 并利用 `MultiDex` 动态加载（另有未加壳版本）。整体基于 `SOVA` 银行木马重构，保留了少量源自 `SOVA` 但当前版本尚未启用的模拟器环境检测及应用图标隐藏函数。
* **四服务与四接收器核心组件**：
  * **后台与交互服务**：`Background Service`（C2 指令轮询与状态上报）、`Notify Service`（无障碍权限检查与设置跳转提醒）、`Accessibility Service`（屏幕文本抓取、覆盖层触发、模拟点击与 `Bus` 设备状态同步）、`Screen Capture Service`（屏幕捕获支撑 HTTP 1080 端口类 VNC 远控）。
  * **持久化接收器**：注册 `SMS Receiver`（继承 `BroadcastReceiver` 并调用 `Telephony.Sms.Intents.getMessagesFromIntent` 拦截外传短信）、`Boot Receiver`、`Call Receiver` 及 `Alarm Receiver`（守护进程复活与通话/定时事件拦截）。
* **启动器保活与 `WebView` 劫持机制**：通过诱导成为默认启动器，利用用户频繁返回桌面唤醒启动器 Activity 的特性持续重启后台服务并校验前台应用；在 `WebView` 层通过拦截请求 URL 与屏蔽返回键完成无感 Cookie 收割。
* **端侧防御要点**：禁止非官方渠道侧载 APK，审慎拦截非桌面工具或非辅助功能定位的应用申请 `Accessibility` 与默认 `Launcher` 权限，并监测流向已知俄方 C2 与异常 1080 端口的网络外联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F5 Labs Investigates MaliBot - F5 Labs](https://www.f5.com/labs/articles/f5-labs-investigates-malibot)
* [MaliBot Android Banking & Crypto Trojan: Cloning TheCryptoApp, PROCESS_OUTGOING_CALLS & Default SMS Hijacking - Group-IB](https://www.group-ib.com/blog/malibot)
