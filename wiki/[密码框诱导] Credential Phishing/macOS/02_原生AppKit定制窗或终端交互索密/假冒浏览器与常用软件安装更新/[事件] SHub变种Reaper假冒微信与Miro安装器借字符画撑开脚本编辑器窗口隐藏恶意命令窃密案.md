# [事件] SHub变种Reaper假冒微信与Miro安装器借字符画撑开脚本编辑器窗口隐藏恶意命令窃密案

* **攻击类型**：macOS 信息窃取木马与持久化后门 / `applescript://` 界面遮蔽诱导与多品牌接力仿冒
* **活跃时间与地区**：2026 年 5 月 18 日由 SentinelOne 披露 · 面向全球非独联体（CIS）地区 macOS 用户（样本主动规避俄语输入法环境，原文未披露感染总量）
* **涉事软件与样本**：恶意家族 `SHub Stealer`（构建标签 `Reaper`，Build ID `6552824c59ddacb134073f24a4bd4724514a938a9dc59f1733503642faed3bd3`，内置构建哈希 `c917fcf8314228862571f80c9e4a871e`）；仿冒 `WeChat` 与 `Miro` 安装页（诱饵域 `qq-0732gwh22[.]com`、`mlcrosoft[.]co[.]com`、`mlroweb[.]com`）；主控 C2 `hebsbsbzjsjshduxbs[.]xyz` 及内置 Telegram Bot 遥测通道；针对 Chrome、Firefox、Brave、Edge、Opera、Vivaldi、Arc、Orion 浏览器，以及 Exodus、Atomic、Ledger Live、Electrum、Trezor Suite 钱包与 Telegram/iCloud/钥匙串凭据

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒安装页引流、指纹侦察与反调试

* **行为序列与强迫交互**：
  1. 受害者访问托管于 `qq-0732gwh22[.]com`、`mlcrosoft[.]co[.]com`（微软拼写抢注域）或 `mlroweb[.]com` 的假冒 WeChat 与 Miro 安装页面。
  2. 页面脚本先采集访客 IP、地理位置、WebGL 指纹及虚拟机/VPN 痕迹，同时枚举浏览器中的密码管理器（1Password、Bitwarden、LastPass）与加密钱包扩展（MetaMask、Phantom），经硬编码 Telegram Bot 回传操作者。
  3. 页面附带完整反分析逻辑，若检测到开发者工具开启则阻塞执行并覆写整页拒绝访问提示。
* **真实诱骗原话 / 界面文案**：

> **【检测到开发者工具时的页面覆写文案】**
> * `"Доступ запрещен"`（俄语：“拒绝访问”）

![阶段 1 实景（报告原图）：恶意落地页采集访客设备、VPN、虚拟机与 WebGL 指纹并回传 Bot 的前端脚本逻辑](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-94e3e297a0_5010089e.png)

![阶段 1 实景（报告原图）：恶意落地页枚举密码管理器与加密货币钱包等浏览器扩展的检测列表](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-94e3e297a0_80690957.png)

#### 阶段 2：借 `applescript://` 协议与字符画遮蔽诱导点击运行

* **行为序列与强迫交互**：
  1. 为绕过苹果 macOS `Tahoe 26.4` 针对 ClickFix 终端粘贴流程的防护，页面不再要求复制命令至终端，而是调用 `applescript://` URL 协议直接唤起系统自带的脚本编辑器（`Script Editor.app`）并预填动态生成的 AppleScript。
  2. 脚本顶部被刻意填入大型 `WECHAT` ASCII 字符画、虚假官方安装说明及逾千行空白换行，将底部真实的远端加载指令完全挤出默认可视区域，诱使受害者误认为正规安装向导并点击顶部运行（▶）按钮。
* **真实诱骗原话 / 界面文案**：

> **【脚本编辑器可视区伪装横幅文案】**
> * `"OFFICIAL WECHAT INSTALLER"`（“官方微信安装程序”）
> * `"PRESS ▶ TO INSTALL WECHAT v9.5"`（“按 ▶ 安装微信 v9.5”）
> * `"INCLUDES MINI PROGRAMS & PAY"`（“包含小程序与支付”）
> * `"© 2025 Tencent Inc."`（“© 2025 腾讯公司”）

![阶段 2 实景（报告原图）：利用 WECHAT ASCII 字符画与上千行换行填充将恶意指令隐藏在脚本编辑器可视区下方的构造片段](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-94e3e297a0_61ddef7f.png)

#### 阶段 3：伪装苹果安全更新、地域过滤与套取系统密码

* **行为序列与强迫交互**：
  1. 用户点击运行后，脚本输出伪造的苹果 `XProtectRemediator` 安全更新下载提示作为掩护，并在后台检测系统输入法偏好设置；若识别到俄语输入法（独联体 CIS 区域），则上报拦截事件并立即退出。
  2. 对非 CIS 主机，载荷经原生 `osascript` 在内存流中执行核心窃密脚本，弹出伪装 AppleScript 密码输入框骗取 macOS 登录密码以解密钥匙串及各类凭据，随后呈现一条误导性错误提示以打消受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【脚本运行阶段伪装输出提示】**
> * `"Downloading Update: https://support.apple.com/downloads/xprotect-remediator-150.dmg"`（“正在下载更新：苹果 XProtectRemediator 安装镜像”）
>
> **【原文转述话术】**
> * 恶意 AppleScript 弹出对话框要求用户输入 macOS 登录密码，随后显示一条误导性错误提示以分散怀疑。

#### 阶段 4：全量窃密、桌面钱包篡改与假谷歌更新后门驻留

* **行为序列与强迫交互**：
  1. 窃密引擎搜刮多款浏览器数据、加密钱包、开发者配置、钥匙串、iCloud 与 Telegram 会话，并集成类 AMOS 文档抓取模块扫描桌面与文稿目录中的办公文档、密钥文本与图片（总上限 150MB）；当暂存目录超过 85MB 时自动拆分为 70MB 压缩分片上传至 C2。
  2. 随后检查本机是否安装 Exodus、Atomic、Ledger Live、Trezor Suite 等桌面加密钱包，终止目标进程并替换为来自 C2 的篡改版核心应用包（`app.asar`），通过清除隔离属性与临时签名绕过 Gatekeeper 校验以持续劫持资金。
  3. 退出前在用户目录下构建仿冒 `Google Software Update` 的目录结构，并注册仿冒 `Google Keystone` 命名的 `LaunchAgent`，每 60 秒向 C2 心跳轮询并支持拉取执行远程载荷，形成长期持久化后门。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **URL 协议唤起与窗口视觉遮蔽架构**：利用 `applescript://` 协议直接向 `Script Editor.app` 注入预构建脚本，避开 Terminal 交互防护；通过大段 ASCII 字符画与上千行换行符实现可视区遮蔽，掩盖底部真实载荷加载逻辑。
* **前端反分析与目标画像机制**：落地页在触发载荷前完成设备/虚拟机/VPN 指纹采集与密码管理器/钱包扩展枚举，并结合控制台方法覆写、调试快捷键拦截、持续断点循环及开发者工具状态监听阻碍动态分析。
* **地域规避与无外源二进制执行**：依托系统偏好设置检查俄语输入源实施 CIS 地域过滤；二阶段核心逻辑经系统原生脚本引擎无落地运行，不引入陌生 Mach-O 可执行文件，显著降低基于静态文件特征的查杀检出率。
* **模块化资产收割与持久化伪装**：整合限额文档采集与分块上传机制、针对 Electron 类加密钱包核心资源包的替换与隔离属性绕过机制，以及伪装为 Google 更新组件的用户级 `LaunchAgent` 定时心跳后门。
* **端侧检测防御焦点**：检测面需从传统终端粘贴监控前移至非预期 `Script Editor.app` 唤起、浏览器到 `osascript`/Shell 解释器的跨进程执行链，以及伪装主流厂商命名空间的异常用户级 `LaunchAgent` 创建行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SHub Reaper | macOS Stealer Spoofs Apple, Google, and Microsoft via applescript:// Script Editor Padding - SentinelOne](https://www.sentinelone.com/blog/shub-reaper-macos-stealer-spoofs-apple-google-and-microsoft-in-a-single-attack-chain)
* [SHub Reaper macOS Stealer-Backdoor Spoofs WeChat, Miro, Google, Microsoft & Apple via Pure AppleScript to Evade XProtect - Dark Reading](https://www.darkreading.com/threat-intelligence/stealer-spoofs-google-microsoft-apple-backdoors-macos)
