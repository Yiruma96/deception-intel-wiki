# [sample] macOS 平台 PoseidonStealer 325 KB 极简 Launcher.dmg 绕过 Gatekeeper 与假密码框实样分析

* **攻击类型**：密码框诱导（轻量级通用 `Launcher.dmg` 外壳引导右键打开绕过 Gatekeeper + 原生/脚本假系统密码框循环窃密）
* **活跃时间与地区**：2024 年 8 月 24 日首次捕获 · 面向全球 macOS 用户的商业化 MaaS 窃密投放活动（具体地区分布、感染量与涉案金额未披露）
* **涉事软件与样本**：
  * **原始交付文件名**：`Launcher.dmg`（`324,761` 字节，无签名、未公证磁盘映像；解压后有效空间 `1,726,464` 字节）
  * **恶意家族**：`PoseidonStealer`（`Poseidon`；与 Odyssey 等家族共享同源 `Launcher.dmg` 轻量壳构建模板）
  * **内嵌可执行体与签名**：3 个内层 `Launcher` Mach-O（2 个 `x86_64` + 1 个 `arm64`），均采用临时签名 `signing_id=Launcher-555549444611765ef0414573a3a394806f9cafce`、`adhoc=true`（无证书链、无 entitlements）
  * **MalwareBazaar 情报标签**：`dmg`、`PoseidonStealer`
  * **样本哈希**：
    * 载荷 `Launcher.dmg` SHA-256：`82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393`
    * 归档包 SHA-256：`0a1c837c6dc8602080ce716ac643997af37e18f2909084bb7c90a387a745b3b`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_82bda195fd4b_82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_82bda195fd4b7dff.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外部钓鱼通道分发极简 DMG 映像

* **行为序列与强迫交互**：
  1. 攻击者通过论坛、网盘或伪造软件官网/搜索广告落地页投递名为 `Launcher.dmg` 的磁盘映像文件。
  2. 该映像体积仅 `324,761` 字节（约 324.8 KB），未经过 Apple 开发者签名与公证（Notarization），与常见动辄数十上百 MB 的正规软件安装包形成明显体积反差。
* **真实诱骗原话 / 界面文案**：原文未披露落地页具体引导话术。

#### 阶段 2：自定义 DMG 背景图引导右键打开绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `Launcher.dmg` 后，Finder 弹出带有红蓝深色渐变自定义背景图的安装向导窗口。
  2. 由于映像及内嵌执行体均无合法公证，直接双击运行会触发 macOS Gatekeeper 拦截；因此背景图通过分步图标明确指示受害者先「右键点击（Right Click）」目标图标，再点击快捷菜单中的「打开（Open）」，手动确认运行内层 `Launcher` 可执行体以绕过系统拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载安装向导背景图实提文案】**
> * `"1 STEP RIGHT CLICK"`（第一步：右键点击）
> * `"2 STEP CLICK 'OPEN'"`（第二步：点击“打开”）

![图 1：步骤 1（本样本实提载荷前置诱导界面，SHA-256 前缀 `82bda195fd4b`）：诱导受害者执行右键打开、终端拖放或快捷键启动以触发后续假密码框（画面实景：红蓝深色渐变DMG背景，半透明玻璃卡片内写「1 STEP RIGHT CLICK」鼠标图标与「2 STEP CLICK 'OPEN'」手指图标。）](../../../../assets/samples/macos/82bda195fd4b_dmg_background.png)

#### 阶段 3：无窗口启动后弹出伪双按钮系统假密码框

* **行为序列与强迫交互**：
  1. 受害者按提示右键打开 `Launcher` 后，内层 C/C++ Mach-O 通过唯一导入符号 `_system` 走 shell 路径执行后续动作，本身不渲染正规应用界面。
  2. 依据 PoseidonStealer 家族已知动态行为链（本样本内层二进制明文字符串已被剥离/隐藏），木马随后通过 `osascript` 等系统脚本弹出高仿 macOS 系统鉴权样式的假密码框，保留「取消 / Cancel」与「好 / OK」按钮诱导输入本机登录密码；若用户点击取消则循环重弹，若输入空值或错误密码则经本地校验切换为递进报错提示，迫使用户交出真实开机口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 内层 3 个 Mach-O 静态明文字符串均为空，未直接提取到弹窗逐字原文；依据原档案对 Poseidon/Odyssey 共享 Launcher 壳的动态行为转述，其会在无自有窗口状态下弹出高仿系统鉴权框，以需要密码才能打开或继续运行应用为由索取用户登录口令。

![图 2：步骤 2（核心密码框序列2 初态 · 保留 `Cancel / OK` 伪双按钮的高仿系统授权框）：`Poseidon` 初次弹窗刻意保留「取消」与「好/OK」双按钮模拟真实 macOS `SecurityAgent` 认证框以降低戒心，但点击取消会被循环拦截重弹（画面实景：macOS 系统授权弹窗：锁图标旁写 com.apple.audio.driver2 请求更改，提示输入密码允许此操作，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![图 3：步骤 3（核心密码框序列2 递进报错态 · 经本地 `dscl / libpam / CSIdentity` 验密失败后的重输提示框）：当用户留空或尝试输入假密码时，弹窗切换为 `Incorrect password. Please try again. (4/10)` 递进报错态迫使用户交出真实开机口令（画面实景：macOS System Preferences 风格窗口，灰色标题栏下为橙色挂锁图标，文字为 Incorrect password. Please try again. (4/10)，下方蓝色边框密码输入框与蓝色 Continue 按钮。）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：拉取主载荷与钥匙串/凭据打包外传

* **行为序列与强迫交互**：
  1. 依据 Poseidon 家族动态执行流程，Launcher 借助 `system()` 经 `curl` 等命令行工具拉取并执行主窃密载荷（或直接触发内嵌窃密流程）。
  2. 在取得本机登录口令后，木马批量收集 macOS 钥匙串（Keychain）、浏览器保存密码与 Cookie 及加密货币钱包文件，并在建立 `LaunchAgent` 持久化后将数据回传至攻击者 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 压缩容器与内层结构**：
  * 外层 `Launcher.dmg` 文件大小 `324,761` 字节，文件头呈 zlib 流特征（`78 da 63 60 18 05 43 18`），压缩块类型含 `0x2`、`0x80000005`（zlib）与 `0xffffffff`。
  * 经解包后有效空间为 `1,726,464` 字节，内含定制背景图资源（`has_bg_image=true`，即上附实提背景图）及 3 个 Mach-O 可执行体（`2×x86_64` 与 `1×arm64`）。
* **内层 Mach-O 统一签名与极简符号表**：
  * 3 个内层 Mach-O 共享完全一致的 Ad-Hoc 临时签名标识：`signing_id=Launcher-555549444611765ef0414573a3a394806f9cafce`、`adhoc=true`，且 `certs=[]`、`entitlements=[]`。
  * 符号表仅含 `sym_count` 353/354 个基础符号，外部导入 API 仅命中 `_system`；`frameworks=[]`、`objc_classes=[]`，表明其为纯 C/C++ 编译的极简 shell 命令执行壳。
* **字符串对抗与取证边界**：
  * 解包后 `plists`、`scripts`、`urls` 与明文行为字符串均为空，说明核心载荷与 C2 地址未以静态明文存放于外层 Launcher 壳中，假密码框互动文案、Keychain 窃取与外传行为归属于 MalwareBazaar 情报归因及 Poseidon/Odyssey 家族已知动态特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样静态解包与情报标签对照的独立样本档案，原始档案未提供独立外部网页报告 URL（样本来源池为 MalwareBazaar；关联主事件线索：Poseidon macOS 窃密木马借 Google 搜索广告冒充热门工具分发）。
* **真实下载样本**：
  * 载荷 `Launcher.dmg` SHA-256：`82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393`
  * 归档压缩包 SHA-256：`0a1c837c6dc8602080ce716ac643997af37e18f2909084bb7c90a387a745b3b`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_82bda195fd4b_82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_82bda195fd4b7dff.dmg`
  * 本地原始解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82bda195fd4b7dff\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.dmg`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\82bda195fd4b7dffab8543433b5feff47d5ed1c04e3c53c89f9f58fd47123393.zip`
