# [sample] macOS MacSync（40392d80）：单按钮无取消 Full Disk Access 弹窗强迫与 Ledger/Trezor 客户端投毒替换实样剖析

* **攻击类型**：高危权限诱导 · macOS `osascript` 单按钮强迫授权弹窗诱导开启「完全磁盘访问（Full Disk Access）」+ 浏览器/加密货币钱包窃密与客户端替换
* **活跃时间与地区**：首次捕获日期 `2026-09-25`（2026 年 9 月 `MacSync` 行动链第三阶段实样）· 全球范围（macOS 桌面端，收录于 MalwareBazaar）；明文脚本实样体积 `62,768` 字节（`62.8 KB`），未披露感染总数量或具体损失金额。
* **涉事软件与样本**：
  * **恶意家族**：`MacSync`
  * **原始交付文件名**：`stage3_40392d8068a3.applescript`（`62,768` 字节明文 AppleScript 源码，无代码签名）
  * **借用系统身份与宿主**：`/System/Applications/System Settings.app` 图标、`Terminal` / `Script Editor`、`osascript`
  * **C2 与木马客户端分发端点**：`hxxp://capricecapitalpartners[.]com/curl/b54cc90c9143f757e0ac59356414f14447d5f9cbbae0b0e61cf6b4e8ced28f42`、`hxxp://capricecapitalpartners[.]com/ledger/...`、`hxxp://capricecapitalpartners[.]com/trezor/...`
  * **窃密与投毒替换目标**：Apple Keychain、18 类浏览器及加密钱包目录（Chrome / Brave / Safari / Firefox、Exodus / Electrum / Coinomi / Atomic）、`/Applications/Ledger Live.app`、`Trezor Suite`
  * **实样 SHA-256**：`40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd`（归档包 SHA-256：`c818d4c2e22473b7d7003ee55505bdcfe0e55fa40596a4dd5ac742250aa4c0e`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_40392d8068a3_40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_40392d8068a37fad.applescript`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本落地与终端 / Script Editor 宿主唤起

* **行为序列与强迫交互**：
  1. `MacSync` 通过前置安装包或终端/清理引导页面将 `stage3_40392d8068a3.applescript` 明文脚本投递至受害者主机，诱导用户通过 `Script Editor` 或 `Terminal` 调用 `osascript` 执行。
  2. 脚本配合清除隔离属性（`quarantine xattr`）并建立 `LaunchAgents` 后台自启动驻留。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列终端 / 脚本编辑器引导参照文案】**
> * `"Do you want to allow this website to open \"Script Editor\"?"`（是否允许此网站打开「脚本编辑器」？）
> * `"1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the \"Return\" button. 3. Enter your device password and confirm the installation."`（1. 复制上方安装命令。2. 打开设备终端粘贴命令并按「Return」键。3. 输入设备密码并确认安装。）

![阶段 1 实景 1（同行为序列实验室参照）：伪装开发者终端命令安装引导页面，诱导用户复制粘贴执行脚本并配合弹窗输入设备密码](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

![阶段 1 实景 2（同行为序列实验室参照）：以释放磁盘空间或系统维护为借口诱导允许网站打开 Script Editor 执行命令以借用宿主权限](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_fda_lure.png)

#### 阶段 2：借系统设置图标弹出「单按钮无取消」强迫式 FDA 弹窗

* **行为序列与强迫交互**：
  1. 脚本启动后执行 AppleScript 原生 `display dialog`，加载 `/System/Applications/System Settings.app` 图标伪装成系统提示框。
  2. 弹窗**仅提供唯一的 `"Continue"` 按钮**（刻意不提供 `"Cancel"` 取消键），要求用户授予「完全磁盘访问权限（Full Disk Access）」并重新打开终端；同族交互中若用户按 `Esc` 键关闭则循环重弹。
  3. 用户点击确认后跳转至系统设置深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles`，引导受害者手动添加并勾选脚本宿主进程（`Terminal`）的完全磁盘访问开关。
* **真实诱骗原话 / 界面文案**：

> **【AppleScript 弹窗代码提取原话】**
> * 弹窗标题：`"Full Disk Access required!"`（需要完全磁盘访问权限！）
> * 弹窗正文：`"Please allow access and reopen the Terminal"`（请允许访问并重新打开终端）
> * 唯一按钮：`"Continue"`（继续 — 无取消出口）
>
> **【同族中文参考引导话术】**
> * 需要授予完全磁盘访问权限才能继续扫描并完成更新（引导至隐私与安全性面板手动开启开关）

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：脚本检测到无法读取 `~/Library/Cookies/` 后，弹出单按钮无取消、借 `FileVaultIcon` 系统图标伪装的 `Full Disk Access required!` 强迫诱导框](../../../../assets/samples/macos/40392d8068a3_sequoia_ai_step1.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：点击/确认 `Continue` 后，脚本立即通过 `x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles` 深链直接跳转至 macOS Sequoia 系统设置「Full Disk Access」授权列表页](../../../../assets/samples/macos/40392d8068a3_sequoia_ai_step2.png)

#### 阶段 3：全盘枚举与搬运 18 类浏览器/钱包数据及钥匙串

* **行为序列与强迫交互**：
  1. 获取完全磁盘访问权限后，脚本调用内部 `filesizer`、`writeText` 与 `readwrite` 等函数执行本地文件收割。
  2. 通过 `do shell script` 调用 `/usr/bin/mdls -name kMDItemFSSize -raw` 探测目标文件体积、`mkdir -p` 创建暂存目录，并利用 `open for access ... with write permission` 与 `cat` 批量搬运 Apple Keychain、Chrome/Brave/Safari/Firefox 浏览器资料及 Exodus/Electrum/Coinomi/Atomic 加密钱包配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：C2 外传与 Ledger/Trezor 硬件钱包客户端投毒替换

* **行为序列与强迫交互**：
  1. 脚本通过 Base64+Gzip 解密得到 C2 外传接口 `hxxp://capricecapitalpartners[.]com/curl/b54cc90c9143f757e0ac59356414f14447d5f9cbbae0b0e61cf6b4e8ced28f42`，打包上传窃取的凭据与钱包数据。
  2. 随后向 `hxxp://capricecapitalpartners[.]com/ledger/...` 与 `/trezor/...` 拉取木马化的 `Ledger Live` 与 `Trezor Suite` 客户端，直接覆盖 `/Applications/Ledger Live.app` 等正版应用实施二次资产窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件格式与头部声明**：`62,768` 字节明文 AppleScript 源码（文件头十六进制魔数 `757365204170706c`，解码为 `"use Appl..."`），源码头部显式声明框架引用以支持原生系统对话框交互：
  ```applescript
  use AppleScript version 2.4
  use framework "Foundation"
  use framework "AppKit"
  use scripting additions
  ```
* **单按钮强迫式弹窗核心代码**：
  ```applescript
  display dialog return & "Please allow access and reopen the Terminal" with title "Full Disk Access required!" buttons {"Continue"} default button "Continue" with icon imagePath
  ```
  * 其中 `imagePath` 引用 `/System/Applications/System Settings.app` 图标伪装系统权威性，`buttons {"Continue"}` 刻意省略取消按钮形成单出口强迫流转。
* **文件枚举、读写搬运与 Base64+Gzip 解密 C2**：
  * `filesizer` 函数执行 `do shell script "/usr/bin/mdls -name kMDItemFSSize -raw <target>"` 枚举目标文件大小。
  * `writeText` 与 `readwrite` 组合调用 `open for access filePath with write permission` 与 `do shell script "cat <src> > <dst>"` 实现敏感文件读取、搬运与暂存落地。
  * Base64+Gzip 解密后所得 C2 地址：`hxxp://capricecapitalpartners[.]com/curl/b54cc90c9143f757e0ac59356414f14447d5f9cbbae0b0e61cf6b4e8ced28f42`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地持久化实样的静态逆向剖析档案（无新增外部网页报道链接；关联主事件见 [GhostClaw与MacSync滥用系统设置深链配合指引弹窗诱导开启完全磁盘访问案](../../02_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%98%BB%E6%96%AD%E4%B8%94%E6%8B%92%E6%9D%83%E6%AD%BB%E5%BE%AA%E7%8E%AF%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20GhostClaw%E4%B8%8EMacSync%E6%BB%A5%E7%94%A8%E7%B3%BB%E7%BB%9F%E8%AE%BE%E7%BD%AE%E6%B7%B1%E9%93%BE%E9%85%8D%E5%90%88%E6%8C%87%E5%BC%95%E5%BC%B9%E7%AA%97%E8%AF%B1%E5%AF%BC%E5%BC%80%E5%90%AF%E5%AE%8C%E5%85%A8%E7%A3%81%E7%9B%98%E8%AE%BF%E9%97%AE%E6%A1%88.md)）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：`https://bazaar.abuse.ch/sample/40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd/`
  * 实样 SHA-256：`40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd`（归档 SHA-256：`c818d4c2e22473b7d7003ee55505bdcfe0e55fa40596a4dd5ac742250aa4c0e`）
  * 本地总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacSync_40392d8068a3_40392d8068a37fad28506ee4509f74ef9a469eb881636db68ee5de868ac48edd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacSync_40392d8068a37fad.applescript`
