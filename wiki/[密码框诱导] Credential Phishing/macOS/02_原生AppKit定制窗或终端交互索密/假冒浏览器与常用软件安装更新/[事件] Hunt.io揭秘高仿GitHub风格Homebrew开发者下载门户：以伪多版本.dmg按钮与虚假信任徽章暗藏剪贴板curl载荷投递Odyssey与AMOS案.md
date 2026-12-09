# [事件] Hunt.io揭秘高仿GitHub风格Homebrew开发者下载门户：以伪多版本.dmg按钮与虚假信任徽章暗藏剪贴板curl载荷投递Odyssey与AMOS案

* **攻击类型**：ClickFix 剪贴板投毒社会工程学攻击（macOS 开发者定向仿冒） · 高仿 GitHub / `Homebrew` 开源门户结合伪多版本 `.dmg` 与虚假安全徽章 + 禁用选区并暗中向剪贴板写入 Base64 混淆 `curl` 载荷 + 诱导粘贴至 Terminal 清除隔离属性运行窃密器
* **活跃时间与地区**：主托管基础设施自 **2023 年 9 月**起持续活跃（2025 年 6–7 月扩展 FTP 与备用节点），Hunt.io 基于 **2025 年 5 月 1 日**后抓取数据测绘并在 **2025 年 10 月 16 日**披露 · 面向全球 macOS 开发者及金融/交易用户 · 共发现超过 **85 个**复用同一 Base64 安装器载荷模式的钓鱼域名
* **涉事软件与样本**：
  * **投递恶意家族**：`Odyssey Stealer` 与 `AMOS`（Atomic macOS Stealer）
  * **仿冒目标品牌**：`Homebrew`、`LogMeIn`（Resolve）、`TradingView`、`Phantom`、`Filmora`
  * **典型仿冒与分发域名（已脱敏）**：`homebrewonline[.]org`、`homebrewupdate[.]org`、`homebrewclubs[.]org`、`homebrewfaq[.]org`、`logmeln[.]com`、`logmeeine[.]com`、`tradingviewen[.]com`、`sites-phantom[.]com`、`filmoraus[.]com`、`bonoud[.]com`（`/get3/install.sh`、`/get6/update`）
  * **核心关联基础设施**：IP `93.152.230[.]79`（ASN `AS210006`，登记名义 `Shereverov Marat Ahmedovich`，位于芬兰赫尔辛基；运行 HTTP/SSH/FTP/IMAPS/POP3S 及 `FASTPANEL` 8888 端口）与备用 IP `195.82.147[.]38`（复用签发给 `trading.example.com` 的 SSL 证书）
  * **关联行为与受影响组件**：剪贴板劫持（`navigator.clipboard` / `document.execCommand('copy')`）、macOS `Terminal`、Gatekeeper 扩展属性清除（`xattr`）、`AppleScript`（`osascript`）反虚拟机检测、Microsoft OneDrive 更新进程终止、macOS XPC 服务（`nsurlstoraged`、`CoreSpotlightService`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 GitHub 与 Homebrew 开发者门户引流及虚假信任包装

* **行为序列与强迫交互**：
  1. 攻击者依托共享同一套 SSL 证书与管理面板的 85 余个钓鱼域名，批量搭建像素级复刻 `Homebrew`（如 `homebrewupdate[.]org`）、`LogMeIn Resolve`（如 `logmeeine[.]com`）及 GitHub 开源下载页视觉风格的钓鱼门户。
  2. 网页重点铺设 `"Download for macOS"` 标题、面向不同 macOS 芯片/版本的 `.dmg` 下载按钮、产品演示视频与伪造的绿色 `"Verified Publisher"` 信任徽章，消解技术开发者对非官方站点的防备。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Homebrew 与 LogMeIn 门户页面可见诱导文案（报告原文与 Fig.1 实景）】**
> * 虚假下载门户主标题与信任徽章：`"Download for macOS"` / `"Verified Publisher"`
> * 仿冒 Homebrew 页文案（`homebrewupdate[.]org`）：`"Homebrew"` / `"The Missing Package Manager for macOS (or Linux)"` / `"Install Homebrew"` / `"macOS Terminal or Linux shell prompt"`（表面展示 `raw.githubusercontent.com` 安装语句）
> * 仿冒 LogMeIn Resolve 页文案（`logmeeine[.]com`）：`"Resolve"` / `"Refreshingly simple IT support software designed for the ways your teams work"`，并在 `"For Mac Os"`（`Intel/M1/M2/M3/M4`）指引中给出按键步骤提示：`Command + Space` 打开 Spotlight → 输入 `"Terminal"` 并按 `Return` → 点击 `'Copy'` 按钮 → 按 `Command + V` 粘贴至终端并按 `Return` 运行。

![阶段 1 实景（报告原图）：安全研究员披露的仿冒 LogMeIn Resolve（logmeeine.com）与仿冒 Homebrew（homebrewupdate.org）钓鱼下载页截图](../../../../assets/report_screenshots/p1_perm/hunt-io-d8a36d8899_800cc1bf.png)

#### 阶段 2：点击「Copy」触发剪贴板劫持与防查验反制

* **行为序列与强迫交互**：
  1. 受害者点击网页提供的「Copy（一键复制）」按钮准备安装工具时，页面 JavaScript（兼容现代剪贴板接口与老旧浏览器 `document.execCommand('copy')` 回退方案）并未复制页面表面可见的正常命令行，而是暗中将经过 Base64 编码的恶意 `curl` 管道指令写入系统剪贴板。
  2. 为防止开发者核验复制内容，网页前端脚本特意禁用安装指令区块的**文本选中功能与右键上下文菜单**，同时在点击后立刻将按钮文字切换为确认状态，并向服务端 `notify.php` 发送 JSON POST 请求统计成功复制的潜在受害者。

![阶段 2 基础设施实景（报告原图）：Hunt.io 测绘的恶意分发节点 93.152.230.79 活跃端口与注册信息视图](../../../../assets/report_screenshots/p1_perm/hunt-io-d8a36d8899_c474634e.png)

* **真实诱骗原话 / 界面文案**：

> **【前端欺骗按钮交互】**
> * 复制按钮标签：`"Copy"`（点击后立即替换为已复制确认提示，掩盖剪贴板内容被掉包的事实）

#### 阶段 3：终端粘贴执行、清除 Gatekeeper 隔离标记与反沙箱检测

* **行为序列与强迫交互**：
  1. 开发者基于命令行操作习惯将剪贴板内容粘贴至 `Terminal` 回车运行后，解码后的指令从远端服务器（如 `bonoud[.]com/get3/install.sh`、`/d/vipx`、`/d/roberto`）静默拉取一阶段安装脚本，下载二阶段窃密二进制至 `/tmp/update`。
  2. 安装脚本主动清除文件扩展属性（`xattr`）以剥离 macOS Gatekeeper 隔离标记（Quarantine Flag），赋予可执行权限后拉起 `Odyssey Stealer` 或 `AMOS`；随后采用多层解释器嵌套链（`/bin/sh` → `/bin/bash` → `sudo` → `/bin/zsh`）从 `/Users/run/` 用户可写目录执行并尝试利用缓存凭据或宽松配置提权。
  3. 窃密执行前，载荷调用 `AppleScript`（`osascript`）运行 `system_profiler` 检索 `"QEMU"`、`"VMware"`、`"KVM"`、`"Chip: Unknown"`、`"Intel Core 2"` 及特定硬件序列号等虚拟化特征，一旦命中则立即以退出码 `100` 中止。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段终端内的额外文字交互。

#### 阶段 4：系统指纹测绘、中断云同步与盗取开发凭据及加密钱包

* **行为序列与强迫交互**：
  1. 通过沙箱检测后，载荷进一步利用 `system_profiler` 采集宿主机硬件与内存详情（`SPMemoryDataType`、`SPHardwareDataType`）回传 C2 以评估目标价值。
  2. 为阻碍用户察觉或云端恢复，恶意程序通过 `launchctl` 向 Microsoft OneDrive 更新同步进程发送终止信号，同时经 `xpcproxy` 交互调用 `nsurlstoraged`、`CoreSpotlightService` 等系统 XPC 服务以混入正常系统进程背景。
  3. 最终 `Odyssey Stealer` 与 `AMOS` 完成对目标系统信息、浏览器敏感数据及加密货币钱包凭据的收割外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ClickFix 前端剪贴板掉包与反审计设计（高阶战术归类：初始访问、执行、防御规避）**：
  * 钓鱼页面将视觉上可信的 `Homebrew` / `LogMeIn` 安装指引与剪贴板重写逻辑解耦，通过禁用文本划选和右键菜单阻止用户审阅复制字符串，并以 `notify.php` 埋点追踪交互转化率；全网同源 Base64 载荷模板已关联至少 85 个复用域名。
* **跨阶段执行链、去隔离与系统隐蔽机制**：
  * **Gatekeeper 绕过与多层解释器混淆**：通过远端脚本落地 `/tmp/update` 并清除 `xattr` 隔离属性直接规避苹果公证拦截；执行阶段串联 `sh` / `bash` / `sudo` / `zsh` 多层进程树并驻留用户空间目录，干扰基于标准系统路径的进程追踪与提权监控。
  * **环境指纹与生态干扰**：结合 `osascript` + `system_profiler` 构建虚拟化退出门控（退出码 `100`），并借 `launchctl` 终止 OneDrive 同步与依托 `xpcproxy` 调用合法 XPC 服务实现长期隐蔽。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Odyssey Stealer & AMOS Hit macOS Developers with Fake GitHub-Style Homebrew Portals & Hidden Clipboard Curl Payloads - Hunt.io](https://hunt.io/blog/macos-odyssey-amos-malware-campaign)
