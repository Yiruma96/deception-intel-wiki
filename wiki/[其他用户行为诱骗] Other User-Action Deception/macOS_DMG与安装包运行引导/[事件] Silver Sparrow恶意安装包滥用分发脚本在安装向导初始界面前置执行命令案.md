# [事件] Silver Sparrow恶意安装包滥用分发脚本在安装向导初始界面前置执行命令案

* **攻击类型**：安装器机制滥用与前置执行 · 持久化驻留 · 云端轮询与自毁规避
* **活跃时间与地区**：2020 年 8 月起域名注册与样本现身、2021 年 1 月现身兼容 Apple M1 芯片的 v2 版本、2021 年 2 月由 Red Canary 与 Malwarebytes 联合披露（2021 年 5 月更新统计口径） · 全球 164 个国家和地区；Malwarebytes 检出 39,080 台去重受波及 macOS 终端（此前截至 2 月 17 日统计为 153 国 29,139 台），主要集中于美国（25,331）、英国（2,785）、加拿大（2,389）、法国（2,218）与德国（920），其中绝大多数终端仅检出自毁标记文件 `~/Library/._insu`（38,869 台），在野未观测到最终二阶段载荷下发。
* **涉事软件与样本**：恶意家族 `Silver Sparrow`（`OSX.SilverSparrow`）；伪装更新安装包包括 v1 `updater.pkg`（MD5：`30c9bc7d40454e501c358f77449071aa`，SHA-256：`1decb4070db4dfe5d68ba502cf3a67de96a69ea6f3acfa4454795f96472ccc0d`，内置仅 Intel x86_64 占位程序 `updater`，签名 Developer ID `Saotia Seay (5834W6MYX3)` 已吊销）与 v2 `update.pkg`（MD5：`fdd6fb2b1dfe07b0e57d4cbfef9c8149`，SHA-256：`c7dd06b20b64b64d3b155b6b77c2778a08ef6a6c0396d7537af411258e57af1e`，内置通用 x86_64/M1 ARM64 占位程序 `tasker`，签名 Developer ID `Julie Willey (MSZ3ZH74RK)` 已吊销）；云端托管与回连基础设施利用 AWS S3（`mobiletraits.s3.amazonaws[.]com`、`specialattributes.s3.amazonaws[.]com`）及 Akamai CDN 回调域（`api.mobiletraits[.]com`、`api.specialattributes[.]com`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：疑似恶意搜索引流与更新安装包落地

* **行为序列与强迫交互**：
  1. 受害者通过浏览器接触并下载伪装为常规软件更新的 `.pkg` 安装包（`updater.pkg` 或 `update.pkg`）；Red Canary 基于浏览器网络遥测推测其初始传播可能借助恶意搜索引擎结果引流。
  2. 安装包内置带有效 Apple 开发者签名的占位应用（`updater.app` 或 `tasker.app`），在外观结构上与常见更新包无异，降低受害者戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载页具体话术。

#### 阶段 2：安装向导初始环境检查弹窗前置触发

* **行为序列与强迫交互**：
  1. 受害者双击打开图形化 macOS 安装器时，系统在正式进入软件安装步骤前立即弹出常规前置检查提示，询问是否允许运行程序以确认软件能否安装。
  2. 受害者一旦点击 `"Continue"`（继续），安装包 `Distribution` 定义文件中嵌入的 JavaScript 即在“安装检查”阶段抢先执行；即便用户随后心生疑虑立即退出向导，恶意脚本与持久化配置已部署完成。
* **真实诱骗原话 / 界面文案**：

> **【原文披露安装向导前置检查提示文案】**
> * 安装器首个弹窗询问用户是否允许运行程序 `"to determine if the software can be installed."`（以确定该软件能否安装），并呈现 `"Continue"`（继续）确认按钮。

#### 阶段 3：动态生成脚本、建立定时持久化与安装溯源回传

* **行为序列与强迫交互**：
  1. 前置 JavaScript 调用 macOS Installer JavaScript API 派生命令行解释器，逐行动态写入初始化回调脚本与周期轮询脚本，规避传统 `preinstall`/`postinstall` 静态脚本特征。
  2. 载荷借助系统内置 `PlistBuddy` 工具向当前用户目录写入 `LaunchAgent` 持久化配置（如 `init_verx.plist`），设定登录自启并每小时触发一次轮询任务。
  3. 安装结束时，一次性回调脚本采集设备 UUID 并查询本地隔离事件记录以回溯安装包原始下载来源 URL，经 HTTP POST 向攻击者上报安装成功与推广渠道归因；同时安装包向应用程序目录释放无实质功能的占位应用（运行仅显示 `"Hello, World!"` 或 `"You did it!"`）。
* **真实诱骗原话 / 界面文案**：

> **【原文披露占位程序界面文案】**
> * v1 占位程序运行仅显示 `"Hello, World!"`（你好，世界！）；v2 占位程序运行仅显示 `"You did it!"`（你做到了！）。

#### 阶段 4：云端每小时指令轮询与条件触发自毁

* **行为序列与强迫交互**：
  1. 持久化代理每小时拉起本地脚本，从托管于 AWS S3 的远端地址获取 JSON 控制配置并转换为本地属性列表，检查是否下发新阶段载荷下载链接（观测期内下载字段保持为空，未见最终载荷投递）。
  2. 脚本每次轮询均检查用户目录下是否存在空文件自毁标记 `~/Library/._insu`；一旦检测到该标记即自动清理全部持久化配置、本地脚本与缓存文件并卸载后台任务，实现痕迹抹除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **安装器 JavaScript API 前置滥用机制**：区别于常规恶意 `.pkg` 依赖 `package_script_service` 运行 `preinstall`/`postinstall` 脚本的模式，Silver Sparrow 在 `Distribution` XML 的 `installation-check` 节点嵌入 JavaScript，滥用 `system.run` 直接由合法 `Installer` 父进程派生解释器并逐行生成落盘脚本，大幅降低传统基于安装脚本路径的静态与行为可见性。
* **原生 M1 兼容与云原生隐蔽架构**：v2 样本较早引入 Intel x86_64 与 Apple Silicon M1 ARM64 通用二进制；下载与回连基础设施依托 AWS S3 与 Akamai CDN 混入正常云流量，并内置“静默标记触发全量自毁”机制以应对暴露风险。
* **端侧防御要点**：重点监控图形化 `Installer` 进程在正式安装前异常派生 Shell 解释器、`PlistBuddy` 向用户 `LaunchAgents` 写入自启项、非预期查询本地下载隔离数据库以及脚本定时访问公有云对象存储拉取配置的行为组合。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Clipping Silver Sparrow's wings: Outing macOS malware before it takes flight - Red Canary](https://redcanary.com/blog/threat-intelligence/clipping-silver-sparrows-wings)
  * [The mystery of the Silver Sparrow Mac malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2021/02/the-mystery-of-the-silver-sparrow-mac-malware)
* 本地真实样本总库归档（SHA-256 `1decb4070db4dfe5d68ba502cf3a67de96a69ea6f3acfa4454795f96472ccc0d`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_1decb4070db4dfe5d68ba502cf3a67de96a69ea6f3acfa4454795f96472ccc0d.zip`
