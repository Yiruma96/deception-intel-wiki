# [sample] macOS_FakeWormGPT_2025Dec_DarkAI_DMG_d5ab0d26（2025-12-20 仿冒暗网 AI 工具 WormGPT.dmg 实样：2.57 MB 无签名磁盘映像诱导绕过 Gatekeeper 窃密）

* **攻击类型**：高危权限诱导 · macOS 未签名 DMG 侧载与 Gatekeeper 人工放行绕过（仿冒暗网 AI 客户端木马）
* **活跃时间与地区**：2025-12-20 首次捕获（MalwareBazaar 入库） · 面向全球寻求非官方破解/暗网 AI 客户端的 macOS 技术人员与好奇用户（通过社媒、Telegram 频道与 GitHub 仿冒仓库扩散；具体感染量与涉案金额原文未披露）
* **涉事软件与样本**：
  * **伪装应用**：`WormGPT`（仿冒“无审查暗网 AI 聊天机器人”桌面端，`WormGPT.dmg`，体积 `2,571,182` 字节，解压后 `24,117,248` / `33,554,432` 字节）
  * **包名与 Bundle 元数据**：`CFBundleIdentifier=com.utils.wormgpt`、`CFBundleName=WormGPT`、`CFBundleExecutable=WormGPT`、`LSMinimumSystemVersion=11.5`、`LSUIElement=false`
  * **签名与公证状态**：无代码签名（证书链为空）、未公证 DMG 镜像，内含 `com.apple.security.get-task-allow=true` 及 `temporary-exception`、`testmanagerd` 等调试类 entitlements
  * **恶意家族**：`FakeAI-WormGPT-DMG`
  * **样本哈希**：
    * 主载荷 `WormGPT.dmg` SHA-256：`d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c`
    * 原始加密归档 SHA-256：`303375528d245c48a7ac77629fe68b83429997fe0adb47e5592be59152da336d`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeAI-WormGPT-DMG_d5ab0d265bbe_d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeAI-WormGPT-DMG_d5ab0d265bbeb15f.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 攻击者借“无审查大模型 WormGPT 桌面版”与破解/地下 AI 工具噱头，在社交媒体、Telegram 频道及 GitHub 仿冒仓库投递 `WormGPT.dmg`（2.57 MB）。
  2. 目标受众本就主动寻找非官方商店上架的灰产或破解 AI 客户端，对系统弹出的“未验证开发者”安全警告心理戒备极低，易按引导主动放行未签名二进制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 传播渠道以“无审查大模型 WormGPT 桌面版”为诱饵吸引好奇用户及技术人员下载安装。

#### 阶段 2：DMG 挂载与引导拆解 Gatekeeper 防线

* **行为序列与强迫交互**：
  1. 受害者下载并双击挂载 `WormGPT.dmg`，Finder 弹出带有自定义蓝红橙渐变背景大图（`has_bg_image=true`）的拖拽安装窗口，中间呈现 `WormGPT` 应用图标与 Applications 安装引导位。
  2. 窗口背景大图直接印制分步图文绕过教程：先指示左键双击运行；当系统 Gatekeeper 拦截并弹出 `"Not opened"`（无法验证开发者/未打开）阻断提示时，明确指示用户打开 `System Settings`（系统设置），进入 `Privacy & security`（隐私与安全性）并向下滚动，点击 `Open anyway`（仍要打开）手动放行未公证程序，或诱使用户通过右键打开、终端执行 `xattr -cr` 解除隔离属性。
* **真实诱骗原话 / 界面文案**：

> **【本样本 DMG 内嵌背景大图实提文字】**
> * `"STEP 1 Left doubleclick"`（步骤 1 左键双击）
> * `"STEP 2 If “Not opened” error • Open System Settings • Go to Privacy & security and scroll down • Click “Open anyway”"`（步骤 2 若出现“未打开”错误 • 打开“系统设置” • 前往“隐私与安全性”并向下滚动 • 点击“仍要打开”）

![阶段 2 实景（本样本实提载荷内嵌诱导界面，SHA-256 前缀 d5ab0d265bbe）：DMG 挂载窗口背景大图直接印制两步图文指引，教唆用户遇到“Not opened”拦截后前往系统设置隐私与安全性点击“Open anyway”手动放行](../../assets/samples/macos/d5ab0d265bbe_dmg_background.png)

![阶段 2 实景（macOS 官方系统界面参照）：系统设置「隐私与安全性」面板中显示“Example App was blocked to protect your Mac.”及「Open Anyway」手动放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：放行执行与系统授权/调试权限风险

* **行为序列与强迫交互**：
  1. 用户手动放行后启动 `WormGPT` 主程序（`Info.plist` 中 `LSUIElement=false`）。
  2. 样本载荷无合法签名证书且带有 `com.apple.security.get-task-allow=true`、`temporary-exception` 与 `testmanagerd` 等开发测试调试权限配置（entitlements），为后续权限扩展及进程调试注入留下高危攻击面；在同系列 macOS 权限诱导链中，恶意载荷放行后常进一步弹出系统变更授权框索要管理员密码以完成本地持久化。
  3. 静态边界说明：本样本本地解包二进制未提取到自绘认证弹窗文案、C2 URL 或 `launchd` 持久化相关导入符号，后续系统变更授权框为同行为序列参照。
* **真实诱骗原话 / 界面文案**：原文及本地静态字节未披露本阶段自绘弹窗或提权框具体话术（下附同行为序列系统授权弹窗界面参照）。

![阶段 3 实景（同行为序列系统授权弹窗参照）：macOS 系统弹出管理员密码授权框（图示为 Objective-See 披露的 Coldroot 伪装系统组件 `com.apple.audio.driver2 wants to make changes. Enter your password to allow this.` 授权界面参照）](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 4：本地文件系统遍历采集

* **行为序列与强迫交互**：
  1. 样本内层 `x86_64` Mach-O 可执行文件导入 C++ 标准库文件系统与文件流操作接口，具备递归遍历用户目录（`recursive_directory_iterator`）、创建目录（`__create_directories`）、复制目标文件（`__copy_file`）、写入磁盘（`basic_ofstream`）及清理痕迹（`__remove_all`）的能力，可执行对本地文档、浏览器凭据、SSH 私钥、环境变量及加密钱包等敏感目录文件的扫描收集。
  2. 静态边界说明：本地二进制未包含明文外传域名或网络回连 URL 字符串，具体外传端点与回连协议无法仅凭静态字节证实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与 Bundle 元数据（本地解包实证）**：
  * 原始文件 `WormGPT.dmg` 大小 `2,571,182` 字节，解压后为 `24,117,248` 字节（内含 3 个 Mach-O 文件，镜像层 `has_bg_image=true`，无安装脚本 `scripts=[]`）。
  * `Info.plist` 关键配置：`CFBundleIdentifier = com.utils.wormgpt`、`CFBundleName = WormGPT`、`CFBundleExecutable = WormGPT`、`LSMinimumSystemVersion = 11.5`、`LSUIElement = false`。
* **代码签名与 Entitlements 对抗**：
  * `certs` 为空（无有效代码签名证书及公证票据），依赖 DMG 内嵌图文教程诱导受害者手工点击 `Open anyway` 绕过 Gatekeeper。
  * Mach-O 字符串检出 `com.apple.security.get-task-allow=true`、`temporary-exception` 及 `testmanagerd` 等开发调试权限声明，存在防护削弱与调试注入特征。
* **Mach-O 符号表与文件系统遍历能力（`x86_64`，`18 ncmds` / `212 symbols`）**：
  * 显式导入 C++ `std::filesystem` 与文件流核心符号：
    * `__ZNSt3__14__fs10filesystem28recursive_directory_iterator...`（递归目录枚举）
    * `__ZNSt3__14__fs10filesystem11__copy_fileERKNS1_4pathES4_...`（文件复制）
    * `__ZNSt3__14__fs10filesystem12__create_directories...`（目录创建）
    * `__ZNSt3__14__fs10filesystem12__remove_all...`（目录/文件删除清理）
    * `__ZNSt3__114basic_ofstream...`（文件写盘）
  * 未链接 `AppKit` 等自绘 UI 框架（`frameworks=[]`、`runtimes=[]`），静态字符串中未提取到明文 C2 URL 或自绘界面文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为基于本地实样解包取证与情报元数据重构的单包实证档案，未附外部权威网页报告 URL）
* **真实下载样本**：
  * 来源池：`MalwareBazaar_MacLocal`（首次捕获日期：`2025-12-20`）
  * 主载荷 SHA-256：`d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c`
  * 归档包 SHA-256：`303375528d245c48a7ac77629fe68b83429997fe0adb47e5592be59152da336d`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/FakeAI-WormGPT-DMG_d5ab0d265bbe_d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/FakeAI-WormGPT-DMG_d5ab0d265bbeb15f.dmg`
  * 本地工作区实样与加密归档（密码 `infected`）：
    * [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ab0d265bbeb15f/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.dmg)
    * [d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/d5ab0d265bbeb15ff2cc57daa3f75c4585c30f06aa4eb49a8b1ed32e01f12d1c.zip)
