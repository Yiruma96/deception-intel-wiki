# [事件] Matryoshka窃密行动借仿冒软件评测域名重定向诱导终端粘贴、循环弹假System Preferences密码框并以伪不兼容报错退场案

* **攻击类型**：macOS ClickFix 社工终端粘贴执行 / 仿冒系统密码弹窗钓鱼与加密钱包篡改窃密
* **活跃时间与地区**：2026 年 2 月（依据报告截图与素材记录） · 面向全球 macOS 用户（原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：恶意行动 `Matryoshka`（Intego 检测名 `trojan:OSX/Stealer.sh`、`trojan:AppleScript/Stealer.gen`）；拼写抢注域名 `comparisions[.]org`（仿冒 `comparisons.org`）；伪装 GitHub 风格的 macOS 下载页（带 `Verified Publisher` 标签及仿冒字串 `https://apps.apple.com/hidenn-gift.application/macOsAppleAplicationSetup42141`）；TDS 路由网关 `macfilesendstream[.]com/r2/`；C2 域名 `barbermoo[.]xyz`（端点 `/curl/[TOKEN]`、`/dynamic`、`/gate`、`/ledger/...`，鉴权头 `api-key: 5190ef17…`）；核心载荷 `rogue.sh`（SHA-256: `d675bff1b895b1a231c86ace9d7a39d5704e84c4bc015525b2a9c80c39158338`）、内层加载器（SHA-256: `48770b6493f2b9b9e1d9bdbf482ed981e709bd03e53885ff992121af16f76a09`）、观测样本（SHA-256: `62ca9538889b767b1c3b93e76a32fb4469a2486cb3ccb5fb5fa8beb2dd0c2b90`）、AppleScript 载荷 `rogue_applescript.scpt`（原文未公布哈希）；本地暂存路径 `/tmp/osalogging.zip`；受影响钱包应用 `Trezor Suite`、`Ledger Live`（`/Applications/Ledger Live.app`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：拼写抢注触达与流量分发重定向

* **行为序列与强迫交互**：
  1. 受害者访问软件评测网站时误输多出一个字母的抢注域名 `comparisions[.]org`。
  2. 站点通过流量分发系统（TDS，含 `macfilesendstream[.]com/r2/`）识别 macOS 访客并跳转至恶意下载诱导页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造 macOS 下载页诱导终端粘贴执行

* **行为序列与强迫交互**：
  1. 落地页伪装为带“Verified Publisher”标识的 GitHub macOS 下载页，提供单行“终端安装”命令及绿色复制按钮。
  2. 页面分步引导用户打开 Spotlight 搜索并启动 `Terminal`，粘贴命令回车后直接拉取并执行多层嵌套载荷，绕过浏览器常规下载与安全预期。
* **真实诱骗原话 / 界面文案**：

> **【伪装终端安装页面文案（报告截图）】**
> * `"Download for macOS"` / `"Verified Publisher"`（“macOS 版下载” / “已验证发布者”）
> * `"Terminal installation: Advanced users can perform installation with a single terminal command."`（“终端安装：高级用户可通过单条终端命令完成安装。”）
> * `"How to open Terminal on Mac: 1. Press Command (⌘) + Space to open Spotlight Search. 2. Type "Terminal" and press Return. 3. Once the Terminal window is open, you can proceed with the steps below."`（“如何在 Mac 上打开终端：1. 按 Command (⌘) + Space 打开聚焦搜索。2. 输入‘Terminal’并按回车。3. 终端窗口打开后即可继续以下步骤。”）
> * `"Installation via Terminal command: 1. Copy the installation command above. 2. Open Terminal, paste the command and press Return. 3. Enter your device password and confirm installation."`（“通过终端命令安装：1. 复制上方安装命令。2. 打开终端，粘贴命令并按回车。3. 输入设备密码并确认安装。”）
> * `"Installing packages please wait..."`（终端回显：“正在安装软件包，请稍候……”）

![阶段 2 实景（报告原图）：仿冒 GitHub 下载界面与终端复制粘贴分步引导截图](../../../../assets/report_screenshots/p1_perm/www-intego-com-b63c6e612e_5d11f712.png)

#### 阶段 3：循环弹出伪造系统偏好设置密码框

* **行为序列与强迫交互**：
  1. 一阶段脚本在内存中展开后通过 `osascript` 拉起 AppleScript 窃密载荷。
  2. 若静默获取敏感凭据失败，脚本进入交互式钓鱼循环，反复弹出标题伪装为 `System Preferences` 的原生风格输入框，直至受害者输入开机密码。
* **真实诱骗原话 / 界面文案**：

> **【伪装系统密码弹窗文案】**
> * 弹窗标题：`"System Preferences"`（“系统偏好设置”）；提示正文：`"Required Application Helper. Please enter password to continue."`（“需要应用程序辅助工具。请输入密码以继续。”）

#### 阶段 4：钱包篡改重签名、数据回传与伪不兼容退场

* **行为序列与强迫交互**：
  1. 载荷搜集浏览器与钱包数据打包为 `/tmp/osalogging.zip` 回传 C2，并清理临时归档文件。
  2. 针对桌面硬件钱包实施破坏性接管：发现 `Trezor Suite` 时终止进程并下载恶意包替换；发现 `Ledger Live` 时替换其包内 `app.asar` 并本地临时重签名。
  3. 窃密结束后主动弹出“当前 Mac 不支持此应用”的虚假系统错误框，使受害者误判为软件架构不兼容而延误排查。
* **真实诱骗原话 / 界面文案**：

> **【虚假兼容性错误弹窗文案】**
> * `"Your Mac does not support this application. Try reinstalling or downloading the version for your system."`（“您的 Mac 不支持此应用程序。请尝试重新安装或下载适用于您系统的版本。”）

---

### 真实样本静态逆向与代码对抗特征

* **套娃式内存解包架构**：首阶段脚本 `rogue.sh` 将内层加载器封装在 Base64 与 gzip 压缩的内联数据块中，运行时通过解码解压管道直接在内存中求值展开，减少明文脚本落盘以规避基础静态检测。
* **后台静默与 API 门控通信**：内层加载器（`daemon_function`）将标准输出与错误流重定向并置于后台异步运行，使终端窗口迅速恢复提示符；向 C2（`barbermoo[.]xyz` 的 `/dynamic` 与 `/gate` 端点）拉取 `rogue_applescript.scpt` 及上传暂存包时，强制校验自定义请求头 `api-key`，缺省时返回通用错误以干扰自动化沙箱探测。
* **AppleScript 提权诱骗与局部包篡改**：`rogue_applescript.scpt` 结合原生对话框死循环骗取密码，并对 Electron 框架钱包 `Ledger Live` 仅替换核心归档 `app.asar` 后执行 `codesign` 临时重签名以降低完整性告警；端侧防御应重点监控终端子进程触发的 `osascript` 网络执行流、`/tmp/` 异常压缩暂存以及 `/Applications` 下钱包应用签名的非授权变更。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unpacking the 'Matryoshka' ClickFix Variant: Typosquatting, System Preferences Password Loop & Fake Compatibility Exit Prompt - Intego](https://www.intego.com/mac-security-blog/matryoshka-clickfix-macos-stealer)
