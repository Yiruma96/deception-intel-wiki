# [sample] AtomicStealer 链接 Security 与 CoreGraphics 框架的双架构 Ad-Hoc 窃密 Mach-O 逆向剖析（99410c62）

* **攻击类型**：macOS 信息窃密木马（AMOS / AtomicStealer 家族）—— Ad-Hoc 签名双架构 Mach-O 可执行文件，直连 `Security` / `CoreGraphics` 框架并结合高熵加密字符串表隐藏凭据窃取行为
* **活跃时间与地区**：2026 年 10 月（归档样本 `2026-10-09`） · 全球范围（macOS 桌面端） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：恶意家族 `AtomicStealer`（AMOS）；归档文件名 `AtomicStealer.zip`（以「安全软件/安全框架」主题诱使运行）；双架构 Mach-O Universal Fat 二进制（`x86_64` + `arm64`，`1,232,160` 字节）；Ad-Hoc 签名（`flags=0x2`，Identifier 为 40 位随机哈希 `845136acb46d43332706772525e0addc00c97533`，证书与权限声明全空，无 Apple 公证）；动态链接系统框架 `Security.framework`、`CoreGraphics.framework`、`CoreServices.framework`、`CoreFoundation.framework`、`libc++.1.dylib`（含 `@rpath/../PrivateFrameworks`）；SHA-256 `99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_99410c62ffba_99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_99410c62ffbaf607.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：裸 Mach-O 载荷投递与启动运行

* **行为序列与强迫交互**：
  1. 本样本以加密压缩包 `AtomicStealer.zip` 形态归档投递，内部为单文件双架构 Mach-O 通用二进制（`x86_64 + arm64`，体积 `1,232,160` 字节），未封装 DMG 或 XAR/PKG 安装包外壳，以「安全软件/安全框架」主题诱使受害者解压并双击执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Ad-Hoc 哈希签名伪装与全量密文静态隐匿

* **行为序列与强迫交互**：
  1. 样本仅采用本地 Ad-Hoc 签名（`signing_id=845136acb46d43332706772525e0addc00c97533`，`certs=[]`，`entitlements=[]`），无合法开发者证书与 Apple 公证。
  2. 可执行文件内 `objc_classes`、`objc_methods`、`api_symbols` 与 `urls` 近乎全空，`printable_ratio` 仅 `0.001`，`8,340` 条字符串绝大多数为高熵 Base64 密文块，仅保留 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 等系统框架路径及 `'cvv'` 等零散字符片段，以此规避传统基于明文字符串与 C2 IOC 的静态检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本样本静态字符串表已高熵加密，无法直接还原明文弹窗提示）。

#### 阶段 3：高仿系统设置密码框循环诱导与本地验密（同家族机制参照）

* **行为序列与强迫交互**：
  1. 实测字节确认本样本直接链接 `Security.framework`、`CoreGraphics.framework` 与 `CoreServices.framework`，具备不完全依赖外部命令行子进程的进程内凭据与图形交互能力；但因二进制符号剥空且字符串表全量密文化，本样本自身的弹窗逐字文案无法通过纯静态逆向提取。
  2. 参照 `AtomicStealer` 同家族典型运行机制，木马在执行后常通过 AppleScript `display dialog` 弹出仿冒 macOS `System Preferences` / `SecurityAgent` 风格的系统认证模态框，初态刻意保留「取消 / 好（Cancel / OK）」双按钮以降低受害者戒心。
  3. 若用户点击取消、留空或输入虚假口令，后台调用 `dscl -authonly` 等本地认证接口校验失败后，界面切换为报错重输提示框并进入循环重弹状态，迫使受害者交出真实的 macOS 开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（AtomicStealer 同家族机制参照，本样本静态字符串已加密）】**
> * 弹窗标题仿冒 macOS「System Preferences」，正文大意为为继续打开应用需更新系统设置，要求用户输入系统登录密码，输入错误或取消时循环重弹提示重试。

![阶段 3 实景 1（本机实拍 · 同序列 macOS 高仿系统授权初态参照）：展示 macOS 系统授权弹窗在保留 Cancel 与 OK 双按钮、用户名预填状态下要求输入密码授权更改的典型初始形态](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景 2（本机实拍 · 同序列 macOS 系统设置密码报错重弹态参照）：展示标题为 System Preferences 的认证窗口在验密失败后提示「Incorrect password. Please try again. (4/10)」并要求重输密码的递进逼迫形态](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：钥匙串、浏览器凭据与加密资产窃密（同家族机制参照）

* **行为序列与强迫交互**：
  1. 从本样本的 Mach-O `LC_SYMTAB`（39 个符号）与动态加载命令中可证实其显式链接了 `Security.framework`（钥匙串与系统认证接口）、`CoreGraphics.framework`（屏幕与图形界面感知）及 `CoreServices.framework`。
  2. 参照 `AtomicStealer` 同家族运行期行为，在获取用户系统密码或直接调用钥匙串相关接口后，木马会读取 `login.keychain-db`、主流浏览器保存的账号密码与 Cookie 数据、以及桌面端加密货币钱包文件，并在运行时解密外传端点完成打包回传（因本样本静态 `urls` 全空，具体 C2 地址需通过沙箱动态执行或解密字符串表获取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与签名特征**：
  * 文件魔数：`cafebabe`（Mach-O Universal Fat 双架构：`x86_64` + `arm64`），总大小 `1,232,160` 字节，`ncmds=21`，`LC_SYMTAB` 符号数 `39`。
  * `CodeDirectory`：Ad-Hoc 签名（`adhoc=true`，`flags=0x2`），`signing_id=845136acb46d43332706772525e0addc00c97533`，无证书链（`certs=[]`）与权限声明（`entitlements=[]`）。
* **系统框架链接与静态隐匿边界**：
  * 与仅链接 `libc++`、纯靠外部 `osascript` 子进程弹框的轻量窃密变体（如部分 `Banshee` / `Odyssey` 样本）不同，本变体在 Mach-O Load Command 中直接链接 `Security.framework`、`CoreGraphics.framework`、`CoreServices.framework`、`CoreFoundation.framework` 与 `libc++.1.dylib`（含 `@rpath/../PrivateFrameworks`）。
  * 静态文本面极度不透明：`printable_ratio=0.001`，`8,340` 条可提取字符串以高熵 Base64 密文为主，`objc_classes`、`objc_methods`、`api_symbols` 与 `urls` 均为空，仅见明文系统框架路径及 `'cvv'` 字符片段；因此假密码弹窗逐字文案与 C2 外传地址无法仅靠静态字节还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立外部网页链接（本案基于本地归档实样 Mach-O 二进制逆向与同家族行为参照整理）。
* **真实下载样本**：
  * SHA-256：`99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_99410c62ffbaf607.macho`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_99410c62ffba_99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip`
  * 本地原始归档路径：
    * `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99410c62ffbaf607\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho`
    * `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip`（解压密码 `infected`）
