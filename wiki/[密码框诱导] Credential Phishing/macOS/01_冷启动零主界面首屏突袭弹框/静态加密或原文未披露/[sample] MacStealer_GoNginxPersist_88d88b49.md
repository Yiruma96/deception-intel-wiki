# [sample] MacStealer_GoNginxPersist_88d88b49（7.68 MB Go 语言混淆符号 macOS 窃密与持久化载荷实样剖析）

* **攻击类型**：密码框诱导（Credential Phishing） · Go 静态编译符号混淆 macOS 窃密载荷（具备 `ptrace` 反调试与 `execve` 子进程调用能力，配合同族前置模态索密与假报错退场序列）
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 在野捕获归档） · macOS 桌面平台（未限定特定国家或地区；单包实样档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`GoStealer-Persist`（归属 `MacStealer` / Go 窃密载荷系列）
  * **载荷形态与签名**：`Mach-O x86_64`（`7,680,704` 字节，无签名、非 Ad-Hoc，`signed=false`、`adhoc=false`、`entitlements=[]`、无签名证书链）
  * **混淆与系统调用特征**：链接 `Security.framework`，导入 `_execve`、`_ptrace`、`_sysctl`；符号表经随机字符串混淆（如 `_DjgB2FGSyiuE.(*duRSvNi8S4VZ).SystemLogger` 等），明文字符串加密不可直读；归档记录标注浏览器/钱包窃取与 `LaunchAgents` 驻留特征
  * **核心载荷 SHA-256**：`88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d`（外层 ZIP 归档 SHA-256：`6bbc3e0d1b6257156fd9bb384ac301ed7d1210128ece32cc7926fcbfb4d903a1`）
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/GoStealer-Persist_88d88b49cdad_88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip`
    * 脱壳载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/GoStealer-Persist_88d88b49cdad22a5.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工具或更新包形式投递与无签名二进制落地

* **行为序列与强迫交互**：
  1. 样本以外层 ZIP 打包单一 `7,680,704` 字节（约 7.68 MB）的 64 位 `x86_64` Go Mach-O 载荷投递，冒充工具或软件更新包诱导用户解压并双击运行。
  2. 二进制未附带任何 Apple 签名证书与 `entitlements` 声明（`signed=false`、`adhoc=false`），依托用户手动放行 Gatekeeper 启动。
* **真实诱骗原话 / 界面文案**：本样本静态字节中未包含投递页文案。

#### 阶段 2：符号随机混淆与 `ptrace` 反调试环境校验

* **行为序列与强迫交互**：
  1. 载荷采用 Go 静态编译且不保留 Objective-C 类与方法表（`objc_classes=[]`、`objc_methods=[]`），同时在包名与结构体方法层实施随机化符号混淆，以对抗基于固定包名/符号的静态特征匹配。
  2. 运行后通过导入的 `_ptrace` 执行反调试与进程附加防护，调用 `_sysctl` 采集主机硬件与系统指纹，并在内存中解密后续配置与诱骗逻辑（静态字符串表与明文 URL 在磁盘字节中均已隐藏）。
* **真实诱骗原话 / 界面文案**：本阶段为静默反调试与配置解密过程，无前台界面文本。

#### 阶段 3：同族前置模态系统密码框索密（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 在展示任何真实应用功能界面之前，依 `MacStealer` / `GoStealer` 同族行为序列前置弹出 `System Preferences` 风格模态密码弹窗，以初始化安装或安全组件校验名义要求用户输入 macOS 登录密码。
  2. 弹窗仅提供输入口令与单一确认入口（如 `OK` 按钮），用户提交密码后窗口消失，载荷随即在后台通过 `_execve` 拉起子进程继续静默执行窃密逻辑。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列实景参照图）】**
> * 前置模态索密框：`"System Preferences wants to make changes."`（“系统偏好设置”想要进行更改。） / `"Type your password to allow this."`（键入您的密码以允许此操作。）

![阶段 3 实景（同序列参考 · 启动前置索密态）：System Preferences 风格模态密码弹窗（画面实景：灰色系统弹窗，橙色挂锁图标旁提示“System Preferences wants to make changes.”与“Type your password to allow this.”，下方为 Password 输入框与单个 OK 按钮）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃密持久化与假兼容性报错退场掩护（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 依据归档行为记录，恶意进程收集本地浏览器凭据与加密钱包数据，写入 `LaunchAgents` 驻留项并经加密 HTTPS 通道外传（具体 plist 路径与 C2 端点因字符串加密而在静态层不可见）。
  2. 窃密完成后，同序列变体常在前台故意抛出「文件因兼容性问题无法打开 / 缺少所需组件或扩展」等假报错提示页进行退场掩护，使受害者误以为软件无法在当前 Mac 上运行而放弃深究，从而掩盖后台已完成的凭据窃取事实。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列退场假报错参照图）】**
> * 假兼容性报错提示：`"Please click the ▶ button on the top bar to continue."`（请点击顶栏的 ▶ 按钮继续。） / `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the "Compatibility Wizard" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（由于兼容性问题无法打开该文件。这通常发生在缺少所需组件或扩展时。使用 ▶（或 ⌘+R）启动“兼容性向导”将解决此问题。它将自动安装最新组件和所需扩展。）

![阶段 4 实景（同序列参考 · 窃密退场掩护态）：伪造兼容性缺少组件错误提示页面（画面实景：白底文本窗提示“Please click the [play] button on the top bar to continue.”，正文称“The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the "Compatibility Wizard" with [play] (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions.”）](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制结构与框架依赖**：
  * 本地解包核验的内层载荷 `88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho` 体积为 `7,680,704` 字节，魔数 `cffaedfe07000001`（64 位 `x86_64` Mach-O），`signed=false`、`adhoc=false`、`entitlements=[]`。
  * 链接 `/System/Library/Frameworks/Security.framework/Versions/A/Security`，`objc_classes=[]`、`objc_methods=[]`，明文字符串表及 URL 均已加密剥离。
* **反调试、子进程执行与符号级混淆实证**：
  * 关键系统调用导入符号：`_execve`（子进程命令执行）、`_ptrace`（反调试防护）、`_sysctl`（主机信息采集）。
  * 实测随机化 Go 符号名混淆特征：
    ```text
    _DjgB2FGSyiuE.(*duRSvNi8S4VZ).SystemLogger
    _N9GxkCV.(*Cnqw4TF).SystemTime
    _arIRbdOPu5g.(*RNbDrEGFe).SystemTime
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件归档：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/GoStealer-Persist_88d88b49cdad_88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/GoStealer-Persist_88d88b49cdad22a5.macho`
