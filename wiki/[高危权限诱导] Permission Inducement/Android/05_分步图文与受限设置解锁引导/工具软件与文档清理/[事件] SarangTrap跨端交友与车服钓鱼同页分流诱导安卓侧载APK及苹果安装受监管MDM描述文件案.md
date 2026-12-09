# [事件] SarangTrap跨端交友与车服钓鱼同页分流诱导安卓侧载APK及苹果安装受监管MDM描述文件案

* **攻击类型**：高危权限诱导 · 跨平台 SEO 钓鱼与移动恶意分发（Android 未签名侧载 / WebSocket 载荷走私与 iOS 恶意 MDM 配置描述文件及 Web Clip 诱导）
* **活跃时间与地区**：2025 年（改编自 Zimperium zLabs 揭露的 SarangTrap 敲诈与钓鱼活动及相关公开移动钓鱼研究） · 面向本地语言移动端搜索引擎用户（活动批量注册数十个仿冒域名，原文未披露具体单一受害国别与发案数）
* **涉事软件与样本**：活动代号 SarangTrap；伪装主题涵盖交友、云端共享、汽车服务及仿冒 Google Play / 第三方应用商店；Android 端载体为未签名 APK 或“第三方商店”APK；iOS 端载体为通过 `itms-services://` 或普通 HTTPS 分发的恶意 `.mobileconfig` 配置描述文件（请求 `com.apple.sharedlicenses`、`com.apple.managedConfiguration` 及 `com.apple.webClip.managed` 等载荷）；涉及通讯录、照片及 Android 无障碍/后台隐私访问权限；原文未披露具体包名、签名证书或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多主题 SEO 投毒与跨端落地页引流

* **行为序列与强迫交互**：
  1. 攻击者批量注册数十个仿冒交友、云端共享与汽车服务等主题的钓鱼域名，在网页 `<title>` 标签中嵌入本地语言热词与表情符号（Emoji）以抬升 Google 搜索排名。
  2. 受害者通过移动端搜索进入后，同一钓鱼着陆页同时托管面向 Android 与 iOS 的双平台下载入口与分步安装指引。
* **真实诱骗原话 / 界面文案**：原文未披露具体网页标题或钓鱼落地页逐字原话（仅披露其通过本地语言关键词与表情符号进行搜索排名操纵）。

#### 阶段 2：同页双端分流投放（APK 侧载与 `.mobileconfig` 下发）

* **行为序列与强迫交互**：
  1. **Android 端分流**：页面向 Android 访客直接提供未签名 APK 或假冒“第三方应用商店”APK 的下载链接；在延伸变体中，攻击者还在仿冒 Google Play 页面内嵌入 WebSocket/Socket.IO 通道，将安装包分片流式下发并在客户端内存重组后触发下载，以避开常规静态 `.apk` 后缀拦截。
  2. **iOS 端分流**：页面利用 `itms-services://` 协议或普通 HTTPS 链接，向 iOS 访客推送恶意 `.mobileconfig` 移动配置描述文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体按钮或提示原话。

#### 阶段 3：分步截图引导信任描述文件与授予高危权限

* **行为序列与强迫交互**：
  1. 针对 iOS 访客，钓鱼页面提供详尽的分步操作截图，诱导用户进入系统设置手工安装并信任未签名描述文件；该描述文件通过请求特定管理类载荷尝试将设备注册为类似 MDM 的受监管状态，从而绕过 App Store 审核。
  2. 部分配置还可下发 Web Clip 载荷，将带品牌图标与名称的钓鱼网址固定至 iOS 主屏幕，以隐藏浏览器界面的全屏模式运行，并可配置为不可常规移除，迫使受害者必须删除描述文件才能清除图标；Android 端则顺势诱导用户完成侧载安装与高危权限开启。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（iOS 钓鱼页面图文分步安装指引）
> * 钓鱼页面配图指导受害者依次执行：打开「设置」➜「已下载描述文件」，连续轻点三次「安装」，并确认信任该未签名描述文件。

#### 阶段 4：跨端越权窃密与持续控制

* **行为序列与强迫交互**：
  1. iOS 设备完成描述文件信任后，攻击者无需通过 App Store 审核即可获取受害者通讯录与照片访问权限，或借主屏全屏 Web Clip 持续开展钓鱼诱导。
  2. Android 端落地后转入后渗透阶段，结合 C2 远程控制实施无障碍滥用、覆盖层窃密、分阶段动态加载与后台数据收集，服务于隐私窃取或后续敲诈勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **iOS 准 MDM 纳管与持久化 Web Clip**：单个 `.mobileconfig` 描述文件可组合请求 `com.apple.sharedlicenses` 与 `com.apple.managedConfiguration` 等载荷将终端拉入受监管模式，同时借助 `com.apple.webClip.managed` 载荷创建全屏且不可直接移除的主屏仿冒应用入口，降低受害者识别与清理意愿。
* **基于 WebSocket 的客户端载荷重组规避**：针对 Android 伪造商店分发场景，载荷通过 WebSocket/Socket.IO 通道分段传输并在浏览器前端模拟真实下载进度条、最终在内存中动态拼装为安装包触发保存；该架构不暴露静态 `.apk` URL，可绕过基于 URL/MIME/扩展名的常规过滤器以及不支持长连接交互的爬虫沙箱。
* **明文 HTTP 网络层暴露特征**：SarangTrap 部分样本在网络通信中直接采用 80 端口明文 HTTP 访问钓鱼域名 API 接口并使用常规 Android Dalvik 请求头，因缺乏 TLS 加密而在网络侧具备较明显的流量检测特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SarangTrap Campaign: Cross-Platform SEO Phishing Delivering Unsigned Android APKs & Malicious MDM mobileconfig Profiles - HackTricks](https://hacktricks.wiki/zh/generic-methodologies-and-resources/phishing-methodology/mobile-phishing-malicious-apps.html)
