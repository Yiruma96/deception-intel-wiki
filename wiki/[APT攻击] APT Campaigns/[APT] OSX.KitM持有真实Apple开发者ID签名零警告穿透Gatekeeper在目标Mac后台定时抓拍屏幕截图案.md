# [APT] OSX.KitM持有真实Apple开发者ID签名零警告穿透Gatekeeper在目标Mac后台定时抓拍屏幕截图案

* **攻击类型**：定向间谍软件攻击（macOS 合法 Apple Developer ID 签名滥用绕过 Gatekeeper / 后台屏幕截图窃密；同期关联针对特定族群 Mac 用户的文档漏洞利用与 `Real Player Updater` 伪装后门攻击）
* **活跃时间与地区**：2013 年 4 月披露（Kaspersky 与 Intego 同期追踪；Intego 文中关联 VirusTotal 变种记录时间为 2013 年 2 月 19 日） · 针对特定政治活动人士及维吾尔族 Mac 用户的定向间谍活动（非大规模泛洪传播）
* **涉事软件与样本**：
  * **案例一（`OSX/KitM.A` 合法签名截屏间谍软件）**：恶意家族 `OSX/KitM.A`；使用有效的 Apple Developer ID（Apple 开发者数字签名）进行代码签名以绕过 Gatekeeper；在本地创建 `MacApps` 文件夹存储捕获的桌面截图。
  * **案例二（同期面向维吾尔族 Mac 用户的定向后门事件）**：与 `OSX/CallMe.A`（针对藏族活动人士）手法相似的定向样本；利用 Microsoft Word 漏洞 `CVE-2009-0563`（微软于 2009 年 6 月 9 日通过公告 MS09-027 修复），针对 OS X Mountain Lion 之前版本以及未升级至 11.5.5 之前的 Office 2004 / 未升级至 12.1.9 之前的 Office 2008 用户；伪装名称 `Real Player Updater`（支持 PowerPC 与 Intel 架构 Mac）；底层为移植至 OS X 的 `Tiny SHell` 后门；相关 VirusTotal 变种 SHA-256 为 `54258b853ed3ee4d19cf5edec8d59640eff1b36e171b87a1ee48fa0a480e47fd`；C2 域名包括 `alma.apple.cloudns.org`、`apple12.crabdance.com`、`update.googmail.org`（AES 通信密钥 `12345678`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向选标与恶意载荷签名/漏洞武器化

* **行为序列与强迫交互**：
  1. **案例一（`OSX/KitM.A`）**：攻击者针对特定政治活动人士群体，为定制的 macOS 间谍木马申请或获取有效的 Apple Developer ID 进行数字签名，使其具备穿透 macOS Gatekeeper 校验的合法外观。
  2. **案例二（维吾尔族 Mac 用户定向攻击）**：攻击者构造利用历史 Word 漏洞（`CVE-2009-0563`）的恶意文档，将面向 PowerPC 与 Intel 双架构的 OS X 后门程序伪装为常见多媒体播放器更新程序 `Real Player Updater`，专门针对仍在使用旧版 Office 2004/2008 及早期 OS X 系统的目标人群进行定向投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼邮件或社工投递的具体文本话术。

#### 阶段 2：Gatekeeper 合法签名穿透与文档漏洞触发

* **行为序列与强迫交互**：
  1. **案例一（`OSX/KitM.A`）**：被锁定的政治活动人士在 Mac 上触发运行 `OSX/KitM.A`；由于程序带有看似有效的 Apple Developer ID 签名，成功绕过苹果 Gatekeeper 拦截机制直接执行。
  2. **案例二（维吾尔族 Mac 用户定向攻击）**：受害者使用存在 `CVE-2009-0563` 漏洞的 Microsoft Office 2004（低于 11.5.5）或 Office 2008（低于 12.1.9）打开恶意文档后，漏洞触发并在系统内释放伪装成 `Real Player Updater` 的二进制后门载荷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 / 伪装命名】**
> * `OSX/KitM.A` 依靠有效的 Apple Developer ID 开发者签名外观取得 Gatekeeper 信任放行；同期定向样本则在文件与启动项命名上伪装为 `Real Player Updater` 及 `apple.plist` 等系统/常见软件更新组件。

#### 阶段 3：权限提升与隐私访问交互（如适用）

* **行为序列与强迫交互**：
  1. 在 `Real Player Updater` 伪装样本中，恶意程序通过 `launchd` 建立持久化，并能够滥用 `sudo` 命令及其权限缓存宽限期（grace period）尝试以超级用户（superuser）权限重新启动自身。
  2. 该样本同时试图读取并向 C2 回传受感染用户的通讯录信息（AddressBook `"Me"` 卡片）；自 OS X Mountain Lion 引入新的隐私权限控制机制后，此类读取通讯录的操作会强制触发系统级隐私授权交互弹窗，需要用户交互确认（因此该攻击链路主要对 Mountain Lion 之前版本以及熟悉或使用过 Terminal 的高风险目标更具隐蔽性）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互提示话术。

#### 阶段 4：后台截屏、通讯录窃密与远控通信

* **行为序列与强迫交互**：
  1. **案例一（`OSX/KitM.A`）**：木马在受感染 Mac 后台持续抓取桌面屏幕截图，并将截获的图像存储在本地计算机的 `MacApps` 文件夹中（Kaspersky 分析指出，就已观测样本而言，暂未发现这些截图信息被外传至第三方服务器）。
  2. **案例二（维吾尔族 Mac 用户定向攻击）**：移植版 `Tiny SHell` 后门在后台通过 `LaunchAgents` 与 `LaunchDaemons` 维持运行，将用户的 AddressBook `"Me"` 卡片信息外传，并与 `alma.apple.cloudns.org`、`apple12.crabdance.com`、`update.googmail.org` 等 C2 服务器建立使用硬编码 AES 密钥 `12345678` 加密的远程控制信道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **案例一（`OSX/KitM.A`，Kaspersky 披露）**：
  * **签名绕过**：携带有效 Apple Developer ID 签名绕过 Gatekeeper。
  * **数据暂存路径**：在宿主机本地创建 `MacApps` 文件夹存放后台捕获的屏幕截图。
* **案例二（维吾尔族 Mac 用户定向后门，Intego 披露）**：
  * **漏洞与架构**：利用 `CVE-2009-0563`（MS09-027）；释放同时兼容 PowerPC 与 Intel 架构的 `Tiny SHell` OS X 移植后门（关联 VirusTotal 变种 SHA-256：`54258b853ed3ee4d19cf5edec8d59640eff1b36e171b87a1ee48fa0a480e47fd`）。
  * **持久化与隐藏文件路径**：
    * `~/Library/Application Support/.realPlayerUpdate`
    * `~/library/launchagents/.systm`
    * `~/library/launchagents/apple.plist`
    * `~/library/launchagents/realPlayerUpdate.plist`
    * `/Library/Application Support/.realPlayerUpdate`
    * `/library/LaunchDaemons/.systm`
    * `/library/LaunchDaemons/apple.plist`
    * `/library/LaunchDaemons/realPlayerUpdate.plist`
  * **提权与隐私对抗**：滥用 `sudo` 宽限期以超级用户权限自重启；窃取 AddressBook `"Me"` 卡片（在 OS X Mountain Lion 及以上系统会触发系统隐私授权弹窗）。
  * **C2 网络特征**：连接 `alma.apple.cloudns.org`、`apple12.crabdance.com`、`update.googmail.org`，全部变种均采用固定 AES 密钥 `12345678` 加密 C2 通信。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Threat Center: OSX/KitM.A Valid Apple Developer ID Gatekeeper Bypass & Screen Capture](https://www.kaspersky.com/resource-center/threats/threats-mac-virus-protection)
  * [Intego Analysis of Targeted Mac Espionage Attacks & Persistence Artifacts](https://www.intego.com/mac-security-blog/new-targeted-attack-against-uyghur-mac-users-hitting-the-news)
