# [事件] 微软安全团队剖析macOS隐匿门控（Cloaked Gates）诱骗演进与MacSync行为检测枢轴：终端链、与tmp与sync暂存与钥匙串拷贝全链案

* **攻击类型**：社会工程命令执行（ClickFix 隐匿门控）与信息窃取（macOS 原生工具链滥用 × 凭据收割 × 分块外传）
* **活跃时间与地区**：2026 年 5 月（早期域名与 C2 快速轮换被公开追踪）→ 2026 年 8 月 5 日（Microsoft Threat Intelligence 披露隐匿门控演进）→ 2026 年 8 月 18 日（Microsoft Defender Experts 披露 `MacSync Stealer` 行为检测枢轴） · 全球 macOS 用户 · 追踪窗口内确认超过 250 个词典生成式 ClickFix 前端门控域名，并通过行为关联锁定超过 30 个快速轮换的 `MacSync` 后端基础设施域名
* **涉事软件与样本**：
  * **恶意家族**：`MacSync Stealer`、`Atomic Stealer (AMOS)`
  * **伪装载体与诱饵**：仿冒 GitHub 风格的伪造「Download for macOS」下载页（附伪造「Verified Publisher」徽章）、伪造验证/软件更新/CAPTCHA 引导；对非目标访客返回假冒「Urban VPN Proxy」浏览器扩展落地页或无关物流货运公司诱饵页
  * **代表性域名与交互特征**：前端词典命名集群（超 250 个，如 `apricotfilepoint[.]com`、`applefilevault[.]com`、`filecopperbasket[.]sbs`、`lemonfilewave[.]com`、`syncdatavault[.]com`）；后端轮换域名集群（超 30 个，如 `aihealthring[.]com`、`plethorawallet[.]com`、`secueragent[.]com`）；跨域名复用路径 `/curl/`、`/dynamic?txd=`、`/gate?buildtxd=`（含 `api-key` 请求头及 `upload_id` / `chunk_index` / `total_chunks` 分块参数）
  * **受滥用系统工具与暂存路径**：`Terminal` / `zsh`、`curl`、`base64`、`gunzip`、`osascript`、`killall`；临时暂存路径 `/tmp/sync*`、压缩归档 `/tmp/osalogging.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：词典域引流与服务端隐匿门控（Cloaked Gates）目标筛选

* **行为序列与强迫交互**：
  1. 早期该战役直接在 HTML 源码中公开展示恶意终端命令，易被静态爬虫捕获；随后同一基础设施演进为流量分发系统（TDS）式「隐匿门控」，初始仅下发约 2.5 KB 的轻量级浏览器指纹探测脚本。
  2. 脚本在无用户交互情况下采集 `navigator`、`screen`、`window`、`document`、`location` 与 `console` 属性，结合 WebGL 图形硬件特征、时区偏移、iframe 嵌套及触控事件检测区分真实 Apple 硬件与虚拟机/沙箱，并辅以控制台序列化与原型篡改探针识别分析环境。
  3. 仅当服务端判定访客为真实 macOS 桌面浏览器时，才动态返回伪造的 ClickFix 诱骗页；安全爬虫、Windows 浏览器或沙箱仅收到空白页或假冒「Urban VPN Proxy」扩展/物流企业等良性诱饵页。
* **真实诱骗原话 / 界面文案**：

> **【门控放行后伪造下载页文案（GitHub 仿冒主题）】**
> * `"Download for macOS"`（下载 macOS 版）
> * `"Verified Publisher"`（已验证发布者）
> * `"complete your download in Terminal"`（在终端中完成您的下载）
>
> **【非目标访客分流诱饵页标识】**
> * `"Urban VPN Proxy"`（针对非 macOS 访客展示的仿冒浏览器扩展落地页）
>
> **【原文转述话术】**
> * 诱骗页常伪装为软件下载收尾步骤、版本更新、下载故障修复或人机验证（CAPTCHA），引导用户点击一键复制按钮并将混淆命令粘贴至 Terminal 执行。

#### 阶段 2：诱导终端粘贴执行与原生工具链无文件解码

* **行为序列与强迫交互**：
  1. 受害者在伪造「已验证发布者」下载引导下，主动打开 `Terminal`（`zsh` 交互会话）并粘贴运行一键复制的命令。
  2. 由于执行起点为用户手动发起的终端会话而非传统 `.dmg` / 应用安装包，该流程规避了 macOS 常规下载应用的隔离属性（Quarantine）、代码签名校验与公证审查路径。
  3. 交互式终端调用 `curl` 从 `/curl/` 路径拉取远程载荷，并串联原生 `base64`、`gunzip` 等系统工具在本地解码展开，随后转入多阶段脚本执行或投递 `MacSync` / `AMOS` 窃密器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：AppleScript 桥接驱动与多源高敏凭据收割

* **行为序列与强迫交互**：
  1. 载荷通过 `osascript` 调用 AppleScript 桥接执行底层 Unix 命令（串联 `sh`、`cp`、`rm`、`curl`、`mkdir`、`killall` 等原生工具），完成环境侦察、主机用户信息枚举与进程清点，并定向排查 `Ledger`、`Trezor` 等加密货币钱包应用本地痕迹。
  2. 窃密模块继而访问并提取高价值本地凭据：包括 macOS Keychain 钥匙串数据、主流浏览器（Chrome、Brave、Edge、Opera、Vivaldi、Arc、Chromium 及 Safari）的 Safe Storage 密钥、登录库、Cookie、会话与扩展存储、Apple Notes、SSH 密钥、AWS 与 Kubernetes 配置，以及 `Downloads`、`Documents`、`Desktop` 目录中的敏感文档和钱包密钥文件（PDF、DOCX、TXT、KEY、PEM、KDBX、OVPN、WALLET、SEED 等）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：MacSync Stealer 六阶段端到端攻击链全景图，涵盖终端执行、AppleScript 驱动、数据收集、压缩分块、轮换外传与痕迹清理](../../../../assets/report_screenshots/p1_perm/www-microsoft-com-9a7ce55ba1_1410e77a.png)

#### 阶段 4：`/tmp/sync*` 分块打包、轮换域名外传与现场抹痕

* **行为序列与强迫交互**：
  1. 窃取到的全部敏感数据被集中暂存于 `/tmp/sync*` 临时路径下，并压缩归档为 `/tmp/osalogging.zip`，随后切分为多个数据块。
  2. 恶意程序调用原生 `curl` 通过 HTTP `PUT` 二进制流方式，携带固定风格的 macOS `User-Agent`、`api-key` 请求头以及 `upload_id`、`chunk_index`、`total_chunks` 参数，将数据分块外传至快速轮换基础设施的 `/gate?buildtxd=` 端点。
  3. 上传结束后，恶意程序主动删除临时压缩包、`/tmp/sync*` 暂存目录及锁文件等落地痕迹以干扰事后取证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反分析门控与命名特征**：前端集群大规模采用含 `file` 词根的词典组合域名，以约 2.5 KB 客户端指纹脚本配合 `mode: "php"` 参数静默回传设备画像；其中控制台 `toString()` 计数探针与借 `canPlayType("video/mp4")` 触发的 `Array.prototype.includes` 原型完整性校验专门用于拦截开发者工具与自动化分析框架。
* **脱离域名的持久化行为枢轴**：尽管 `MacSync` 在公开曝光后快速轮换 C2 域名并每轮更换构建令牌，但其端点执行链与网络请求形态保持高度稳定——包括交互式 `zsh` 启动 `curl` 访问 `/curl/`、经 `base64`/`gunzip` 解码后转交 `osascript`、访问钥匙串与多浏览器凭据库、归档至 `/tmp/sync*` 与 `/tmp/osalogging.zip`、通过 `/dynamic?txd=` 与 `/gate?buildtxd=` 分块 `PUT` 外传，以及上传后立即清理暂存目录。
* **平台与端侧防御要点**：macOS 26.4 及以上版本已引入终端高危粘贴拦截与 `XProtect` 脚本校验机制，可直接阻断典型 ClickFix 粘贴投毒；企业端侧防御应重点关联网页浏览后紧随发生的异常终端会话、`osascript` 异常衍生链、钥匙串/浏览器凭据库非授权读取以及携带分块上传参数的异常 `curl PUT` 外联行为，而非仅依赖静态域名封禁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hunting MacSync Stealer Infrastructure Through Behavioral Pivots (osascript, Keychain Copy & /tmp/sync* PUT /gate) - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/18/hunting-macsync-stealer-infrastructure-through-behavioral-pivots)
  * [From Open Lures to Cloaked Gates: How a macOS ClickFix Campaign Learned to Hide - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/05/macos-clickfix-campaign-learned-hide)
