# [sample] macOS 平台 PoseidonStealer 1.13 MB Setup.dmg 借搜索广告诱导右键绕过拦截与密码框窃密实样分析

* **攻击类型**：密码框诱导（搜索广告投毒 `Setup.dmg` 诱导右键打开绕过 Gatekeeper + 循环系统假密码框收割口令与敏感资产）
* **活跃时间与地区**：2024 年 8 月 19 日首次捕获 · 面向全球搜索热门 macOS 工具的桌面用户（与 5 天后捕获的 `Launcher.dmg` 并行活跃；具体感染量及涉案金额未披露）
* **涉事软件与样本**：
  * **原始交付文件名**：`Setup.dmg`（`1,130,280` 字节，约 1.13 MB，无签名、未公证磁盘映像；解压后有效空间 `2,504,704` 字节）
  * **恶意家族**：`PoseidonStealer`（`Poseidon`）
  * **内嵌可执行体与签名**：3 个内层 Mach-O 实体（含 `x86_64` 与 `arm64` 双架构切片），采用临时签名 `signing_id="Setup-555549445bd2bdcc4d7949babde0f330cb2bff5a"`、`adhoc=true`（`certs=[]`、`entitlements=[]`）
  * **MalwareBazaar 情报标签**：`dmg`、`PoseidonStealer`
  * **样本哈希**：
    * 载荷 `Setup.dmg` SHA-256：`d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46`
    * 归档包 SHA-256：`246c843aa622743d300a611b1568a056b8721ab477fe81fd35c4a3dc41e9c851`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_d1ef64c3be31_d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_d1ef64c3be316b24.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Google 搜索广告导流与伪造下载页投递

* **行为序列与强迫交互**：
  1. 攻击者通过购买 Google 搜索广告并搭建仿冒热门 macOS 软件的钓鱼落地页，在用户检索常用办公或效率工具时拦截自然流量。
  2. 诱骗受害者从钓鱼页面下载名为 `Setup.dmg`（`1,130,280` 字节）的无公证磁盘映像安装文件。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼落地页具体文案。

#### 阶段 2：定制 DMG 安装引导图诱导右键打开绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击打开 `Setup.dmg` 挂载镜像后，Finder 显示一张深蓝红渐变背景的自定义安装引导界面，半透明圆角框内附带鼠标右键图标、手指点击指针与弧形箭头，提示将应用拖入或直接右键打开。
  2. 因镜像及内嵌 Mach-O 均无 Apple 官方公证，直接双击会被 Gatekeeper 阻断；引导图借标准化安装步骤诱导受害者手动「右键点击 → 选择打开（Open）」，主动绕过系统安全拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 挂载安装向导背景图实提文案】**
> * `"1 STEP RIGHT CLICK"`（第一步：右键点击）
> * `"2 STEP CLICK 'OPEN'"`（第二步：点击“打开”）

![图 1：步骤 1（本样本实提载荷前置诱导界面，SHA-256 前缀 `d1ef64c3be31`）：诱导受害者执行右键打开、终端拖放或快捷键启动以触发后续假密码框（画面实景：深蓝红渐变背景的dmg安装背景图，半透明圆角框内写有“1 STEP / RIGHT CLICK”与“2 STEP / CLICK OPEN”，配鼠标、指针图标和弧形箭头。）](../../../../assets/samples/macos/d1ef64c3be31_dmg_background.png)

#### 阶段 3：调用 `_system` 弹出高仿系统密码弹窗循环验密

* **行为序列与强迫交互**：
  1. 受害者绕过 Gatekeeper 启动内层可执行体后，程序主体以 C/shell 方式经 `LC_SYMTAB` 唯一外部导入符号 `_system` 执行脚本指令（内嵌二进制明文字符串已被剥离或编译期隐藏）。
  2. 依据 PoseidonStealer 家族已知动态执行链，木马经 `osascript` 调起伪装 macOS 系统验证或安装助手的模态密码对话框，并保留「取消 / 好」双按钮；若用户点击取消则循环重弹，输入错误口令则切换为递进报错提示，迫使用户输入真实的系统登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本解包产物中的明文字符串、脚本与 URL 均为空；依据原档案对 Poseidon 家族惯用弹窗交互的转述，其通过 `osascript display dialog` 弹出标题与图标仿冒系统验证或安装助手的模态框，提示 macOS 需要您的密码才能继续安装或完成验证，并配「取消」「好」双按钮以套取口令。

![图 2：步骤 2（核心密码框序列2 初态 · 保留 `Cancel / OK` 伪双按钮的高仿系统授权框）：`Poseidon` 初次弹窗刻意保留「取消」与「好/OK」双按钮模拟真实 macOS `SecurityAgent` 认证框以降低戒心，但点击取消会被循环拦截重弹（画面实景：macOS 系统授权弹窗：锁图标旁写 com.apple.audio.driver2 请求更改，提示输入密码允许此操作，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![图 3：步骤 3（核心密码框序列2 递进报错态 · 经本地 `dscl / libpam / CSIdentity` 验密失败后的重输提示框）：当用户留空或尝试输入假密码时，弹窗切换为 `Incorrect password. Please try again. (4/10)` 递进报错态迫使用户交出真实开机口令（画面实景：macOS System Preferences 风格窗口，灰色标题栏下为橙色挂锁图标，文字为 Incorrect password. Please try again. (4/10)，下方蓝色边框密码输入框与蓝色 Continue 按钮。）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃取钥匙串、Apple Notes 及浏览器/钱包扩展数据并外传

* **行为序列与强迫交互**：
  1. 依据 PoseidonStealer 家族同源攻击行为，木马在取得本机密码后解密并窃取 macOS 钥匙串（Keychain）、Apple Notes 备忘录数据库，以及超过 160 种浏览器与加密货币钱包扩展的凭据与 Cookie。
  2. 将收集到的全量敏感资产打包后通过 HTTP(S) 信道外传至攻击者控制的 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器与压缩块结构**：
  * `Setup.dmg` 体积 `1,130,280` 字节，文件头以 `78 da`（zlib 压缩流）起始，包含块类型 `0x2`、`0x80000005`（zlib）与 `0xffffffff`。
  * 成功解包后有效数据体积为 `2,504,704` 字节，包含定制安装背景图（`has_bg_image=true`）及 3 个 Mach-O 实体，但 `plists` 与 `scripts` 均为空。
* **内层 Mach-O 签名与符号特征**：
  * 内层 Mach-O 包含 `x86_64` 与 `arm64` 双架构记录，代码签名状态为 `signed=true`、`adhoc=true`、`signing_id="Setup-555549445bd2bdcc4d7949babde0f330cb2bff5a"`，无有效证书链（`certs=[]`）及 entitlements（`entitlements=[]`）。
  * `LC_SYMTAB` 符号表（`sym_count` 353/354）仅导入 `_system` 一个外部函数，且 `objc_classes` 与 `objc_methods` 全为空，表明其通过纯 C/shell 管道驱动外部命令。
* **静态混淆与取证边界**：
  * 样本内部高价值字符串与 URL 均为空，推测在编译期经过加密或字符串剥离处理；前述循环假密码框文案、钥匙串/Apple Notes/160+ 浏览器钱包扩展窃取及外传 C2 均依据 MalwareBazaar 家族情报与同族动态行为链还原，静态字节层面主要证实容器投递结构、定制背景图、临时签名及 `_system` 调用机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样静态解包与情报标签对照的独立样本档案，原始档案未提供独立外部网页报告 URL（样本来源池为 MalwareBazaar；关联主事件线索：Poseidon Stealer 借搜索广告伪造 macOS 软件 DMG 引导右键打开并弹假密码框案）。
* **真实下载样本**：
  * 载荷 `Setup.dmg` SHA-256：`d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46`
  * 归档压缩包 SHA-256：`246c843aa622743d300a611b1568a056b8721ab477fe81fd35c4a3dc41e9c851`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon_d1ef64c3be31_d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon_d1ef64c3be316b24.dmg`
  * 本地原始解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1ef64c3be316b24\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.dmg`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d1ef64c3be316b244b32106ded0a87b56b8e9d16db4923491f31d9d35b225a46.zip`
