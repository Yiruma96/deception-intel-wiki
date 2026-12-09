# [sample] AMOS_BrewImageTool_82a92b07（冒充 Homebrew 组件 `brew.mxcl.image_tool` 的 macOS 窃密器实样剖析）

* **攻击类型**：密码框诱导 · 冒充开发者工具组件的恶意 Mach-O 原生二进制（运行期触发假系统密码弹窗窃取口令与凭据）
* **活跃时间与地区**：2026-12-06（MalwareBazaar 捕获） · 面向 macOS 开发者终端群体 · 关联定量指标为单包实样 `5,316,992` 字节（约 5.32 MB）双架构通用胖二进制
* **涉事软件与样本**：
  * **伪装标识与家族**：`brew.mxcl.image_tool`（Ad-Hoc 临时自签，`adhoc=true`，无 Apple Developer ID 证书链） · 所属家族 `AMOS (AtomicStealer)`
  * **样本名称与格式**：`macho_82a92b07c2ee.bin` · `Mach-O Universal Fat`（`x86_64` + `arm64`，magic `cafebabe00000002`，UPX 加壳）
  * **样本哈希**：SHA-256 `82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_82a92b07c2ee_82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_82a92b07c2ee9285.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（开发者生态投毒分发）

* **行为序列与强迫交互**：
  1. 攻击者面向 macOS 开发者群体，通过假 Homebrew 搜索广告页面或 ClickFix 诱导页面分发伪装为 Homebrew 服务组件的载荷，诱使受害者下载并执行名为 `brew.mxcl.image_tool` 的二进制程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（同序列参考）：面向 macOS 开发者的 Homebrew 生态伪装背景（画面实景：macOS Safari 打开 brew.sh，页面为啤酒杯图标与“The Missing Package Manager for macOS (or Linux)”标题，右上角为“Fork me on GitHub”角标，无弹窗或授权提示）](../../../../assets/samples/macos/ref_lab_objsee_homebrew_dev_lure.png)

#### 阶段 2：载荷落地与身份伪装

* **行为序列与强迫交互**：
  1. 二进制文件以 5.32 MB `Mach-O Universal Fat`（同时包含 `x86_64` 与 `arm64` 架构切片）形态落地，通过体积膨胀与 UPX 加壳隐藏内部符号与明文字符串。
  2. 样本采用 Ad-Hoc 临时自签方式，将代码签名标识（`signing_id`）伪造为 Homebrew 托管服务命名风格 `brew.mxcl.image_tool`，利用开发者对 `brew services` 命名空间的信任降低戒心，随后在运行期内存解包释放核心窃密载荷（原分析亦记录其结合 `CoreGraphics`、`CoreServices` 链接与大段 Base64 密文块规避静态扫描）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与系统密码框诱骗

* **行为序列与强迫交互**：
  1. 由于样本主体经过 UPX 加壳封装，静态字节层面未直接暴露逐字弹窗脚本；在同家族（`AMOS`）运行期行为序列中，载荷解包后通过 `osascript display dialog` 或原生 `NSAlert` 拉起高仿 macOS 系统认证弹窗，假借 Homebrew 组件更新或权限验证名义索要用户本机登录口令。
  2. 弹窗初期保留「Cancel / OK」双按钮模拟真实 `SecurityAgent` 认证框以降低警惕，但点击取消会被循环拦截重弹；当用户留空或输入错误密码时，经本地验密后切换为递增报错重试状态，迫使用户交出真实系统管理员密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原分析归档记录本样本在 UPX 加密边界内遵循 AMOS 家族运行期假系统密码框模式，即假借 Homebrew 组件更新或身份验证名义弹出单行密码输入框与「OK / 取消」按钮索取 macOS 登录密码，输入后短暂显示验证提示并循环校验直至口令正确（本单包静态字节未直接解出逐字明文）。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃密、打包与外传收割

* **行为序列与强迫交互**：
  1. 按 AMOS 家族既定动态行为链路，窃密器在取得真实系统口令后遍历 macOS 钥匙串（Keychain）、主流浏览器 Cookie 与自动填充凭据、加密货币钱包及用户本地敏感文件。
  2. 收集的数据经压缩打包后通过 `curl` 等命令行通道外传至攻击者控制端，并尝试建立持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件结构与签名特征**：本地解包实样 `82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho` 精确体积 `5,316,992` 字节，文件头 magic 为 `cafebabe00000002`（2 架构 `x86_64` + `arm64` Universal Fat），加载命令数 `ncmds=20`、符号计数 `sym_count=57`。
* **伪造标识与加壳对抗**：静态元数据记录 `code_sig.signing_id = brew.mxcl.image_tool`（`adhoc=true`，无证书链），运行时包含 `UPX_PACKED` 加壳特征，导致 `api_symbols`、`objc_methods` 与明文字符串被剥离/加密，静态层无法直接提取可读 API 符号与弹窗明文，需依赖运行期解包后的行为监测与宿主身份校验识别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2026-12-06`）
  * 完整 SHA-256：`82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_82a92b07c2ee_82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_82a92b07c2ee9285.macho`
