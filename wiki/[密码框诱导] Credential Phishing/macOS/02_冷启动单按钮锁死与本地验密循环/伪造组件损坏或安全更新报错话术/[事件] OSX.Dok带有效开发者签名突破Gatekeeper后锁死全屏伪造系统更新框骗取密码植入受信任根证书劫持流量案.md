# [事件] OSX.Dok带有效开发者签名突破Gatekeeper后锁死全屏伪造系统更新框骗取密码植入受信任根证书劫持流量案

* **攻击类型**：德语税务钓鱼与全屏假冒系统更新强迫提权（受信任根证书注入 + 全局 HTTPS 中间人劫持 / `Bella` RAT 后门）
* **活跃时间与地区**：2017 年 4 月—7 月（签名时间 `2017-04-21`，4 月底 Check Point 与 Intego 披露） · 欧洲为主（德语区）及全版本 OS X / macOS Sierra 用户 · 假更新全屏界面持续锁屏约 5 分钟，至少要求用户两次输入管理员密码；涉事苹果开发者证书后续已被吊销
* **涉事软件与样本**：
  * 钓鱼附件与伪装载荷：`Dokument.zip` 内含 `Dokument`（冒用低分辨率像素化的 OS X 10.9 Mavericks 旧版 Preview 预览应用图标）；释放自拷贝应用 `/Users/Shared/AppStore.app`
  * 签名证书：Bundle 名称 `Trusteer.AppStore`，签发日期 `2017-04-21`，签名开发者名称 `Seven Muller`（持有有效 Apple 开发者签名绕过 Gatekeeper，后被 Apple 吊销）
  * 恶意家族：`OSX/Dok.A`（MITM 流量劫持变体）与 `OSX/Dok.B`（即开源后门 `Bella` RAT 变体）
  * 持久化与隐蔽路径：
    * `OSX/Dok.A`：初期写入 Login Items（登录项），完成后清理并替换为 `~/Library/LaunchAgents/com.apple.Safari.pac.plist`、`~/Library/LaunchAgents/com.apple.Safari.proxy.plist`、`~/Library/LaunchAgents/homebrew.mxcl.tor.plist`
    * `OSX/Dok.B`（Bella）：`~/Library/Containers/.bella/Bella`、`~/Library/Containers/.bella/bella.db`、`~/Library/LaunchAgents/com.apple.iTunes.plist`（若获取 root 权限则落盘至系统 `/Library/` 对应路径）
  * 基础设施与组件：本地部署 `brew`、`TOR` 与 `SOCAT`，改写系统网络 PAC 代理配置并向 `/Library/Keychains/System.keychain` 注入恶意 Root CA；`OSX/Dok.B` 连接位于俄罗斯的 C&C 服务器

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：德语税务主题钓鱼邮件投递有效签名伪装包

* **行为序列与强迫交互**：
  1. 攻击者面向欧洲 Mac 用户发起精准邮件钓鱼战役，发件人伪装成当地税务稽查人员 `Stefan Bormann`（署名「瑞士联邦税务局 Eidgenössische Steuerverwaltung」），邮件主题设为「Fragen zu der Steuererklärung」（纳税申报相关问题），内附压缩包 `Dokument.zip`。
  2. 解压后的 `Dokument` 实为带有有效 Apple 开发者签名（`Seven Muller` / `Trusteer.AppStore`）的恶意应用，表面使用像素化低分辨率的旧版 Preview 图标伪装成税务问题清单文档，借有效签名直接绕过 macOS Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件原文（德语）】**
> * `Subject: Fragen zu der Steuererklärung`（主题：关于纳税申报表的问题）
> * `"Guten Tag, mein Name ist Stefan Bormann, ich bin Steuerprüfer von Ihrem Bezirk. Es haben sich einige Fragen zu Ihrer Steuererklärung ergeben. Dieses Dokument enthält eine Liste von Fragen zu Ihrer Steuererklärung sowie meine Telefonnummer. Mit freundlichen GRÜSSEN, Stefan Bormann Eidgenössische Steuerverwaltung"`（您好，我叫 Stefan Bormann，是您所在地区的税务稽查员。关于您的纳税申报表存在若干疑问。本文件包含有关您纳税申报表的问题清单以及我的电话号码。谨致问候，Stefan Bormann，瑞士联邦税务局）

![阶段 1 实景（报告原图）：Check Point 捕获的 OSX/Dok 德语税务钓鱼邮件原貌，发件人冒充瑞士联邦税务局稽查员 Stefan Bormann 诱导下载附件](../../../../assets/report_screenshots/p1_perm/www-intego-com-33cc1cdc55_cb6c4702.png)

#### 阶段 2：假报错麻痹戒心与共享目录持久化驻留

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Dokument` 后，界面立即弹出一条伪造的 Preview 文件损坏报错框以消除怀疑（随后如系统存在原版 `AppStore` 则予删除并替换为恶意版本，自身复制为 `/Users/Shared/AppStore.app`）。
  2. 恶意程序赋予全部系统用户运行权限并删除初始下载副本，随后将 `/Users/Shared/AppStore.app` 添加至用户 Login Items（登录项），确保即便中断也能在重启登录后继续部署载荷。
* **真实诱骗原话 / 界面文案**：

> **【假冒系统文件损坏报错弹窗】**
> * `"The file Document could not be opened. It may be damaged or use a file format that Preview doesn’t recognize"`（无法打开文件 Document。它可能已损坏，或使用了“预览”无法识别的文件格式。）

#### 阶段 3：全屏置顶锁死与假冒 OS X 更新强迫提权（及 Dok.B 静默分支）

* **行为序列与强迫交互**：
  1. `OSX/Dok.A` 随即生成一个置于所有桌面窗口最顶层且不可移动、不可关闭的全屏警示窗口，彻底阻断用户切换或关闭操作，声称检测到安全问题必须立即安装「OS X Updates Available」更新。
  2. 当受害者被迫点击「Update All」按钮后，系统弹出密码请求框；分析证实该恶意软件至少强制用户两次输入管理员密码，全屏窗口在后台部署期间持续挂起约 5 分钟。
  3. **并发分支 `OSX/Dok.B`（Bella）**：使用相同 `Seven Muller` 签名并通过 `Dokument.zip` 投递的另一变体不弹出全屏假更新框，而是直接静默部署开源 macOS 远控木马 `Bella`，在用户无感知状态下潜伏运行。
* **真实诱骗原话 / 界面文案**：

> **【全屏假冒系统更新提示】**
> * `"OS X Updates Available"`（OS X 更新可用 — 原文转述该全屏窗口声称发现安全问题并要求立即更新，点击 `"Update All"`（全部更新）按钮后索取管理员密码）

#### 阶段 4：根证书植入、免密持久化与全局 HTTPS 中间人劫持

* **行为序列与强迫交互**：
  1. `OSX/Dok.A` 骗取管理员密码后，向 `/etc/sudoers` 追加免密特权规则（`ALL=(ALL) NOPASSWD: ALL`）实现后续静默 root 操作，随后后台安装 `brew` 包管理器并部署 `TOR` 与 `SOCAT`。
  2. 程序调用 `security` 工具向 `/Library/Keychains/System.keychain` 导入攻击者伪造的受信任 Root CA 根证书，并修改系统网络设置启用自动代理配置（PAC），使浏览器首先向 Tor 隐藏服务请求代理规则并将全部 HTTP/HTTPS 流量转发至攻击者中间人服务器解密窃听网银等登录凭据。
  3. 部署完成后关闭全屏窗口、移除初始登录项并删除自身主体文件掩盖痕迹，改由 `com.apple.Safari.pac.plist` 等三个 LaunchAgent 维持运行；若感染 `OSX/Dok.B`，木马则连接俄罗斯 C&C 服务器窃取 iOS 备份、钥匙串、iMessage 聊天记录、截图并具备密码钓鱼及音视频采集能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **有效开发者签名与图标伪装**：通过 `Trusteer.AppStore`（开发者 `Seven Muller`，2017 年 4 月 21 日签发）绕过 Gatekeeper 拦截；前端采用低分辨率像素化旧版 Preview 图标制造文档错觉。
* **全局特权与根证书劫持机制**：
  * `/etc/sudoers` 免密提权写入机制，消除后续系统命令的二次密码弹窗提示。
  * 系统级钥匙串信任注入：利用 macOS 原生 `security add-trusted-cert`（报告中笔误作 `add-trusted-vert`）向 `/Library/Keychains/System.keychain` 导入根证书以伪造任意 HTTPS 站点证书。
* **混淆式持久化命名与隐蔽落盘**：`OSX/Dok.A` 将代理与 Tor 守护配置伪装为 `com.apple.Safari.pac.plist`、`com.apple.Safari.proxy.plist` 与 `homebrew.mxcl.tor.plist`；`OSX/Dok.B` 则利用隐藏点号目录 `~/Library/Containers/.bella/` 存放本体与数据库 `bella.db`，并伪装为 `com.apple.iTunes.plist` 自启。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX/Dok Can Read Encrypted Web Traffic and Open a Backdoor on macOS - Intego](https://www.intego.com/mac-security-blog/osxdok-can-read-encrypted-web-traffic-open-a-backdoor)
  * [OSX.Dok Signed Bundle Gatekeeper Bypass, Root Certificate and Proxy Analysis](https://westoahu.hawaii.edu/cyber/forensics-weekly-executive-summmaries/weekly-executive-summary-for-week-july-21-2017)
