# [事件] 搜索恶意广告高仿TradingView看盘软件官网诱导下载木马并弹密码框

* **攻击类型**：搜索引擎恶意广告与社区破解软件诱骗 · 绕过 Gatekeeper 与循环系统密码弹窗诱导 · 跨平台信息窃密与远控植入
* **活跃时间与地区**：2023 年 9 月（Google 恶意广告阶段，广告账户归属白俄罗斯且疑似被盗）至 2025 年 3 月（Reddit 社区投毒阶段） · 全球金融与加密货币交易员（2025 年载荷托管于被入侵的迪拜企业网站，控制端关联塞舌尔与俄罗斯注册基础设施） · 报告记录多起受害者加密钱包被清空并遭攻击者冒充向联系人发送钓鱼链接的案例
* **涉事软件与样本**：仿冒金融行情分析平台 `TradingView` 桌面版；
  * **2023 年 9 月恶意广告案**：同形异义广告域名 `tradıņgsvıews[.]com`（Punycode 为 `xn--tradgsvews-0ubd3y[.]com`），高仿钓鱼站 `trabingviews[.]com`，macOS 下载口 `app-downloads[.]org/tview.php` 下发临时自签名（ad-hoc signed）`TradingView.dmg` 投递 `Atomic Stealer`（AMOS / `OSX.AtomStealer`）；Windows/Linux 入口经 Discord CDN 下发 `TradingView-x64[.]msix` 投递 `NetSupport RAT`
  * **2025 年 3 月 Reddit 社区案**：托管双重加密压缩包，macOS 端投递新版 `AMOS`，Windows 端通过混淆批处理（`Costs.tiff.bat`）与 AutoIt 载荷（`Sad.com`）投递 `Lumma Stealer`（控制端 `cousidporke[.]icu`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同形异义搜索广告与社区“破解版”帖引流

* **行为序列与强迫交互**：
  1. **案例 A（2023 年 9 月 Google 恶意广告）**：交易员在 Google 检索 `tradingview` 时，置顶赞助广告利用含特殊 Unicode 字符的同形异义域名（`tradıņgsvıews[.]com`）冒充官网并规避广告审核，点击后跳转至刚注册不久的高仿站 `trabingviews[.]com`。
  2. **案例 B（2025 年 3 月 Reddit 社区投毒）**：攻击者在官方 Reddit 的加密货币交易子版块发帖，以“官方直破免费版 TradingView”为诱饵提供 Windows 与 macOS 下载链接，并在帖子下积极回复提问以营造热心分享假象。
* **真实诱骗原话 / 界面文案**：

> **【Google 恶意赞助广告文案】**
> * 广告标题：`"Tradingview - Official Site"`（中文直译：“Tradingview——官方网站”）
> * 广告摘要：`"Multiple monitors are important to traders. Tradingview Desktop. Interactive financial charts for analysis and generating trading."`（中文直译：“多显示器对交易员至关重要。Tradingview 桌面版。用于分析与生成交易策略的交互式金融图表。”）
>
> **【Reddit 发帖者评论原话】**
> * `"a real virus on a Mac would be wild"`（中文直译：“Mac 上真有病毒那就太离谱了”，用于打消用户对 macOS 感染风险的怀疑）
>
> **【原文转述话术】**
> * 攻击者在 Reddit 交易版块宣称其提供的 TradingView 客户端完全免费，且直接破解自官方版本、可解锁高级功能，并在主帖附带“风险自负”式免责提示以伪装成普通民间破解分享。

![阶段 1 实景（报告原图）：macOS Safari 中 Google 搜索“tradingview”置顶出现的同形异义域名恶意赞助广告（tradıņgsvıews.com）](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-25a1ce6aca_a7e45bc1.png)

#### 阶段 2：高仿三端下载页与加密压缩包诱导下载

* **行为序列与强迫交互**：
  1. **案例 A**：钓鱼站 `trabingviews[.]com` 仿造官方视觉并列出 Windows、Mac、Linux 三个下载按钮；点击 Windows/Linux 下载托管在 Discord 的恶意 MSIX 文件，点击 Mac 则下载伪装的 `TradingView.dmg`。
  2. **案例 B**：Reddit 帖子中的链接指向一家因老旧 PHP（7.3.33）被入侵的迪拜清洁公司网站，下发双重压缩且内层加密的压缩包以规避安全扫描。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：绕过 Gatekeeper 引导与死循环假系统密码框

* **行为序列与强迫交互**：
  1. macOS 受害者下载并挂载 `TradingView.dmg` 后，安装包附带专门操作指引，引导用户绕过 Gatekeeper 安全拦截并直接从挂载卷启动伪装应用（无需拖入“应用程序”文件夹）。
  2. 伪装应用运行后立即进入无限循环，持续弹出仿冒系统密码输入框，迫使受害者最终妥协输入 macOS 系统密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `TradingView.dmg` 附带了如何打开程序以绕过 Gatekeeper 拦截的操作指引；程序启动后以永不停止的循环不断弹窗要求用户输入系统密码，直至受害者妥协填写。

#### 阶段 4：窃取钥匙串、钱包资产与冒充联系人二次扩散

* **行为序列与强迫交互**：
  1. macOS 端 `AMOS` 获取系统密码与执行权限后，立即搜刮浏览器密码、Apple 钥匙串（Keychain）、加密钱包数据及本地敏感文件，经 HTTP POST 回传至控制端服务器。
  2. Windows 端分别由 `TradingView-x64[.]msix` 植入 `NetSupport RAT`，或由 2025 年变体释放 `Lumma Stealer` 窃取账户与钱包；部分受害者加密资产被清空后，攻击者还冒充其身份向联系人继续散播钓鱼链接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **临时自签名对抗证书吊销**：2023 年 macOS 样本采用临时自签名（ad-hoc signature）而非 Apple 开发者证书打包，使平台方无法通过常规证书吊销列表统一下线样本。
* **脚本化反虚拟机检测**：2025 年新版 `AMOS` 在窃密前通过系统信息查询脚本检查设备内存硬件特征，一旦检测到常见虚拟化环境（如 QEMU、VMware）便主动退出以规避沙箱分析。
* **双重加密封装与分段拼接加载**：2025 年社区传播变体对双端载荷均采用双重带密码压缩封装；Windows 端通过混淆批处理脚本展开并拼接多个碎片文件还原恶意 AutoIt 执行体，最终加载 `Lumma Stealer`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Atomic macOS Stealer Delivered via TradingView Malvertising](https://www.malwarebytes.com/blog/threat-intel/2023/09/atomic-macos-stealer-delivered-via-malvertising)
  * [Malwarebytes: AMOS and Lumma Stealers Spread to TradingView Users](https://www.malwarebytes.com/blog/scams/2025/03/amos-and-lumma-stealers-actively-spread-to-reddit-users)
