# [事件] macOS第三方应用Sparkle更新框架遭HTTP中间人劫持弹出伪造新版本升级框诱导点击执行恶意代码实证

* **攻击类型**：供应链与更新机制劫持 · 中间人交互诱骗（明文 AppCast 篡改与 WebView 脚本执行）
* **活跃时间与地区**：2016年1月—2016年2月（安全研究员 Radek 于 1 月底至 2 月初披露并更新，2 月 9 日媒体广泛报道） · 全球（波及 OS X 10.10 Yosemite、10.11 El Capitan 及更早版本上数百款非 Mac App Store 第三方应用；OS X 系统内置更新器与 2011 年已弃用 Sparkle 的 Pixelmator 不受影响）
* **涉事软件与样本**：受影响或使用 `Sparkle Updater`（1.13.1 之前版本）框架的代表性第三方应用包括 `SequelPro`（实证演示版本 v1.1）、`VLC`（后续紧急升级框架修复）、`Facebook Origami`（当日修复）、`Adium`、`Coda`、`iTerm`、`Tunnelblick`、`Camtasia`、`uTorrent`、`DuetDisplay`、`Sketch` 等；关键配置项 `Info.plist` 中的 `SUFeedURL` 明文 HTTP 源；载荷载体为伪造 AppCast XML 响应与外部挂载卷上的 `.terminal` 配置文件

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：正版应用周期性或手动触发明文更新检查

* **行为序列与强迫交互**：
  1. 受害者在公共 Wi-Fi 等不可信局域网环境中运行集成旧版 Sparkle 框架的第三方 macOS 应用（如实证案例中的 Sequel Pro 1.1），应用启动周期性静默检查或用户手动点击检查更新。
  2. 虽然多数应用在下载二进制更新包时已启用 HTTPS 与 DSA 签名校验，但其 `Info.plist` 中配置的 `SUFeedURL` 仍通过未加密的 HTTP 协议请求 AppCast XML 更新源，为中间人篡改留下入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Sparkle 更新框架向 AppCast 服务器拉取 XML 响应并在本地 WebView 组件中渲染的工作机制示意](../../assets/report_screenshots/p1_perm/vulnsec-com-0823b58c38_29690a4d.png)

#### 阶段 2：局域网中间人劫持并篡改 AppCast XML 响应

* **行为序列与强迫交互**：
  1. 处于同一局域网的攻击者借助伪造 Wi-Fi 热点或流量嗅探/DNS 欺骗实施中间人（MITM）攻击，将目标应用发往 AppCast 服务器（如 `www.sequelpro.com`）的明文 HTTP 请求重定向至攻击者服务器。
  2. 攻击者无需伪造应用二进制或破解 DSA 私钥，只需在伪造的 AppCast XML 响应中人为抬高 `sparkle:version`（如置为 `9999` / `9.99`），并在 `<description>` 发行说明字段嵌入恶意 HTML 与 JavaScript 代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：局域网 Wi-Fi 环境下攻击者拦截受害者（Bob）与 AppCast 服务器之间明文通信的中间人攻击拓扑](../../assets/report_screenshots/p1_perm/vulnsec-com-0823b58c38_d8c787e4.png)

#### 阶段 3：正版应用弹出原生受信任升级窗并渲染恶意 WebView

* **行为序列与强迫交互**：
  1. 因响应中的版本号高于本地安装版本，正版应用立即向受害者弹出带官方应用图标的原生 `"Software Update"` 升级对话框。
  2. 对话框下方的 `"Release Notes:"`（发行说明）区域由内嵌 WebKit WebView 直接解析并渲染被篡改的 HTML 内容，同时自动执行其中植入的 JavaScript，而无需等待用户点击任何升级按钮；攻击者亦可同步伪造更新说明诱导用户点击蓝色的 `"Install Update"` 默认按钮。
* **真实诱骗原话 / 界面文案**：

> **【原生升级弹窗标题与版本提示文案（Sequel Pro 实证截图）】**
> * 窗口标题：`"Software Update"`（软件更新）
> * 主标题：`"A new version of Sequel Pro is available!"`（Sequel Pro 有新版本可用！）
> * 版本说明：`"Sequel Pro 9.99 is now available—you have 1.1. Would you like to download it now?"`（Sequel Pro 9.99 现已可用——您当前版本为 1.1。是否立即下载？）
> * 按钮与选项：`"Automatically download and install updates in the future"`（今后自动下载并安装更新）、`"Skip This Version"`（跳过此版本）、`"Remind Me Later"`（稍后提醒）、`"Install Update"`（安装更新）
>
> **【WebView 发行说明区篡改内容（研究实证文案）】**
> * `"Modified message — It means that our MITM attack is working."`（已篡改的消息——这表明我们的中间人攻击正在生效。）

![阶段 3 实景（报告原图）：Sequel Pro 弹出伪造 9.99 版本的原生 Sparkle 软件更新弹窗，发行说明 WebView 已渲染中间人注入内容](../../assets/report_screenshots/p1_perm/vulnsec-com-0823b58c38_7526bfc8.png)

#### 阶段 4：滥用非安全协议句柄绕过 Gatekeeper 实现远程代码执行或本地敏感信息读取

* **行为序列与强迫交互**：
  1. 除将浏览器重定向至挂马钓鱼站点外，旧版 Sparkle 的 WebView 还允许解析 `ftp://`、`smb://`、`afp://` 与 `file://` 等外部/本地协议句柄。
  2. 当注入脚本触发系统自动挂载攻击者远程共享卷至固定 `/Volumes/<服务器名>/` 目录并调用其中预置的 `.terminal` 终端配置文件时，OS X 不会对 `.terminal` 脚本配置执行签名与 Gatekeeper 校验，从而在加载配置文件时自动执行启动命令达成远程代码执行（RCE）；此外，若服务端 XML 本身失陷，即便启用 HTTPS 仍可能触发第二类 WebView 协议解析缺陷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层漏洞成因**：
  1. **明文传输配置缺陷**：开发者在 `Info.plist` 中将 `SUFeedURL` 设为 `http://`，使 XML 元数据与发行说明丧失完整性保护；即便安装包本体具备 HTTPS 与 DSA 签名校验，更新提示界面仍完全暴露于中间人篡改。
  2. **WebView 协议处理与 XML 解析脆弱性**：发行说明 WebView 未禁绝脚本执行与 `file://` / `ftp://` 等危险协议跳转，结合 OS X 自动挂载外部卷及 `.terminal` 配置文件豁免 Gatekeeper 的系统行为构成 RCE 链条；同时 AppCast XML 解析器在未修补版本中易受实体扩展拒绝服务（Billion Laughs，实测致 SequelPro 瞬间占用 3GB 内存）与本地文件实体引用（XXE）影响（Sparkle 已对 XXE 外带 OOB 做防护）。
* **官方修复与防御基线**：Sparkle 维护团队于披露当日推出补丁并在 `1.13.1` 版本中彻底收敛 WebView 协议解析与脚本风险；应用开发者须同步将 `Info.plist` 中的 `SUFeedURL` 全面切换至配置有效证书的 `https://` 源，并集成最新版 Sparkle 框架。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How I discovered a Sparkle Updater vulnerability in hundreds of Mac OS X applications](https://vulnsec.com/2016/osx-apps-vulnerabilities)
  * [Sparkle Updater vulnerability puts huge number of Mac apps at risk of hijacking](https://9to5mac.com/2016/02/09/sparkle-vulnerability-os-x)
