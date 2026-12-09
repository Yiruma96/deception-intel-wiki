# [事件] Apple 2026-10收紧macOS完全磁盘访问（FDA）与自主AI代理“楼管难题”剖析：FDA一键旁路多项TCC隔离与跨应用信任边界风险

* **攻击类型**：macOS 高危权限诱导（完全磁盘访问 Full Disk Access 过度授权、自主 AI 桌面代理“楼管难题”与间接提示词注入/跨组件信任边界越权）
* **活跃时间与地区**：2026-10（Apple 于 2026-10-02 发布开发者新闻公告《Updates to Full Disk Access in macOS》，Gblock 于 2026-10-07 发布深度技术剖析；文中另引述 2024 年 Apple 开发者论坛关于终端责任代码继承的说明、2024 年 macOS Sequoia 测试期录屏确认机制先例及 2026 年 9 月 EFF 对 iOS 27 Siri 读取应用内容权限的警示） · 全球 macOS 桌面生态 · 涉及权限覆盖 Mail、Messages、Safari、Home、Time Machine 备份及系统管理文件；Apple 官方公告不足 200 词且未限定或封禁特定应用类别，受影响面涵盖所有运行常驻 AI 桌面代理或持有 FDA 权限工具的 macOS 设备
* **涉事软件与样本**：
  * 核心系统机制与权限服务：macOS 透明、同意与控制（TCC，Transparency, Consent and Control）守护进程 `tccd`（Gblock 于 macOS 26.7.1 实测）、完全磁盘访问（Full Disk Access, FDA）底层服务标识 `kTCCServiceSystemPolicyAllFiles`（MDM 设备管理配置服务键 `SystemPolicyAllFiles`）
  * 受保护敏感数据路径：`~/Library/Mail`（含接入 Apple Mail 的 Gmail 本地下载邮件副本）、`~/Library/Messages`（信息本地数据库）、`~/Library/Safari`（Safari 浏览历史等本地数据）、Time Machine 备份及特定系统管理设置
  * 报道提及的相关 AI 代理与参照应用：Meta `Muse`（Mac 版，涉 Inc. 专栏作家 Jason Aten 投诉未经许可读取其 Messages 数据库争议；Meta 方面称该功能需要 Full Disk Access 及独立连接器）、OpenAI `Dots`、OpenAI `ChatGPT` Mac 版（Objective-See Foundation 披露并已修复的组件间信任校验漏洞）、`Terminal`（终端责任代码继承载体），以及作为常规 FDA 授权参照提及的 `Alfred`、`PopClip`、`Hazel`、`Pixelmator Pro` 与 `com.apple.mail`
  * 关联攻击向量：OWASP `LLM01:2025` 间接提示词注入（Indirect Prompt Injection）、终端子进程责任代码继承机制

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：AI 代理功能包装与跨应用权限接触

* **行为序列与强迫交互**：
  1. 桌面端常驻或自主 AI 代理以执行跨应用自动化任务需要广泛数据上下文为由，向 macOS 用户提出高权限访问诉求（Objective-See 创始人 Patrick Wardle 将其类比为掌握大楼所有房间钥匙的“楼管难题 / building manager problem”）。
  2. Apple 在 2026-10-02 公开声明中指出，部分开发者对完全磁盘访问（FDA）的使用方式可能将用户置于风险之中，在用户未充分知情与理解的情况下暴露系统内文件、邮件、信息乃至浏览历史。
  3. 除直接向用户索取权限的桌面 GUI 代理外，若用户从终端（Terminal）运行命令行形态的 AI 工具或代理，该工具亦可借助终端进程已持有的权限触达受保护数据，而无需以自身应用名称出现在系统设置权限列表中。
* **真实诱骗原话 / 界面文案**：原文未披露具体攻击者逐字诱骗话术。

#### 阶段 2：引导进入系统设置实施显式手动授权

* **行为序列与强迫交互**：
  1. 与普通弹窗式授权不同，根据 Apple《Platform Security》指南，macOS 完全磁盘访问（FDA）无法通过简单系统弹窗直接授予，必须由用户前往「系统设置 > 隐私与安全性 > 完全磁盘访问（System Settings > Privacy & Security > Full Disk Access）」显式添加并开启对应应用的切换开关。
  2. 在“AI 代理需要读取本地文件与上下文才能正常运作”的叙事下，用户主动前往系统设置面板手动开启目标应用或终端的 FDA 开关。
  3. Apple 于 2026-10-02 发布的《Updates to Full Disk Access in macOS》罕见点名自主性不断增强的 AI 代理（increasingly autonomous AI agents），指出随着 AI 代理能力与自主性提升，此类访问级别的风险将大幅增长，未来将引入额外控制措施确保仅在“非常明确的用户操作（very explicit user action）”下才可授予（意味着仅进入一次系统设置开启开关已不足以被视为足够明确）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

![阶段 2 实景（报告原图）：Gblock 报告配图展示 macOS 系统设置隐私权限开关列表开启状态](../../assets/report_screenshots/p1_perm/www-gblock-app-0ef811cbcb_6e660f9c.png)

#### 阶段 3：单点授权旁路多项 TCC 隔离与终端责任继承

* **行为序列与强迫交互**：
  1. 一旦目标应用获授 `kTCCServiceSystemPolicyAllFiles`（即完全磁盘访问权限），该权限相当于一键关闭绝大多数其他 TCC 细粒度隔离防线。
  2. 持权进程可直接读取正常情况下会向无权 Shell 返回 `Operation not permitted` 的敏感目录，包括 `~/Library/Mail`、`~/Library/Messages`、`~/Library/Safari` 与 Time Machine 备份；若用户曾在 Apple Mail 中配置 Gmail 账户，已下载至本地磁盘的 Gmail 邮件亦随之敞开，AI 代理无需 Gmail 密码也无需经过 Google OAuth 授权页面即可直接读取本地邮件文件，且 Google Account 的“已关联应用（Linked apps）”页面无法记录或展示此类本地文件读取行为。
  3. 在开发人员或高级用户场景中，若 `Terminal` 本身已获授 FDA，根据 Apple 开发者技术支持（DTS）工程师 Quinn "The Eskimo!" 2024 年在开发者论坛的说明，由用户从终端启动的命令行工具其“责任代码（responsible code）”归属于 `Terminal`，因而可在用户无感且系统设置列表不单独列示该工具名称的情况下直接继承使用 FDA 权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：提示词注入外泄、组件信任越权与连带隐私暴露

* **行为序列与强迫交互**：
  1. 与仅负责按原样拷贝数据的传统备份工具不同，AI 代理会读取文件内容并依据内容决定后续动作，使每一个可读本地文件都成为潜在的指令输入源。
  2. 结合 OWASP `LLM01:2025` 间接提示词注入（Indirect Prompt Injection）风险：由于本地 `~/Library/Mail` 目录充斥来自外部陌生发件人的邮件内容，若持有 FDA 且具备网络访问能力的 AI 代理读取了嵌入隐藏指令的恶意邮件，即可能被诱导执行指令，将本地其他邮件或敏感文件打包外传（报道指出此前已有 AI 浏览器服从邮件中隐藏指令的先例）。
  3. 同时，本机高权限 AI 客户端若存在内部信任校验漏洞，还会成为本机其他低权限恶意软件的跳板——例如 Wired 报道 Objective-See Foundation 曾发现并推动修复的 ChatGPT Mac 版组件间信任校验缺陷，本可被已驻留本机的恶意软件利用来接管应用并读取其聊天记录；此外，Apple 公告特别指出，对于通信类应用而言，开启 FDA 还会连带泄露与用户通信的其他外部人员隐私，而这些通信对端从未同意向第三方 AI 代理授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **TCC 底层服务与受限目录实测（Gblock 于 macOS 26.7.1 验证）**：
  * 完全磁盘访问对应的底层 TCC 服务字符串在 `tccd` 守护进程中表现为 `kTCCServiceSystemPolicyAllFiles`；在 MDM 设备管理配置中对应服务键为 `SystemPolicyAllFiles`（与之相对，设备管理文档另提供针对 `Desktop`、`Documents`、`Downloads` 目录的独立细粒度服务）。
  * 未获授权的 Shell 进程在 macOS 26.7.1 访问以下受保护路径时均被系统拦截并返回 `"Operation not permitted"`：
    * `~/Library/Mail`（Apple Mail 本地邮件副本，含同步的 Gmail 离线数据）
    * `~/Library/Messages`（Messages 信息数据库）
    * `~/Library/Safari`（Safari 浏览历史等数据）
* **终端审计、应用 Bundle ID 查询与权限重置命令**：
  ```bash
  # 1. 验证当前终端是否已继承或持有完全磁盘访问权限（返回列表即代表持有）
  ls ~/Library/Mail

  # 2. 查询目标应用的真实 Bundle Identifier（以 Mail 为例，输出 com.apple.mail）
  osascript -e 'id of app "Mail"'

  # 3. 精确重置单个指定应用的完全磁盘访问权限（避免遗漏 BUNDLE_ID 导致全部重置）
  tccutil reset SystemPolicyAllFiles com.example.agent
  ```
* **权限边界说明**：`tccutil reset SERVICE [BUNDLE_ID]` 语法支持按 Bundle ID 单独吊销权限；若省略 `BUNDLE_ID` 参数，则会连带重置包括合法备份工具在内的全部同类授权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Full Disk Access: Apple to Tighten It, Citing AI Agents - Gblock](https://www.gblock.app/articles/macos-full-disk-access-ai-agents-apple-2026)
