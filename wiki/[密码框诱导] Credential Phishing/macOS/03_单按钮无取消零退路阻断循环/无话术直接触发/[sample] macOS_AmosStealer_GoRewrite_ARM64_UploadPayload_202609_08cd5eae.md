# [sample] macOS 2026-09 Go 语言重写版 AmosStealer Apple Silicon ARM64 假系统密码框窃密实样

* **攻击类型**：凭据钓鱼（密码框诱导）· macOS Go 原生二进制调用 `osascript` 伪造系统授权/密码模态框并结合 `dscl` 本地验密窃密
* **活跃时间与地区**：2026-09-07 首次捕获（MalwareBazaar 实时在野样本）；未披露具体国家/地区与感染人数（同日配对捕获 `amd64` 变种 `37fab7b8`）。
* **涉事软件与样本**：
  * 恶意家族：`AmosStealer (Go-Rewrite)` / `AMOS (AtomicStealer)`
  * 交付文件名与结构：`arm64`（64 位 Apple Silicon ARM64 Go 编译 Mach-O 可执行文件，magic `0xcffaedfe`，实测大小 `6,087,346` 字节 / 约 5.94 MB）
  * 签名与系统框架：ad-hoc 自签名（`signing_id`: `a.out`，`entitlements: []`，无合法 Apple 商业签名）；链接 `CoreFoundation` 与 `Security.framework`
  * C2 与外联端点：`hxxp://107[.]189[.]27[.]223:4111/uploadPayload`（同日 `amd64` 变种 `37fab7b8` 对应 `hxxp://107[.]189[.]27[.]46:4111/upload`）；公网 IP 查询端点 `hxxps://api[.]ipify[.]org/?format=json`、`hxxps://freeipapi[.]com/api/json/failed`
  * 样本 SHA-256：`08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_(Go-Rewrite)_08cd5eaea6bf_08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_(Go-Rewrite)_08cd5eaea6bfa06c.macho`（归档留存路径：`corpus/samples/unpacked/08cd5eaea6bfa06c/08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无签名 Go 二进制投递与运行环境探测

* **行为序列与强迫交互**：
  1. 攻击者通过前置 ClickFix 终端命令或无签名镜像将单个 5.94 MB Apple Silicon 原生 Go Mach-O 可执行文件（`arm64`）投递至目标 Mac，无外层 DMG 容器包裹，以常规应用或工具名义触发执行。
  2. 该二进制采用 `a.out` ad-hoc 签名，未经过 Apple 商业公证；启动后在后台调用 `_ptrace`、`_sysctl` 与 `_sysctlbyname` 开展反调试检测及运行环境探测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：调用 `osascript` 弹出高仿系统密码框并循环验密

* **行为序列与强迫交互**：
  1. 恶意 Go 进程直接通过 `_execve` 拉起系统工具 `osascript` 执行 `display dialog`，并开启 `hidden answer` 隐藏口令输入回显，在屏幕前端弹出仿冒 macOS 系统授权风格的模态密码框。
  2. 参照同家族该交互序列，初次弹窗保留「Cancel」与「OK」双按钮以降低用户戒心，但点击取消会被循环拦截并原位重弹。
  3. 用户提交密码后，程序在后台调用 `dscl . authonly` 校验口令真伪；若用户留空或输入虚假密码触发 `dscl auth failed`，弹窗立即切换为报错重试提示态并循环重弹，直至套取真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【实测字节提取对话框文案】**
> * `"Please enter your password."`（请输入您的密码。）
>
> **【同家族伪双按钮与报错重试参照界面文案】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。）
> * `"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 2 实景（同序列真实界面参照）：伪双按钮（Cancel / OK）高仿 macOS 系统授权弹窗初态，提示系统驱动请求更改并诱导输入开机密码](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同序列真实界面参照）：经本地 dscl 校验失败后切换至 Incorrect password. Please try again. (4/10) 递进报错重输提示框，迫使用户交出真实开机口令](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 3：系统设置 / FDA 权限诱导与本机敏感数据横扫

* **行为序列与强迫交互**：
  1. 获取开机密码后，配合系统设置 / 完全磁盘访问（FDA）权限诱导，遍历受害者用户 `profiles` 目录。
  2. 集中搜刮 Safari、Chrome 浏览器凭据、Apple Notes（`NotesV7`）、系统钥匙串条目、加密货币钱包及开发/云凭据数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：公网 IP 侦察与窃密载荷外传

* **行为序列与强迫交互**：
  1. 向 `hxxps://api[.]ipify[.]org/?format=json` 及 `hxxps://freeipapi[.]com/api/json/failed` 发起请求，获取受害者出口公网 IP 完成主机标记。
  2. 将打包后的凭据与钱包数据通过 HTTP POST 上传至硬编码裸 IP C2 端点 `hxxp://107[.]189[.]27[.]223:4111/uploadPayload`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨架构 Go 重写与字符串池稀疏对抗**：本样本为 64 位 Apple Silicon 原生 Go Mach-O（magic `0xcffaedfe`，`6,087,346` 字节），同日配对释放 `amd64` 变种 `37fab7b8`，表明 AMOS 在 2026 年下半年演化出 C++ 与 Go 并行双支线。Go 静态编译合并字符串池使得常规字符串扫描较为稀疏（基础提取仅见 180 条常规串及 `/System/Library/Frameworks/Security[.]framework/...` 引用，可打印字符比率 `0.151`），借此规避传统明文关键字特征匹配。
* **符号表、签名与深层明文锚点**：
  * `code_sig = {signed: true, adhoc: true, signing_id: "a.out", entitlements: []}`；导入符号 `[_execve, _ptrace, _sysctl, _sysctlbyname]`，链接 `[CoreFoundation, Security]` 框架。
  * 深层二进制字符串实测提取到假密码框原语 `display dialog`、`hidden answer`、`Please enter your password.`，本地口令验证逻辑 `authonly` 及 `dscl auth failed (Stderr: %s): %v ... failed to run dscl command`，以及网络 IOC `hxxp://107[.]189[.]27[.]223:4111/uploadPayload`、`hxxps://api[.]ipify[.]org/?format=json`、`hxxps://freeipapi[.]com/api/json/failed`。
  * **静态还原边界**：弹窗文案、本地 `dscl` 校验报错及 C2 上传端点均为二进制字符串直接提取结果；受 Go 运行时字符串池布局限制，假弹窗完整窗口标题与双按钮排布无法从静态文本逐字复原，相关视觉呈现参照同序列实测界面。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为 MalwareBazaar 实时在野单包实样逆向分析档案；关联父级事件：`[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发`）。
* **真实下载样本**：
  * [MalwareBazaar 样本页面（SHA-256: 08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd）](https://bazaar.abuse.ch/sample/08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd/)
  * 完整 SHA-256：`08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_(Go-Rewrite)_08cd5eaea6bf_08cd5eaea6bfa06c4ab0d7f559008c57694c7c7edf3e5706cc50c37a282723bd.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_(Go-Rewrite)_08cd5eaea6bfa06c.macho`
