# [APT] Evasive Panda 借祈愿法会水坑渲染假 Chrome 崩溃修复页投递新签 macOS 载荷案

* **攻击类型**：高危权限诱导 · 战略性水坑网页欺骗（Fake Browser Crash Fix）与软件供应链木马投递（macOS / Windows 双平台载荷）
* **活跃时间与地区**：2023 年 9 月（供应链投毒起始）至 2024 年 1 月 14 日（水坑脚本发现）、1 月 25 日（苹果吊销签名证书）、3 月 7 日（ESET 公开披露） · 重点定向覆盖印度（占水坑目标 IP 段多数，如达兰萨拉、德里、孟买等）、台湾、澳大利亚、美国（含佐治亚理工学院网段 `128.61.64.0/24`）及香港，并发现日本受害者下载了被篡改的 Windows 安装包
* **涉事软件与样本**：
  * **攻击组织**：Evasive Panda（又名 Bronze Highland / Daggerfly）
  * **被劫持水坑与供应链网站**：`kagyumonlam[.]org`（印度噶举祈愿法会官网，被篡改 `/media/vendor/jquery/js/jquery.js?3.6.3`）、`monlamit[.]com`（印度藏语翻译软件开发商官网，被植入木马化安装包）、`tibetpost[.]net`（被滥用于托管后续载荷）
  * **伪装载体与载荷**：`certificate.pkg`（SHA-1：`5273B45C5EABE64EDBD0B79F5D1B31E2E8582324`，macOS 下载器）、`certificate.exe`（SHA-1：`5E5274C7D931C1165AA592CDC3BFCEB4649F1FF7`，Windows 释放器）、`monlam-bodyig-mac-os.zip`（SHA-1：`57FD698CCB5CB4F90C014EFC6754599E5B0FBE54`）、`Monlam-Grand-Tibetan-Dictionary-for-mac-OS-X.zip`（SHA-1：`52FE3FD399ED15077106BAE9EA475052FC8B4ACC`）、`monlam-bodyig3.zip`（SHA-1：`A942099338C946FC196C62E87942217BF07FC5B3`）、`Monlam_Grand_Tibetan_Dictionary_2018.zip`（SHA-1：`3EEE78EDE82F6319D094787F45AFD9BFB600E971`）、`deutsch-tibetisches_w__rterbuch_installer_windows.zip`（SHA-1：`944B69B5E225C7712604EFC289E153210124505C`）
  * **恶意家族与组件**：`Nightdoor`（PDB 路径称 `NetMM`）、`MgBot`、`Security~.x64`（SHA-1：`C0575AF04850EB1911B000BF56E8D5E9362A61E4`）、`Security~.arm64`（SHA-1：`7C3FD8EE5D660BBF43E423818C6A8C3231B03817`）、`Security.fat`（SHA-1：`FA78E89AB95A0B49BC0663F7AB33AAF1A924C560`）、`memmgrset.dll`（SHA-1：`8591A7EE00FB1BB7CC5B0417479681290A51996E`）、`RPHost.dll`（SHA-1：`FA44028115912C95B5EFB43218F3C7237D5C349F`）
  * **代码签名证书**：`Apple Development: ya ni yang (2289F6V4BN)`（序列号 `49:43:74:D8:55:3C:A9:06:F5:76:74:E2:4A:13:E9:33`，指纹 `77DBCDFACE92513590B7C3A407BE2717C19094E0`，2024-01-04 签发，2024-01-25 吊销）；另见已过期证书 `KP MOBILE`（指纹 `D4938CB5C031EC7F04D73D4E75F5DB5C8A5C04CE`）
  * **C2 与托管地址**：`update.devicebug[.]com`（`/getVersion.php`、`/fixTools/certificate.exe`、`/assets_files/config.json`）、`188.208.141[.]204:5040`、Google Drive API（OAuth 2.0 令牌通道）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑门户植入与访客网段精准筛选

* **行为序列与强迫交互**：
  1. 攻击者于 2024 年 1 月年度祈愿法会（Bodhgaya, India）前后攻陷主办方官网 `kagyumonlam[.]org`，在正版 `jquery.js?3.6.3` 末尾追加混淆脚本。
  2. 受害者浏览官网时，脚本首先向本机回环地址 `http://localhost:63403/?callback=handleCallback` 发起请求，若已植入的 macOS 本地监听程序返回 `handleCallback({"success":true })` 则跳过投毒。
  3. 对未感染设备，脚本向 `https://update.devicebug[.]com/getVersion.php` 请求由访客 IP 前三段与固定盐值计算的 MD5 哈希，并与脚本内置的 74 个目标网段哈希比对；命中印度、台湾、澳大利亚、美国及香港目标网段后触发页面劫持。
  4. 同步存在软件供应链分支：攻击者早于 2023 年 9 月起篡改藏语翻译软件官网 `monlamit[.]com` 的 Windows 与 macOS 官方安装包，使自然下载用户直接落入同类加载链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的独立话术（该阶段为静默 JS 检测与目标筛选）。

#### 阶段 2：伪造 Chrome 崩溃页面与「立即修复」强迫下载

* **行为序列与强迫交互**：
  1. 命中目标网段后，恶意 JS 立即覆盖正常页面 DOM，渲染出高度仿冒 Google Chrome 经典崩溃提示的虚假错误页。
  2. 页面引导访客点击显眼的修复按钮以恢复网页访问；脚本根据浏览器 User-Agent 识别操作系统，分别向 Windows 访客下发 `certificate.exe`、向 macOS 访客下发 `certificate.pkg` 安装包。
* **真实诱骗原话 / 界面文案**：

> **【水坑页面伪造浏览器崩溃提示与按钮文案】**
> * `"Aw, Snap!"`（仿冒 Google Chrome 标签页崩溃报错标题）
> * `"Immediate Fix"`（“立即修复”——诱导点击下载恶意修复程序的按钮文案）

#### 阶段 3：滥用新签发 Apple 开发者证书绕过拦截并建立持久化

* **行为序列与强迫交互**：
  1. macOS 受害者双击运行下载的 `certificate.pkg`（或从 `monlamit[.]com` 下载的木马化 `.pkg` 安装包），因内部 Mach-O 二进制签有仅在行动前 3 天（2024-01-04）刚申请的真实 Apple 开发者证书 `ya ni yang (2289F6V4BN)`，得以绕过基础未签名提示完成安装。
  2. 安装包内置的 post-install 脚本将 Mach-O 复制到 `$HOME/Library/Containers/CalendarFocusEXT/`，并创建 LaunchAgent `$HOME/Library/LaunchAgents/com.Terminal.us.plist` 建立持久化；水坑渠道的 macOS 样本还会额外释放监听 `TCP 63403` 端口的本地守护进程，用于后续屏蔽同一主机重复触发水坑弹窗。
  3. Windows 渠道运行 `certificate.exe` 或木马化 `autorun.exe` 后，通过白加黑 DLL 侧载加载中间下载器（`memmgrset.dll` 或由 C64 Forever 组件 `MonlamUpdate.exe` 侧载的 `RPHost.dll`）。
* **真实诱骗原话 / 界面文案**：原文未披露安装向导阶段的额外诱骗文字。

#### 阶段 4：硬件 UUID 校验、剥离隔离属性与仿冒系统浏览器潜伏

* **行为序列与强迫交互**：
  1. macOS 首阶段加载器将系统架构、macOS 版本与硬件 UUID 写入 HTTP `User-Agent`，向 `config.json` 或 `UpdateInfo.dat` 拉取 JSON 配置，校验 `vernow` 硬件 UUID 白名单及 `version` 版本号。
  2. 确认命中后调用 `curl` 下载二阶段载荷并核对 MD5，随后主动清除文件扩展属性以剥离 macOS `com.apple.quarantine` 隔离标记。
  3. 载荷被移动至仿冒路径 `$HOME/Library/SafariBrowser/Safari.app/Contents/MacOS/SafariBrower`（故意漏拼字母 `s`）并通过 `execvp` 带参数 `run` 静默拉起。
  4. Windows 侧拉取 `config.json` 后落地 `Nightdoor`（或 `MgBot`），以受害者网卡 MAC 地址在攻击者 Google Drive 中建目录，借助内嵌加密 OAuth 2.0 令牌与 C2 通信，窃取系统配置、磁盘、已装软件、进程列表并支持反向 Shell 与文件增删操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **水坑精确选靶门控**：JS 脚本通过比对服务端返回的加盐 MD5 哈希（输入格式为 IPv4 前三段拼接盐值 `1qaz0okm!@#`）与内置 74 个哈希数组实现服务端/客户端联合地理围栏，并利用 `http://localhost:63403/?callback=handleCallback` 检测已感染主机实现去重。
* **macOS 签名时效窗口与隔离属性绕过**：
  * 签名主体为 `Apple Development: ya ni yang (2289F6V4BN)`（未公证、非标准分发证书类型，签发于 2024-01-04，ZIP 与二进制时间戳为 2024-01-07，2024-01-25 经 ESET 通报苹果后当日吊销）。
  * JSON 配置 `mac` 字段包含 `url`、`md5`、`vernow`（硬件 UUID 白名单列表）与 `version`（持久化于应用 `user defaults`，防止降级或重复下载）；二阶段二进制落地后清除扩展属性以消除 `com.apple.quarantine` 拦截，并伪装驻留于 `$HOME/Library/SafariBrowser/Safari.app/Contents/MacOS/SafariBrower`。
* **Windows 侧载与云盘隐蔽信道**：
  * 利用合法组件（如 `MonlamUpdate.exe`）侧载 `memmgrset.dll` / `RPHost.dll`，并在 `Nightdoor`（`NetMM`）中内置加密 Google API OAuth 2.0 令牌，将协议结构编码为文件名（如 `1_2_<pbuf_header>_<size>_0_<type>_<cmd_id>_0_00-00-00-00-00-00`）与文件内容进行双向命令交互。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Evasive Panda Leverages Monlam Festival Watering Hole Fake Chrome 'Aw, Snap!' Prompt & Signed macOS Downloader - ESET Research](https://www.welivesecurity.com/en/eset-research/evasive-panda-leverages-monlam-festival-target-tibetans)
