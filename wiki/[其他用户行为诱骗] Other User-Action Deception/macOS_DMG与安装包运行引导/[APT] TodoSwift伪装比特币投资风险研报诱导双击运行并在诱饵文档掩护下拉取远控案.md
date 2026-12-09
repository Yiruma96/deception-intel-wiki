# [APT] TodoSwift伪装比特币投资风险研报诱导双击运行并在诱饵文档掩护下拉取远控案

* **攻击类型**：高危权限诱导 · 假冒行业研究报告（伪装文档图标的 Apple 公证签名 macOS Swift 应用“诱饵替换”投递远控木马）
* **活跃时间与地区**：2024 年 7 月至 2024 年 10 月（Kandji 于 2024-07-24 在 VirusTotal 捕获 `TodoTasks` 样本、编译/签名时间戳为 2024-07-17；SentinelLABS 于 2024-10 捕获 `Hidden Risk` 变体，活动最早可追溯至 2024-07）；面向全球加密资产、DeFi、ETF 及 Web3 机构从业者
* **涉事软件与样本**：
  * **攻击组织**：BlueNoroff（朝鲜 DPRK 背景 APT，关联 RustBucket、KandyKorn、RustDoor/ThiefBucket 活动簇；Kandji 命名其投递器为 `TodoSwift`，SentinelLABS 命名该行动为 `Hidden Risk`）
  * **伪装应用与诱饵文件**：
    * `Risk factors for Bitcoin's price decline are emerging(2024).app/Contents/MacOS/TodoTasks`（Bundle ID：`MasaMatsu.TodoTasks`；Apple Team ID：`TL684RWA2X`，签发主体：`Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)`；诱饵 PDF：`/tmp/GoogleMsgStatus.pdf`，标题 `"Bitcoin Price Prediction Using Machine Learning"`，SHA-256：`e09d2277a19dddd751edb164bde064682a6acc41a7ee178a2dacd4f9ac357fc7`）
    * `Hidden Risk Behind New Surge of Bitcoin Price.app`（Bundle ID：`Education.LessonOne`，内部 Mach-O 可执行文件名：`LessonOne`，Universal arm64/x86-64；2024-10-19 公证签名：`Avantis Regtech Private Limited (2S8XHJ7948)`，后被 Apple 吊销；诱饵 PDF 盗用 IJSRA 真实学术论文 `"Bitcoin ETF: Opportunities and risk"`）
  * **恶意载荷与持久化载体**：二阶段 x86-64 Mach-O C++ 后门 `growth`（约 5.1 MB，未签名）与 `/tmp/NetMsgStatus`；异常环境变量持久化文件 `~/.zshenv` 及互斥标记 `/tmp/.zsh_init_success`
  * **C2、钓鱼与分发基础设施**：发件域名 `kalpadvisory[.]com`（曾滥用 Brevo 等邮件营销工具通过 DKIM/DMARC 认证绕过过滤）、载荷分发域名 `delphidigital[.]org`、`buy2x[.]com`、`matuaner[.]com`、Google Drive 共享链接 `drive[.]usercontent.google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo`；关联 IP 包括 `45.61.135[.]105`、`172.86.108[.]47` 等
  * **样本哈希**：
    * `TodoTasks` Dropper SHA-256：`f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93`、关联样本 `9623c98f7338d56b07b35cd379e31e685e32a9c5317d7bc4af5276916cef4ed3`、`9b839e9169babff1d14468d9f8497c165931dc65d5ff1f4b547925ff924c43fe`、`c52e3e73d7870bf8edc1b9ae52b26c08ef2466f948ef3446b2c865fd53d859dd`
    * `Hidden Risk` Dropper SHA-1：`3f17c5a7d1e7fd138163d8039e614b8a967a56cb`（Universal App）、`05c178891ca1e65af53bbcfdbec573da3f74d176`（arm64）、`baf4da6b89b7d7cbf24c9deef5984ef9dfd52e6a`（Universal Mach-O）、`e5d97afa5f1501b3d5ec1a471dc8a3b8e2a84fdb`（x86-64）
    * 二阶段后门 `growth`：SHA-1 `7e07765bf8ee2d0b2233039623016d6dfb610a6d` / SHA-256 `bd2aa5805b76f272b43a595b3d73e29d0fc4647e15e87950b8f904ea26dcf053`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒名行业转发钓鱼邮件投递研报链接

* **行为序列与强迫交互**：
  1. 攻击者通过 `kalpadvisory[.]com` 等域名发送钓鱼邮件，冒用无关行业真实人物姓名作为发件人，并伪称转发知名加密货币社交意见领袖的内部研报消息。
  2. 邮件以比特币价格异动、山寨币季节与稳定币趋势等热点话题作为诱饵，在正文放置 `'open'` 下载链接，实际指向 `delphidigital[.]org` 等仿冒加密机构域名。
  3. 该链接在未命中目标或探测阶段返回正常 PDF，而在特定投放窗口切换为分发伪装成 PDF 文档图标的 macOS `.app` 应用程序压缩包/安装包。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件及诱饵研报标题文案】**
> * `"Hidden Risk Behind New Surge of Bitcoin Price"`（比特币价格新一轮飙升背后的潜在风险）
> * `"Altcoin Season 2.0-The Hidden Gems to Watch"`（山寨币季 2.0——值得关注的潜力标的）
> * `"New Era for Stablecoins and DeFi, CeFi"`（稳定币与 DeFi、CeFi 的新时代）
> * `"Risk factors for Bitcoin's price decline are emerging(2024)"`（比特币价格下跌的风险因素正在显现（2024））

#### 阶段 2：借 Apple 公证签名绕过 Gatekeeper 诱导双击打开“文档”

* **行为序列与强迫交互**：
  1. 受害者下载并解压后，在 Finder 中看到一个伪装为 PDF 文档图标、以研报标题命名的 `.app` 应用（如 `Hidden Risk Behind New Surge of Bitcoin Price.app` 或 `Risk factors for Bitcoin's price decline are emerging(2024).app`）。
  2. 由于应用携带有效的 Apple Developer ID 签名并通过苹果官方公证（Notarization），macOS Gatekeeper 不触发“无法验证开发者/恶意软件”拦截，仅在首次打开时弹出常规“从互联网下载的应用程序”确认框，受害者误以为打开普通分析文档而点击确认放行。
* **真实诱骗原话 / 界面文案**：原文未披露 macOS 首次打开提示框以外的自定义界面文案。

#### 阶段 3：前台异步拉取并展示真实 PDF 研报作为掩护

* **行为序列与强迫交互**：
  1. 受害者双击运行 Swift GUI 投递器后，应用主文档入口（`TodoTasks` 中的 `makeWindowControllers` 或 `Hidden Risk` 主程序）立即从 Google Drive 共享链接拉取真实学术 PDF（例如写入 `/tmp/GoogleMsgStatus.pdf` 或先存临时文件再经 `NSFileManager` `moveItemAtURL:toURL:error` 移至 `/Users/Shared`）。
  2. 随后通过 `NSWorkspace.sharedWorkspace.openURL:` 调用 macOS 默认 PDF 阅读器（通常为 Preview 预览）打开真实加密行业研究报告，稳住受害者视线。
* **真实诱骗原话 / 界面文案**：

> **【前台掩护展示的真实诱饵 PDF 标题】**
> * `"Bitcoin Price Prediction Using Machine Learning"`（基于机器学习的比特币价格预测，TodoSwift 样本展示文件）
> * `"Bitcoin ETF: Opportunities and risk"`（比特币 ETF：机遇与风险，Hidden Risk 样本盗用的公开论文）

#### 阶段 4：后台静默拉取无签名二阶段载荷并利用 `~/.zshenv` 无通知驻留

* **行为序列与强迫交互**：
  1. 在受害者阅读前台 PDF 研报的同时，一阶段应用在后台发起 HTTP 请求（`Hidden Risk` 在 `Info.plist` 中配置 `NSAppTransportSecurity` 允许明文 HTTP 访问 `matuaner[.]com`；`TodoSwift` 调用 `/usr/bin/curl` 向 `buy2x[.]com` 发送 `-d "pw"` POST 请求）将无签名二阶段 Mach-O 二进制下载至本地（如 `/tmp/NetMsgStatus` 或 `growth`）。
  2. 一阶段程序调用 `/bin/chmod` 赋予可执行权限后直接拉起二阶段二进制（并将 C2 URL 作为启动参数传入）。
  3. 二阶段 `growth` 后门首先通过 `sym.install_char__char_` 向用户主目录写入恶意 `~/.zshenv` 实现持久化——由于 macOS 13 Ventura 及后续版本仅对 LaunchAgents/LaunchDaemons 等背景登录项触发系统通知，而 `~/.zshenv` 在任意交互或非交互 Zsh 会话及脚本启动时均会优先加载且不触发系统告警，实现静默驻留。
  4. 随后后门采集主机环境与进程列表，每 60 秒轮询 C2 并在 `/Users/Shared/.XXXXXX` 落地执行远程下发脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（全程后台静默运行）。

---

### 真实样本静态逆向与代码对抗特征

* **Swift/NSDocument“诱饵替换”投递结构（TodoSwift）**：
  * 入口方法 `-[_TtC9TodoTasks8Document makeWindowControllers]` 调用 URL 组装与命令调度例程，先将 Google Drive 链接与 `/tmp/GoogleMsgStatus.pdf` 传入 `NSTask`（调用 `/usr/bin/curl -o ... -s`），成功后调用 `NSWorkspace.sharedWorkspace.openURL:` 渲染 PDF。
  * 随后复用同一 `NSTask` 包装函数向 `buy2x[.]com` 发起带固定 POST 体 `"pw"` 及伪造浏览器 `User-Agent` 的请求，下载二阶段至 `/tmp/NetMsgStatus`，再通过 `NSTask` 调用 `/bin/chmod 777` 提权并用 `NSTask` 将 C2 URL 作为命令行参数启动二阶段载荷。
* **ATS 明文放行与二阶段远控逻辑（Hidden Risk / `growth`）**：
  * 一阶段 `Info.plist` 显式设置 `NSAppTransportSecurity` -> `NSExceptionAllowsInsecureHTTPLoads = true`，专门放行硬编码 C2 域名 `matuaner[.]com` 的明文 HTTP 下载。
  * 二阶段 C++ Mach-O `growth`（仅支持 x86-64，在 Apple Silicon 上需 Rosetta 2 运行）采集 `sw_vers ProductVersion`、`sysctl hw.model`、`sysctl kern.boottime`、`ps aux` 与 16 位随机 UUID，通过 `libcurl`（函数 `DoPost`，保留了 BlueNoroff 特征性的 `cur1-agent` 等伪装 UA）上报，由 `ProcessRequest` 根据首字节 `0x31`（退出）或 `0x30`（执行）分支调度，并经 `SaveAndExec` 解析 `0#\0:<cmd>` 格式载荷写入 `/Users/Shared/.%s` 赋予执行权限后运行。
  * 持久化逻辑检查 `/tmp/.zsh_init_success` 标记文件；若不存在则由 `~/.zshenv` 触发 `growth` 主程序并创建标记，以此规避 macOS Ventura+ 登录项弹窗告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlueNoroff Hidden Risk | Threat Actor Targets Macs with Fake Crypto News and Novel Persistence - SentinelOne](https://www.sentinelone.com/labs/bluenoroff-hidden-risk-threat-actor-targets-macs-with-fake-crypto-news-and-novel-persistence)
  * [TodoSwift Disguises Malware Download Behind Bitcoin PDF - Kandji](https://www.kandji.io/blog/todoswift-disguises-malware-download-behind-bitcoin-pdf)
