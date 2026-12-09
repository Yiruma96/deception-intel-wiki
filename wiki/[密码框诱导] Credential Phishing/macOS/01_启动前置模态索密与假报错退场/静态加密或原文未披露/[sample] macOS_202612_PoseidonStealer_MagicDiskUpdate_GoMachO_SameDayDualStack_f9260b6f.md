# [sample] macOS 2026-12-06 Poseidon Stealer 伪装磁盘工具更新 magicdisk_update（Go 编译 Mach-O 实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 磁盘工具更新伪装投递、未签名 Go 编译二进制静态特征混杂、前置模态假密码框索密与任务令牌回传窃密
* **活跃时间与地区**：2026 年 12 月 6 日（MalwareBazaar 实时捕获，与同日 Objective-C ARM64 变体 `9a30421a` 构成跨语言双技术栈同步投递） · macOS 桌面平台（未限定特定地区） · 原旧档案未披露具体感染数量与涉案总金额
* **涉事软件与样本**：原始载荷 `magicdisk_update_f9260b6f0bca.macho`（`3,613,824` 字节单架构 `x86_64` 64 位 Go 编译 Mach-O，`0xcffaedfe`）；伪装名称 `magicdisk_update`（冒充磁盘工具更新）；未签名二进制（`signed=false`，无 `CodeDirectory`）；恶意家族 `PoseidonStealer`（`PoseidonStealer-Go-MachO`）；实测 C2 任务回传端点 `hxxps://goldinvestorhub[.]org/task/mac?token=30621301internal` 及源码/外联域标识 `https-1[.]sh`；SHA-256 `f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-Go-MachO_f9260b6f0bca_f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-Go-MachO_f9260b6f0bca776f.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装磁盘工具更新 `magicdisk_update` 投递与 Go 运行时特征稀释

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎广告或假冒更新弹窗诱导 macOS 用户下载名为 `magicdisk_update` 的可执行文件（3.61 MB Go 语言编译 `x86_64` Mach-O）。
  2. 二进制未附带任何苹果开发者签名（`signed=false`），首次运行需借助系统“右键打开”等人工操作绕过 Gatekeeper 拦截；同时 Go 运行时内嵌 3,888 个符号与大量标准库字符串，显著稀释传统基于编译器指纹的静态检出规则。
* **真实诱骗原话 / 界面文案**：原文与静态二进制未直接提取到前置下载页或更新弹窗文案。

#### 阶段 2：环境探测、反调试与启动前置模态假密码框索密

* **行为序列与强迫交互**：
  1. 进程启动后利用 `_sysctl`、`_sysctlbyname`（`runtime.sysctl/sysctlbyname`）探测宿主机型号与虚拟化环境，并调用 `_ptrace` 实施反调试，同时通过 `_execve` / `_syscall.execve/execveLibc` 派生外部命令。
  2. 依 `Poseidon Stealer` 家族执行逻辑，后台 Goroutine 执行检测任务的同时，前台弹出仿冒系统认证的模态密码框（借系统更新或磁盘工具权限校验名义）索取用户开机登录密码。
* **真实诱骗原话 / 界面文案**：本样本假密码框正文被 Go 字符串表混淆混合，无法直接以明文读出；同家族前置 `System Preferences` 模态密码框实测界面文案参见下方参照图。

> **【同家族前置模态索密参照界面实景文案（见图 1）】**
> * 弹窗提示：`"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * 辅助说明：`"Type your password to allow this."`（键入您的密码以允许此操作。）
> * 输入框占位符与按钮：`"Password"`（密码） / `"OK"`（好）

![阶段 2 实景（同家族同行为序列参照）：灰色系统弹窗配橙色挂锁图标的 System Preferences 模态密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：凭据收集、任务令牌回传 `goldinvestorhub[.]org` 及假兼容性报错退场

* **行为序列与强迫交互**：
  1. 二进制明文含 `curl`、`sudo`、`open`、`wait`、`read`、`HOME`、`/dev/null`、`exec` 等采集与执行原语，配合同家族逻辑窃取 macOS Keychain、Safari/Chrome Cookies 与桌面加密钱包助记词等敏感文件。
  2. 收集完成后，通过 Go `net/http` 等网络组件向实测嵌入的带任务令牌 C2 端点 `hxxps://goldinvestorhub[.]org/task/mac?token=30621301internal` 回传数据。
  3. 窃密外传收尾时，同行为序列样本于前台弹出伪造的“版本不兼容/缺少组件”报错提示，误导受害者认为更新包与当前系统不兼容而放弃排查。
* **真实诱骗原话 / 界面文案**：本样本二进制未明文披露退场报错文案；同行为序列退场掩护兼容性报错页实景文案参见下方参照图。

> **【同行为序列退场掩护参照界面实景文案（见图 2）】**
> * 顶部提示：`"Please click the ▶ button on the top bar to continue."`（请点击顶栏的 ▶ 按钮以继续。）
> * 错误说明：`"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing."`（由于兼容性问题，无法打开该文件。这通常发生在缺少所需组件或扩展程序时。）
> * 诱导修复指引：`"Launching the "Compatibility Wizard" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（使用 ▶（或 ⌘+R）启动“兼容性向导”将解决此问题。它将自动安装最新组件和所需扩展程序。）

![阶段 3 实景（同行为序列参照）：白底假兼容性报错提示页，诱导按 ▶ 或 ⌘+R 运行兼容性向导](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Go 编译 Mach-O 双技术栈特征**：
  * 单架构 64 位 `x86_64` Mach-O（魔数 `0xcffaedfe`），体积 `3,613,824` 字节，`15` 条加载命令、`3,888` 个符号（可打印字符比例 `0.157`，二进制字符串 `5,203` 条）。与同日捕获的 Objective-C ARM64 变体 `9a30421a` 共同印证 `Poseidon` MaaS 在生产中并行维护 Go 与 Obj-C/C++ 多语言异构编译链。
  * 无代码签名（`signed=false`，无 `CodeDirectory`）。
* **实测外联端点、运行符号与字符串表混淆**：
  * 实测硬编码外传/任务调度 URL 及源码引用：
    ```text
    hxxps://goldinvestorhub[.]org/task/mac?token=30621301internal
    https-1[.]sh(9:5)
    hxxps://go[.]dev/doc/godebug
    ```
  * 导入与运行时关键符号：`_execve`、`_syscall.execve/execveLibc`、`_ptrace`、`_sysctl`、`_sysctlbyname`、`runtime.sysctl/sysctlbyname`、`_runtime._System`、`go/build`、`net/http`。
  * 采集与命令执行明文原语：`curl`、`sudo`、`open`、`wait`、`read`、`HOME`、`/dev/null`、`exec`。
  * Go 标准库字符串表混合混淆特征：高价值字符串切片中呈现 `authentication errorEMULTIHOP (Reserved)STREAM ioctl timeout…` 等连续拼接标准库残片，未直接暴露 `osascript` 假密码框逐字文案，弹窗 UI 行为系依据 `Poseidon` 同家族动态特征标注。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档（magicdisk_update_f9260b6f0bca.macho）](https://bazaar.abuse.ch/sample/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630](https://bazaar.abuse.ch/sample/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630)
  * SHA-256：`f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-Go-MachO_f9260b6f0bca_f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-Go-MachO_f9260b6f0bca776f.macho`
  * 本地归档实样路径：`corpus/samples/unpacked/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho`、`corpus/samples/raw/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip`
