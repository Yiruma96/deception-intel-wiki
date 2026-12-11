# [sample] MacStealer_MacOSAgentUI_4e2c0396（330 KB Universal Fat 伪系统代理进程窃密实样剖析）

* **攻击类型**：密码框诱导（Credential Phishing） · 伪造 `macos-agent` 系统代理标识与特权例外 Entitlements 的 Universal Fat 原生窃密载荷（具备剪贴板读取、`execve`/`popen` 命令执行与文件系统操作能力）
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 在野捕获归档） · macOS 桌面平台（未限定特定国家或地区；单包实样档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族与伪装标识**：`MacStealer-Agent`（Ad-Hoc 临时自签暴露标识 `macos-agent-555549449eb8e9e655a0340a9c3ccc269e59dd6c`，无签名证书链）
  * **载荷形态与体积**：`Mach-O Universal Fat`（`330,032` 字节，含 `x86_64` 与 `arm64` 双架构，魔数 `cafebabe00000002`）
  * **Entitlements 权限与静态 API 特征**：内嵌 `com.apple.application-identifier`、`com.apple.security.temporary-exception.files.absolute-path.read-only`、`com.apple.security.temporary-exception.mach-lookup.global-name`；导入 `_NSPasteboardTypeString` / `generalPasteboard`、`_execve`、`_popen` 及 libc++ `std::__fs::filesystem` 目录与权限操作符号；静态字符串近乎全剥离，无明文 C2 URL 与弹窗文本
  * **核心载荷 SHA-256**：`4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f`（外层 ZIP 归档 SHA-256：`fbbbb0d2af754a9abdeba3db42f255bfa1d20790d07461c3e91f694dd28f5871`）
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Agent_4e2c0396e96e_4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip`
    * 脱壳载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Agent_4e2c0396e96e3e5d.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪系统代理 Universal Fat 载荷投递

* **行为序列与强迫交互**：
  1. 样本以归档包（`archive_sha256: fbbbb0d2af754a9abdeba3db42f255bfa1d20790d07461c3e91f694dd28f5871`）内嵌 `330,032` 字节 `Universal Fat` Mach-O（同时覆盖 `x86_64` Intel 与 `arm64` Apple Silicon 架构）形式投递。
  2. 二进制以伪装系统代理更新或辅助组件名义诱导用户在 macOS 终端解压运行。
* **真实诱骗原话 / 界面文案**：本样本静态字节中未包含投递渠道或网页原文。

#### 阶段 2：系统代理身份伪装、特权例外声明与静态字符串剥离对抗

* **行为序列与强迫交互**：
  1. 样本在签名属性中采用 Ad-Hoc 自签并把 `signing_id` 设为 `macos-agent-555549449eb8e9e655a0340a9c3ccc269e59dd6c`，同时在 `entitlements` 中嵌入 `com.apple.application-identifier`、`com.apple.security.temporary-exception.files.absolute-path.read-only` 与 `com.apple.security.temporary-exception.mach-lookup.global-name`，预置绝对路径只读与 Mach XPC 服务查找权限。
  2. 二进制实施高度字符串剥离以对抗静态扫描（无 `osascript` 调用特征，亦未直接暴露 `NSAlert` 或网络端点明文），将弹窗与外传字符串推迟至运行期动态生成或从外部加载。
* **真实诱骗原话 / 界面文案**：本阶段为静态配置与权限伪装，无用户可见弹窗文案。

#### 阶段 3：同族伪系统授权密码框与输错重弹交互序列（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 依据 `MacStealer-Agent` 所属原生进程窃密家族动态特征，载荷在运行期跳过脚本弹窗而直接通过原生窗口或宿主联动拉起高仿系统认证密码框，以系统代理需要验证身份允许操作为由索取本机登录密码。
  2. 初态框保留「Cancel / OK」伪双按钮以仿冒真实 `SecurityAgent` 授权框，点击取消会触发循环重弹；当用户留空或尝试输入错误口令时，界面切换为递进报错态提示重试次数上限，直至套取真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列实景参照图）】**
> * 初态授权弹窗：`"com.apple.audio.driver2 wants to make changes."`（com.apple.audio.driver2 想要进行更改。） / `"Enter your password to allow this."`（输入您的密码以允许此操作。）
> * 递进报错弹窗：`"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：剪贴板窃取、文件系统遍历重组与子进程外传

* **行为序列与强迫交互**：
  1. 样本静态导入 `_NSPasteboardTypeString` 与 Objective-C 方法 `generalPasteboard`，具备实时读取用户系统剪贴板敏感文本（如助记词、密码、钱包地址）的能力。
  2. 同时通过 libc++ `std::__fs::filesystem` 的 `__permissions`、`__rename`、`__filename`、`__root_directory` 遍历敏感目录并修改文件权限/路径，配合 `_execve` 与 `_popen` 执行 shell 子进程汇总数据，并可借助 `mach-lookup` 全局服务名与宿主进程通信后外传（具体 C2 域名受字符串剥离影响，静态不可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构结构与 Entitlements 声明**：
  * 本地解包核验的内层文件 `4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho` 体积为 `330,032` 字节，魔数 `cafebabe00000002`（含 2 个架构的 `Universal Fat` Mach-O）。
  * Ad-Hoc 签名标识 `macos-agent-555549449eb8e9e655a0340a9c3ccc269e59dd6c`（`adhoc=true`，`certs=[]` 无合法证书链），二进制内部保留 `<key>com.apple.application-identifier</key>` 及 Apple plist DTD 常量 `hxxp://www.apple.com/DTDs/PropertyList-1.0.0.dtd`，`entitlements` 列表如下：
    ```text
    com.apple.application-identifier
    com.apple.security.temporary-exception.files.absolute-path.read-only
    com.apple.security.temporary-exception.mach-lookup.global-name
    ```
* **剪贴板、命令执行与文件系统关键符号**：
  * 剪贴板读取：`_NSPasteboardTypeString`、`generalPasteboard`
  * 进程与命令执行：`_execve`、`_popen`
  * 文件系统遍历与权限操作：`std::__fs::filesystem::__permissions`、`__rename`、`__filename`、`__root_directory`
  * 静态未检出 `osascript` 或 `NSAlert` 导入及弹窗明文字符串，弹窗载体与远端外传端点需通过运行期动态分析进一步捕获。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件归档：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Agent_4e2c0396e96e_4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Agent_4e2c0396e96e3e5d.macho`
