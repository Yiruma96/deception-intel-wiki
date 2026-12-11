# [sample] MacStealer_CloudflarePagesDMG_11110a44（1.07 MB macOS DMG 载体滥用 Cloudflare Pages 合法云托管静默拉取窃密载荷）

* **攻击类型**：密码框诱导（DMG 图形化诱导壳 + 合法云托管投递链） · 滥用 Cloudflare Pages 托管二阶段载荷并结合静默 `curl` 拉取与后续密码框窃密
* **活跃时间与地区**：2025–2026 年在野分发（MalwareBazaar 本地 macOS 样本池；原档案未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-CFPagesDMG`
  * **合法云托管端点**：`https://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t.pages.dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26NuqUnm53EjQtFHaaBQ8SZEgzOVaiFV4bQasYr4J`（利用 Cloudflare Pages `*.pages.dev` 48 位随机子域抗域名黑名单封禁）
  * **样本形态**：`1,072,152` 字节 ZIP 归档，内含单个 `1,110,874` 字节 zlib 压缩（文件头 `78 DA`，解压体积 `2,205,696` 字节）带背景图图形化 `.dmg` 磁盘映像（`11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.dmg`）
  * **归档 / DMG SHA-256**：`4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22`（原始命名含前序样本哈希前缀 `11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554`）
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-CFPagesDMG_4073d22b2f89_11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法云平台投递与图形化 DMG 载体挂载

* **行为序列与强迫交互**：
  1. 攻击者将 `1.07 MB`（`1,072,152` 字节）恶意磁盘映像封装为 `.dmg` 并通过网页或下载渠道投递至受害者 Mac，使目标将其作为常规桌面软件安装包双击挂载。
  2. 该 DMG 经解压验证包含图形化背景图（`has_bg_image=true`，解压后约 `2.2 MB`），在 macOS 窃密器生态中通常呈现为带指示箭头的安装窗口，诱导用户拖拽图标至 `/Applications` 或按指引右键打开以绕过 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段背景图具体文字（静态解析未从压缩 DMG 内部提取出明文界面文案）。

#### 阶段 2：滥用 Cloudflare Pages 静态托管静默拉取二阶段

* **行为序列与强迫交互**：
  1. 挂载并触发载荷后，攻击链利用提取自 DMG 字节中的 `nohup curl -s` 后台静默拉取命令，请求托管在 Cloudflare 官方 `*.pages.dev` 域名下的高熵随机子域端点（`tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t.pages.dev/...`）。
  2. 借助 Cloudflare Pages 合法云基础设施的高信誉主域，该链路可规避基于传统恶意域名黑名单的网关过滤。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（二阶段拉取动作由后台 `nohup curl -s` 静默执行）。

#### 阶段 3：运行期前置模态假密码框诱导

* **行为序列与强迫交互**：
  1. 在 MacStealer 同家族运行期行为中，由远端拉取的二阶段载荷落地或注入执行后，会在展示任何正常应用主界面之前，先行弹出仿冒 `System Preferences` 或系统安装授权的模态密码框，借系统初始化或安全组件校验名义索要 macOS 登录密码。
  2. 需要说明的静态边界在于：当前静态 DMG 压缩流内未解出独立明文 Mach-O 或 AppleScript 弹窗源码，该交互步骤系基于同家族已知二阶段动态行为归类，具体弹窗逐字文案取决于远端 Cloudflare Pages 端点实时返回的二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本二阶段弹窗的逐字文案。

![阶段 3 实景（同家族行为序列参照 · 前置 `System Preferences` 模态密码框）：同序列在展示应用界面前先行弹出灰色系统风格弹窗，含橙色挂锁图标及“System Preferences wants to make changes. Type your password to allow this.”提示，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串与浏览器窃密及“损坏映像”退场掩护

* **行为序列与强迫交互**：
  1. 同家族二阶段载荷获取明文登录口令后，解锁系统钥匙串并批量收集浏览器凭据、Cookie 与加密货币钱包文件，随后压缩打包回传远端服务器，并视情况写入持久化启动项。
  2. 窃密收割完成后，同序列常在前台弹出伪造的“应用已损坏、无法打开、建议推出磁盘映像”警告框，诱导受害者主动点击推出 DMG 镜像，将无正常界面响应的异常归因于安装包损坏。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术。

![阶段 4 实景（同家族行为序列参照 · 窃密完成后的假“应用已损坏”退场掩护弹窗）：同序列在后台收割完成后弹出深色系统警告弹窗，以黄色三角图标提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **外层容器与 zlib 压缩 DMG 结构**：
  * ZIP 归档实测 `1,072,152` 字节（SHA-256 `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22`），内含单文件 `11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.dmg`（`1,110,874` 字节）。
  * DMG 文件头呈 `78 DA`（zlib 压缩流），解压后体积 `2,205,696` 字节，结构标识确认含有图形化安装背景图（`has_bg_image=true`）；未直接解出明文内层 Mach-O、Info.plist 或 AppleScript 源码。
* **静态提取网络端点与拉取行为串**：
  * 硬编码 Cloudflare Pages 端点：`https://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t.pages.dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26NuqUnm53EjQtFHaaBQ8SZEgzOVaiFV4bQasYr4J`
  * 静默拉取命令特征：命中 `nohup curl -s` 结合上述随机子域端点的后台拉取模式，借合法云静态托管规避传统主域信誉拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于 MalwareBazaar 在野捕获实样及关联事件 `滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页` 逆向整理）。
* **真实下载样本**：
  * 本地实测 ZIP 归档 SHA-256：`4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22`（内含 DMG 文件名 `11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.dmg`）
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-CFPagesDMG_4073d22b2f89_11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip`
