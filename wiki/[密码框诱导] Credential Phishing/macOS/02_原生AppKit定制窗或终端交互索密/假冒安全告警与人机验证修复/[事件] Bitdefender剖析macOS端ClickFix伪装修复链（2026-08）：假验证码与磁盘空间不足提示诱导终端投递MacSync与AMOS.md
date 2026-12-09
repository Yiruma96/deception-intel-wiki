# [事件] Bitdefender剖析macOS端ClickFix伪装修复链（2026-08）：假验证码与磁盘空间不足提示诱导终端投递MacSync与AMOS

* **攻击类型**：macOS 端 ClickFix 社会工程与恶意复制粘贴攻击（伪装 CAPTCHA 人机验证、软件下载指引与“磁盘空间不足”日常故障修复指南，诱导用户打开 Terminal 粘贴并运行外部下载脚本以投递信息窃密木马与后门）
* **活跃时间与地区**：2026 年 3 月（Google Ads 仿冒 `Claude Code` 行动）至 2026 年 8 月（2026 年 8 月 7 日发布） · 全球 macOS 用户 · 原文未披露具体感染数量或涉案金额。
* **涉事软件与样本**：
  * **恶意家族**：`MacSync`、`Atomic Stealer (AMOS)`、Mach-O 后门。
  * **伪装载体与分发平台**：假 CAPTCHA 验证框、软件下载/更新引导页、“磁盘空间不足（low disk space）”等故障排查页面；Google Ads 付费推广结果仿冒 `Claude Code`，落地页托管于 `Squarespace` 子域名。
  * **核心滥用组件**：macOS Spotlight（`Command + Space`）、原生终端 `Terminal`、剪贴板、`curl` / `bash` / `zsh` / `osascript` / `python` / `base64` 混淆命令串及管理员密码提示。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿人机验证、AI 工具推广与“磁盘空间不足”故障诱饵接触

* **行为序列与强迫交互**：
  1. **日常高频界面伪装触达**：攻击者不再局限于直接引导下载可疑 `.dmg` 或安装包，而是向 macOS 访客展示高度逼真的日常检查与运维提示界面，包括假冒 CAPTCHA 人机验证、常规软件下载或更新步骤，以及针对“磁盘空间不足（low disk space）”等常见 Mac 问题的故障排查（troubleshooting）指南。
  2. **付费搜索广告精准劫持（2026 年 3 月关联案例）**：Bitdefender 研究人员在 2026 年 3 月记录了一起滥用 Google Ads 付费广告的同类活动——广告结果冒充 `Claude Code`，将搜索用户引导至托管在 `Squarespace` 子域名上的伪造文档页面，专向 Mac 访客投递 ClickFix 指令。
* **真实诱骗原话 / 界面文案**：

> **【界面诱饵关键文案】**
> * `"verification"` / `"verification code,"` / `"token"`（页面声称需完成的“验证”、“验证码”或“令牌”）
> * `low disk space`（以“磁盘空间不足”等常见系统故障修复为借口的排查页面文案）

#### 阶段 2：诱导复制混淆命令并跨应用打开 Terminal 粘贴运行

* **行为序列与强迫交互**：
  1. **三步交互指令引导用户自执行**：恶意网页指示受害者亲自完成以下终端操作，把受害者转化为“木马启动器”：
     - 按下 `Command + Space` 调出 Spotlight 聚焦搜索，随后打开 `Terminal`（终端）；
     - 点击网页按钮复制一段所谓的“验证码”、“令牌（token）”或修复命令（实际是以 `curl`、`bash`、`zsh`、`osascript`、`python`、`base64` 开头或表现为冗长不可读字符的混淆命令）；
     - 在 Terminal 窗口中粘贴文本并按下回车键（Enter）执行。
  2. **绕过 Finder 下载与 Gatekeeper 应用信任链**：苹果的 Gatekeeper、代码签名校验与公证（Notarization）机制主要在用户通过 Finder 打开已下载应用程序时生效；当受害者自己在 Terminal 中执行粘贴命令时，脚本或载荷以用户自身权限直接从远端拉取并运行，从而跳过常规应用下载安全校验。
  3. **附加权限降级诱导（下载类诱饵变体）**：部分假冒下载或更新页还会进一步指示受害者绕过 macOS 警告、关闭系统安全设置，或在提示时输入管理员密码以“继续下载”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页显示虚假错误、CAPTCHA 验证提示或安装/磁盘清理步骤，指示用户按 `Command + Space` 打开 Spotlight 后开启 Terminal，复制网页提供的“验证码”“令牌（token）”或修复命令粘贴入终端并按回车执行，部分页面还要求用户绕过 macOS 警告、关闭安全设置或输入管理员密码以继续下载。

![阶段 2 实景（报告原图）：Bitdefender报告配图展示的macOS ClickFix攻击流——假验证提示经剪贴板粘贴至Terminal执行并窃取钥匙串、Cookie与加密钱包](../../../../assets/report_screenshots/p1_perm/www-bitdefender-com-86e73236e9_12a4e677.png)

#### 阶段 3：远端拉取 MacSync / AMOS / Mach-O 后门载荷

* **行为序列与强迫交互**：
  1. **解码执行远端载荷**：用户按下回车后，混淆命令在本地解码并从攻击者服务器远端拉取二阶段恶意程序——包括信息窃密木马 `MacSync`、`Atomic Stealer (AMOS)`（对应 2026 年 8 月初微软披露的同类 ClickFix 投递活动）或专用的 `Mach-O` 后门（2026 年 3 月仿冒 `Claude Code` 行动）。
  2. **隐蔽突破系统防御边界**：由于执行链由合法用户会话内的 Terminal 进程亲自发起，后续下载的脚本和二进制得以在常规软件拦截流程之外运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量浏览器凭据、钥匙串、iCloud 数据与加密钱包窃密

* **行为序列与强迫交互**：
  1. **聚焦高价值身份与金融凭据收割**：与传统展示广告或拖慢系统的流氓软件不同，Mac 端 ClickFix 投递的窃密木马专门瞄准可直接在设备外变现与接管账户的数据，包括：
     - 浏览器存储的活跃会话（sessions）、已保存密码及各类身份认证数据；
     - macOS 钥匙串（Keychain）条目；
     - iCloud 相关数据；
     - 加密货币钱包（cryptocurrency wallets）信息与凭据。
  2. **跨平台账户接管扩大危害**：攻击者利用窃取的会话 Cookie 与认证数据在初始感染之后接管受害者的电子邮箱、Apple 账户、密码管理器及金融账户，使单台 Mac 失陷迅速演变为多账户全面失守。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Just because you use a Mac doesn't mean you're safe from ClickFix attacks - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/mac-not-safe-clickfix-attacks)
