# [事件] FlixOnline 假Netflix免费会员WhatsApp自动回复蠕虫

* **攻击类型**：官方应用商店假冒娱乐应用伪装 + 高危权限诱导（通知监听 `NotificationListenerService` / 悬浮窗 / 忽略电池优化） + 劫持 WhatsApp 通知内联回复接口实现蠕虫式钓鱼扩散
* **活跃时间与地区**：2021 年 4 月 7 日由 Check Point Research (CPR) 披露，上架 Google Play 商店约 2 个月期间累计被下载约 500 次（经报告后已被 Google 下架） · 面向全球 Google Play 及 WhatsApp 用户
* **涉事软件与样本**：
  * **恶意应用名**：`FlixOnline`（Google Play 开发者显示为 `Jillian Sanchez`，分类 `Entertainment`，分级 `PEGI 3`）
  * **应用包名**：`com.fab.wflixonline`
  * **样本 SHA-256**：`1d097436927f85b1ab9bf69913071abd0845bfcf1afa186112e91e1ca22e32df`
  * **签名证书（SHA-1）**：`BEC2C0448558729C1EDF4E45AB76B6A3EE6E42B7`
  * **C2 服务器与钓鱼短链**：`netflixwatch[.]site`、`https://bit[.]ly/3bDmzUw`
  * **核心诱骗权限**：`Notification access`（`NotificationListenerService` / `BIND_NOTIFICATION_LISTENER_SERVICE`）、`Overlay`（悬浮窗覆盖）、`Ignore Battery Optimizations`（忽略电池优化）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：在 Google Play 上架高仿 Netflix 免费流媒体应用吸引下载

* **行为序列与强迫交互**：
  1. 攻击者以开发者 `Jillian Sanchez` 名义在 Google Play 商店发布名为 `FlixOnline` 的恶意应用，图标采用红黑配色的 Netflix 风格字母“N”，应用截图展示《怪奇物语》（Stranger Things）、《爱尔兰人》（The Irishman）等剧集画面。
  2. 商店宣传语主打“免费观看全球 Netflix 剧集”“无任何附加承诺”，诱使用户从正规应用商店直接下载安装。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店展示图宣传文案（截自商店实景图）】**
> * `"Unlimited Entertainment"`（无限娱乐）
> * `"This app is absolutely free"`（本应用完全免费）
> * `"No Commitments"`（无需承诺）

![阶段 1 实景（报告原图）：FlixOnline 在 Google Play 商店页面展示假冒 Netflix 图标与免费观影宣传图](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-5337c5d438_c8d6b7b1.png)

#### 阶段 2：借口“提升应用功能”强引导开启通知访问、悬浮窗与后台保活权限

* **行为序列与强迫交互**：
  1. 受害者下载并打开 `FlixOnline` 后，应用并未提供任何影视播放功能，而是立即启动后台服务向用户连续索取三项关键权限：`Overlay`（悬浮窗）、`Ignore Battery Optimizations`（忽略电池优化）以及核心权限 `Notification access`（通知访问权）。
  2. 在申请通知访问权时，黑底红字展示醒目的 `NETFLIX` 标识与红色 `ALLOW` 按钮，并在按钮下方直接嵌入系统设置“通知访问权”图文教学截图，用黑色粗箭头红圈标注系统弹窗中的 `Allow`（允许）按钮，手把手引导受害者点击授权。
  3. 用户完成授权后，应用立即弹出 C2 下发的落地页（`landing_page`）并隐藏桌面图标，防止用户轻易找到并卸载。
* **真实诱骗原话 / 界面文案**：

> **【应用内诱导授权页面文案（截自权限诱导实景图）】**
> * `"FlixOnline requires your Permission"`（FlixOnline 需要您的权限）
> * `"We need your permission to access the application . It will help app to provide better functionality."`（我们需要您的权限以访问该应用，这将有助于应用提供更好的功能。）

![阶段 2 实景（报告原图）：FlixOnline 伪装 Netflix 界面索要权限并附带指向 Allow 的通知访问权教学图](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-5337c5d438_57922543.png)

#### 阶段 3：静默拦截 WhatsApp 入站通知并伪造“疫情免费会员”自动回复

* **行为序列与强迫交互**：
  1. 恶意服务通过安装事件以及监听系统开机广播 `BOOT_COMPLETED` 注册的 `Alarm` 维持持久化存活，定期连接 C2 服务器 `netflixwatch[.]site` 拉取最新配置与回复话术。
  2. 通过 `NotificationListenerService` 的 `OnNotificationPosted` 回调持续监听设备全部通知，一旦检测到通知来源包名为 WhatsApp，立即提取通知标题与正文内容，随后主动取消（清除）该条通知以向受害者隐瞒新消息到达。
  3. 紧接着，木马在通知对象中检索负责“内联快捷回复（inline-reply）”的组件，调用该回复接口自动向发送消息的好友或工作群组发送 C2 下发的诱骗文案与钓鱼短链。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 自动回复诱骗原文（来自报告实测捕获）】**
> * `"2 Months of Netflix Premium Free at no cost For REASON OF QUARANTINE (CORONA VIRUS)* Get 2 Months of Netflix Premium Free anywhere in the world for 60 days. Get it now HERE https://bit[.]ly/3bDmzUw."`（因新冠疫情居家隔离原因，免费赠送 2 个月 Netflix 高级会员，全球任何地区均可免费享受 60 天。立即点击此处领取 https://bit[.]ly/3bDmzUw。）

#### 阶段 4：借熟人信任裂变扩散并实施钓鱼窃密或悬浮窗劫持

* **行为序列与强迫交互**：
  1. 接收方在 WhatsApp 私聊或工作群聊中收到来自熟人账号发出的“免费 2 个月 Netflix 会员”链接后，出于对联系人的信任极易点击跳转至外部钓鱼落地页或诱导安装同款应用。
  2. 攻击者可借助该通道进一步分发其他恶意载荷、窃取 WhatsApp 账号数据与敏感对话，甚至利用已获取的 `Overlay` 悬浮窗权限在其他应用上方绘制虚假登录界面窃取凭据，或以向全部联系人公开敏感对话相威胁对受害者实施勒索。
* **真实诱骗原话 / 界面文案**：原文未披露落地页及后续勒索交互的具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **自保活与图标隐匿机制**：权限授予完成后，木马立即隐藏桌面启动图标，并利用应用安装触发及绑定 `BOOT_COMPLETED` 动作的系统 `Alarm` 定期唤醒后台服务，防止被系统清理或被用户察觉卸载。
* **C2 动态配置字段解析**：木马周期性请求 `netflixwatch[.]site` 获取 JSON 配置，主要控制字段包括：
  * `landing_page`：授权完成后向受害者展示的落地页 URL；
  * `message_inbox`：收到入站消息后自动回复的诱骗文本载荷；
  * `message_limit` / `delay` / `url`：预留字段（该样本中暂未启用）；
  * `delay_browser` / `enable_browser` / `enable_webview` / `webview_url` / `browser_url`：控制延迟弹窗及决定使用 `WebView` 或系统浏览器打开指定钓鱼 URL 的开关与目标地址。
* **基于通知内联回复（Inline-Reply）的蠕虫扩散逻辑**：
  1. 在 `OnNotificationPosted` 回调中校验通知源包名是否为 WhatsApp；
  2. 读取通知标题与消息内容后，调用取消通知接口抹除用户端提醒；
  3. 遍历通知 Action 查找承载内联回复输入组件（`RemoteInput`）的动作对象，将 `message_inbox` 填入并触发发送，无需申请无障碍权限或访问 WhatsApp 数据库即可在后台借用户身份群发钓鱼消息。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Wormable Android Malware Spreads by Creating Auto-Replies to Messages in WhatsApp - Check Point Research](https://research.checkpoint.com/2021/new-wormable-android-malware-spreads-by-creating-auto-replies-to-messages-in-whatsapp)
* 本地真实样本总库归档（SHA-256 `1d097436927f85b1ab9bf69913071abd0845bfcf1afa186112e91e1ca22e32df`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Unknown_1d097436927f85b1ab9bf69913071abd0845bfcf1afa186112e91e1ca22e32df.zip`；静态特征：SYSTEM_ALERT_WINDOW, BIND_NOTIFICATION_LISTENER_SERVICE, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, RECEIVE_BOOT_COMPLETED
