# [APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS

* **攻击类型**：国家级 APT 定向鱼叉钓鱼与 macOS 多阶段恶意应用投递（伪装加密货币研报 PDF 的有效签名 `.app` 投放器 + 真实 Google Drive PDF 掩护 + `~/.zshenv` Shell 启动配置隐蔽持久化 + `growth` / RustBucket 远控后门）
* **活跃时间与地区**：关联前序行动始于 2023 年 4 月（RustBucket 第一代）、5 月、7 月及 11 月（KandyKorn）；本案“Hidden Risk”行动最早可追溯至 2024 年 7 月，2024 年 10 月观测到在野定向投递（恶意应用签名公证于 2024 年 10 月 19 日），2024 年 11 月由 SentinelLABS 首次披露（2025 年 4 月 11 日更新） · 针对全球加密货币、DeFi、ETF 及加密投资/风投机构（仿冒对象涵盖 Delphi Digital、Solana Labs、Douro Labs、bitsCrunch、Caladan、Maelstrom Fund、Selini Capital、Flori Ventures、ARK Invest、Long Journey Ventures 等；发件域 `kalpadvisory[.]com` 亦曾在印度股市社群中被投诉垃圾营销） · 原始报告未披露具体受害机构数量及涉案资金规模
* **涉事软件与样本**：
  * **伪装诱饵应用**：`Hidden Risk Behind New Surge of Bitcoin Price.app`（Universal Mach-O，Bundle ID `Education.LessonOne`，内部可执行文件 `LessonOne`；SHA-1：`3f17c5a7d1e7fd138163d8039e614b8a967a56cb`），另有变体主题诱饵 `"Altcoin Season 2.0-The Hidden Gems to Watch"` 与 `"New Era for Stablecoins and DeFi, CeFi"`；掩护用真 PDF 抄袭自得克萨斯大学学者发表于 IJSRA 的论文 `Bitcoin ETF: Opportunities and risk`（`IJSRA-2024-1296.pdf`）
  * **滥用签名证书与 Team ID**：`Developer ID Application: Avantis Regtech Private Limited (2S8XHJ7948)`（2024 年 10 月 19 日签名并经 Apple 公证，现已被吊销）
  * **Stage 2 后门（`growth`）**：未签名 C++ x86-64 Mach-O（约 5.1 MB / 实测 `5,337,372` 字节；SHA-1：`7e07765bf8ee2d0b2233039623016d6dfb610a6d`；SHA-256：`bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053`）
  * **同族关联在野实样（本地已落盘）**：
    * `HiddenRisk` 实样 `growth`（SHA-256：`bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053`）
    * `BlueNoroff` 综合套件内层载荷 `baseapp-icloud`（Universal Fat Mach-O，`165,616` 字节，SHA-256：`2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d`；同归档 `BlueNoroff.zip` 含 `airmond`、`cloudkit`、`zoom-sdk-support-applescript`、`telegram2`、`keyboardd` 等 12 个成员）
    * `RustBucket` 关联实样 `Internal PDF Viewer`（Universal Fat Mach-O，`215,488` 字节，SHA-256：`e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c`；外层 Stage 1 含 `applet` 与编译态 `main.scpt`，`CodeDirectory signing_id` 为 `com.apple.pdfViewer`）
  * **钓鱼、投递与 C2 基础设施**：发件域名 `kalpadvisory[.]com`（滥用 Brevo 邮件营销服务并配置 DKIM/DMARC TXT 记录以通过反垃圾校验）；诱饵投放域名 `delphidigital[.]org`（动态切换良性 PDF 与 `.app` 投放包）；二阶段及 C2 域名 `matuaner[.]com`（如 `matuaner[.]com/kgtjixwidu`），关联 IP `45.61.135[.]105`、`172.86.108[.]47` 等；注册商集中于 NameCheap，VPS 托管使用 Quickpacket、Routerhosting、Hostwinds
  * **关键机制与权限**：macOS `NSAppTransportSecurity`（`NSExceptionAllowsInsecureHTTPLoads = true` 放行明文 HTTP 下载）、`~/.zshenv` 全局 Shell 启动注入、`/tmp/.zsh_init_success` 单实例互斥标记、`com.apple.security.get-task-allow`、`com.apple.security.app-sandbox`、`_CFUserNotificationDisplayAlert` 原生弹窗接口、`NSAppleEventsUsageDescription` 跨应用控制权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装加密研究邮件投递与热点新闻诱饵引流

* **行为序列与强迫交互**：
  1. 攻击者（朝鲜 BlueNoroff / APT38）放弃此前在社交媒体上长期“养号套近乎（social media grooming）”的复杂话术，改用批量定向鱼叉邮件向加密货币、DeFi 及加密资产管理企业高管投递热点行情/研报邮件。
  2. 发件人使用 `kalpadvisory[.]com` 域名，并利用 Brevo 邮件营销自动化平台完成域名所有权验证及 DKIM/DMARC DNS TXT 记录配置，以此绕过企业邮件网关的垃圾邮件与钓鱼过滤。
  3. 邮件劫持无关行业真实人物的姓名作为发件人，谎称正在转发某知名加密货币社交媒体意见领袖（influencer）的内部观点，并在正文中嵌入伪装成 PDF 文档阅读入口的 `'open'` 链接（实际指向攻击者控制的仿冒域名 `delphidigital[.]org`）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与诱饵 PDF 标题】**
> * `"Hidden Risk Behind New Surge of Bitcoin Price"`（比特币价格新一轮飙升背后的隐藏风险）
> * `"Altcoin Season 2.0-The Hidden Gems to Watch"`（山寨币季 2.0——值得关注的隐藏潜力币）
> * `"New Era for Stablecoins and DeFi, CeFi"`（稳定币与 DeFi、CeFi 的新时代）
>
> **【邮件伪造转述话术（原文转述）】**
> * 邮件盗用不相关行业真实人员的姓名作发件人，声称正在转发一名知名加密货币社交媒体意见领袖（crypto social media influencer）的消息，诱导收件人点击名为 `open` 的链接查看加密市场研究报告。

#### 阶段 2：动态链接切换与“有效公证签名+假 PDF 图标”侧载诱导

* **行为序列与强迫交互**：
  1. 诱饵链接 `delphidigital[.]org` 具备“调包（Bait and Switch）”机制：平时或面对检测探测时返回修改过标题的良性比特币 ETF 论文（抄袭自 IJSRA 托管的得克萨斯大学学者真论文 *Bitcoin ETF: Opportunities and risk*），在特定窗口期则切换下发恶意 macOS 应用压缩包 `Hidden Risk Behind New Surge of Bitcoin Price.app`。
  2. 该 `.app` 应用包使用 PDF 文档风格图标伪装成研究报告，并持有被盗或空壳企业注册的有效 Apple 开发者证书 `Avantis Regtech Private Limited (2S8XHJ7948)` 完成签名与 Apple 公证（Notarization，2024 年 10 月 19 日），从而直接绕过 macOS Gatekeeper 拦截，诱导受害者毫无戒心地双击打开。
  3. 在同族 RustBucket 变体中，攻击者进一步采用“专用阅读器”话术：当受害者无法直接用系统 Preview 打开特制文档时，诱导其运行内嵌 AppleScript 的 `Internal PDF Viewer.app`，并在系统弹框时授权跨应用控制权（AppleEvents）。
* **真实诱骗原话 / 界面文案**：

> **【伪装文件与阅读器应用名称】**
> * `Hidden Risk Behind New Surge of Bitcoin Price.app`（伪装为 PDF 文档图标的可执行应用包）
> * `Internal PDF Viewer`（同族 RustBucket 第一阶段诱饵应用显示名称）
>
> **【RustBucket 关联实样 AppleEvents 权限弹窗文案（Info.plist 实测）】**
> * `"This script needs to control other applications to run."`（此脚本需要控制其他应用程序才能运行。）

#### 阶段 3：真 PDF 前台掩护与无安全传输限制的后台载荷拉取

* **行为序列与强迫交互**：
  1. 目标双击 `Hidden Risk Behind New Surge of Bitcoin Price.app` 后，Stage 1 Swift 程序（`LessonOne`）立即从合法 Google Drive 分享链接下载真正的“Hidden Risk”研究报告 PDF（即篡改封面的 IJSRA 论文），写入临时目录后调用 `NSFileManager` 的 `moveItemAtURL:toURL:error:` 移至 `/Users/Shared` 并调用系统默认阅读器（Preview）在前台打开展示，制造“文档已正常打开”的假象以消除受害者怀疑。
  2. 与此同时，Stage 1 在后台通过硬编码 URL 从 `matuaner[.]com` 下载第二阶段恶意可执行文件 `growth`。由于 macOS App Transport Security（ATS）默认禁止明文 HTTP 下载，恶意应用的 `Info.plist` 专门为 `matuaner[.]com` 配置了 `NSExceptionAllowsInsecureHTTPLoads = true` 例外规则以放行非加密传输。
  3. 落地后，Stage 1 执行仅包含 x86-64 架构的 C++ 后门 `growth`（在 Intel Mac 上原生运行，在 Apple Silicon Mac 上借助 Rosetta 2 转译运行）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增文字话术（前台直接展示真实比特币 ETF 学术论文 PDF 作为视觉掩护）。

#### 阶段 4：`~/.zshenv` 隐蔽持久化植入与 C2 远控收割

* **行为序列与强迫交互**：
  1. `growth` 启动后首先调用 `sym.install_char__char_` 函数，在用户主目录写入隐藏文件 `~/.zshenv`。由于 `~/.zshenv` 在每一次 Zsh 会话（包括交互式、非交互式、非登录 Shell 及脚本调用）启动且先于其他 Zsh 启动文件自动加载，且不会触发 macOS 13 Ventura 引入的后台登录项（LaunchAgents / LaunchDaemons）系统通知弹窗，攻击者得以在不惊动用户的前提下实现高隐蔽持久化。
  2. 恶意 `~/.zshenv` 启动前检查 `/tmp/.zsh_init_success` 零字节互斥标记文件；若不存在，则拉起 `growth` 后门进程并创建该标记文件防止重复启动。
  3. 后门随即执行 `sw_vers ProductVersion`、`sysctl hw.model`、`sysctl kern.boottime` 与 `ps aux` 采集主机指纹和进程列表，生成 16 位随机 UUID，使用伪装 User-Agent（`mozilla/4.0 (compatible; msie 8.0; windows nt 5.1; trident/4.0)` 及将 `curl` 替换为数字 1 的 `cur1-agent`）通过 `libcurl` 向 C2 发送包含 `"ci"` 标识的 HTTP POST 心跳。
  4. `ProcessRequest` 解析响应首字节：若为 `0x30`（字符 `'0'`），则调用 `SaveAndExec` 按 `0#\0:command` 格式解析指令，在 `/Users/Shared/.XXXXXX` 写入 6 位随机名隐藏文件，执行 `chmod 0x777` 赋权并通过 `popen` 执行（通常用于下发进一步窃取加密钱包、浏览器凭据及实施键盘/截屏监听的模块），随后每 60 秒轮询一次；若为 `0x31`（字符 `'1'`），则回报 `-1` 并退出。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案（同族 `BlueNoroff` / `HiddenRisk` 二进制均导入 `_CFUserNotificationDisplayAlert` 原生弹窗 API，具备在后台按需弹出系统风格对话框的能力）。

---

### 真实样本静态逆向与代码对抗特征

* **Stage 1 `Info.plist` 与签名配置（SentinelOne 披露）**：
  * `CFBundleIdentifier`：`Education.LessonOne`；最低兼容 macOS 12 Monterey，编译环境为 macOS 14.2 Sonoma。
  * 为绕过 macOS ATS 对 HTTP C2 域名的拦截，在 `Info.plist` 中显式配置例外字典：
    ```xml
    <key>NSAppTransportSecurity</key>
    <dict>
        <key>NSExceptionDomains</key>
        <dict>
            <key>matuaner.com</key>
            <dict>
                <key>NSExceptionAllowsInsecureHTTPLoads</key>
                <true/>
            </dict>
        </dict>
    </dict>
    ```
* **Stage 2 `growth` 核心反编译函数与 C2 协议（SentinelOne 逆向 + 本地样本 `bd2aa5805b76...` 实测符号）**：
  * 关键内部函数：`sym.install_char__char_`（安装 `~/.zshenv` 持久化与 `/tmp/.zsh_init_success` 检测）、`DoPost`（基于 `libcurl` 发送 POST 请求）、`ProcessRequest`（判断响应首字节 `0x30`/`0x31` 分支并回传 `"cs"` + UUID + 状态码 `0`/`-1`）、`SaveAndExec`（查找 `'#'` 与 `':'` 偏移量，解析 `0#\0:command`）。
  * 命令落地执行逻辑：向 `/Users/Shared/.%s`（6 位随机名隐藏文件）写入命令，调用 `chmod 0x777` 后经 `popen()` 执行。
  * 本地样本 `growth`（`5,337,372` 字节，Mach-O 64-bit x86_64，无外部明文 URL）实测导入符号表证实具备核心通信与执行原语：`_CFUserNotificationDisplayAlert`、`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_posix_spawn`、`_popen`、`_dlopen`、`_sysctlbyname`。
* **同族关联样本静态实证（本地落盘 Mach-O 核验）**：
  * **`baseapp-icloud`（`2e30c9e3f032...`，`165,616` 字节 Universal Fat Mach-O）**：Ad-Hoc 临时签名（`signing_id=base-5555494494eb18274d9b3c6692a6f3dbb621af1e`），Entitlements 携带 `com.apple.application-identifier` 与 `com.apple.security.get-task-allow`；基于 Swift 运行时，链接 `libswiftXPC`、`libswiftIOKit`、`libswiftDispatch`，包含 Objective-C 方法 `scheduledTimerWithTimeInterval:repeats:block:` 用于定时延迟触发。
  * **`Internal PDF Viewer`（`e74e8cdf887a...`，`215,488` 字节 Universal Fat Mach-O）**：`CodeDirectory signing_id` 伪装为系统组件 `com.apple.pdfViewer`（Ad-Hoc 签名），Entitlements 携带 `com.apple.security.app-sandbox` 与 `com.apple.security.get-task-allow`；符号表导入 `_CFUserNotificationDisplayAlert`（系统级弹窗）与 `_OBJC_CLASS_$_NSTask`（拉起子进程/脚本），配套外层 Stage 1 `Contents/MacOS/applet` 与编译态 AppleScript `Contents/Resources/Scripts/main.scpt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SentinelOne Labs: BlueNoroff Hidden Risk Targets Macs With Fake Crypto News](https://www.sentinelone.com/labs/bluenoroff-hidden-risk-threat-actor-targets-macs-with-fake-crypto-news-and-novel-persistence)
* **真实下载样本**：
  * **HiddenRisk `growth`（Stage 2 x86-64 Mach-O）**：[VirusTotal 分析页面](https://www.virustotal.com/gui/file/bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053/detection) | SHA-256：`bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/HiddenRisk-BlueNoroff_bd2aa5805b76_HiddenRisk.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/HiddenRisk-BlueNoroff_bd2aa5805b76f272.bin`
  * **BlueNoroff 套件组件 `baseapp-icloud`（Universal Fat Mach-O）**：SHA-256：`2e30c9e3f0324011eb983eef31d82a1ca2d47bbd13a6d32d9e11cb89392af23d` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/BlueNoroff_2e30c9e3f032_BlueNoroff.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/BlueNoroff_2e30c9e3f0324011.bin`
  * **RustBucket 关联实样 `Internal PDF Viewer`（Universal Fat Mach-O）**：SHA-256：`e74e8cdf887ae2de25590c55cb52dad66f0135ad4a1df224155f772554ea970c` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/RustBucket_e74e8cdf887a_RustBucket.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/RustBucket_e74e8cdf887ae2de.bin`
