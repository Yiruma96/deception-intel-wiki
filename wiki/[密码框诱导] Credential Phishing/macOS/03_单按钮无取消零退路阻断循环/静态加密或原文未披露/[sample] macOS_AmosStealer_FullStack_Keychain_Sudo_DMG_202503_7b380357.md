# [sample] macOS_AmosStealer_FullStack_Keychain_Sudo_DMG_202503_7b380357（2025年3月 AmosStealer 清除隔离属性、假系统密码框与 apikey 鉴权回传全栈 DMG 实样）

* **攻击类型**：密码框诱导 · 伪装安装器 DMG 挂载 + `xattr` 剥离隔离属性绕过 + 无取消键单按钮 `osascript` 死循环索密 + 钱包钥匙串窃取与租户 `apikey` 回传
* **活跃时间与地区**：首次捕获日期 2025-03-20 · 地区未披露 · UDIF DMG 实测体积 `749,425` 字节（731 KB），块级 zlib（`0x80000005`）解包后 `2,435,072` 字节，内含 3 个 Mach-O 切片（`x86_64` ×2 + `arm64`）
* **涉事软件与样本**：关联异常混淆应用包名 `kMDIttion-ple.app`（含 `Electron Framework.fram` 路径特征）；恶意家族 `AmosStealer` / `AMOS (AtomicStealer)`；签名状态：无外部 CA 证书，3 个切片统一采用 Ad-Hoc 签名，CodeDirectory `signing_id` 为 `setup-55554944a39de0d4dce03e5e845d0c0e4c7f4155`（`setup-` 前缀伪装安装程序），携带 Entitlements `com.apple.application-identifier`；C2 通道：`hxxp://85[.]28[.]47[.]mv`、`hxxp://85[.]28[.]47[.]t[.]php?apikey=MTTcrypted`（静态片段末段截断）；样本 SHA-256：`7b380357933497fe52439da94472b6cc7564fe5c852def28d4843c1a15792bcc`；归档 ZIP SHA-256：`82186a692aa975f22320f6ed4763fcd70037a303d505906912c183dd83c6b0d9`；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_7b3803579334_7b380357933497fe52439da94472b6cc7564fe5c852def28d4843c1a15792bcc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_7b380357933497fe.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装桌面应用安装器的 UDIF DMG 投递

* **行为序列与强迫交互**：
  1. 2025-03-20 捕获的 `7b380357` 为 749,425 字节 UDIF（zlib 压缩）磁盘映像，解压后体积达 `2,435,072` 字节，内部提取出混淆应用包名 `kMDIttion-ple.app` 及 `Electron Framework` 级目录路径字符串。
  2. 镜像通过内置背景图与拖拽安装布局，将恶意程序伪装为常规桌面应用安装器诱骗用户挂载打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外部投递来源或页面具体文案。

#### 阶段 2：`setup-` 伪装签名与 `xattr` 主动剥离隔离属性

* **行为序列与强迫交互**：
  1. 载荷内含 3 个 Mach-O 切片，统一采用 `setup-55554944a39de0d4dce03e5e845d0c0e4c7f4155` 作为 Ad-Hoc 签名标识符，以 `setup-` 前缀冒充安装程序，并声明 `com.apple.application-identifier`。
  2. 运行期通过 `_system` 与 `_popen` 执行 shell 命令 `xattr -d com.apple.quarantine`，主动清除下载文件的 macOS 隔离扩展属性以绕过 Gatekeeper 检查，同时伴随 `/Applications` 目录操作与 `rm -rf` 清理链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗文案。

#### 阶段 3：剥离取消键的单按钮 `osascript` 假系统框死循环索密

* **行为序列与强迫交互**：
  1. 载荷解包脚本直接包含 `osascript -e` 调用，高价值字符串中明确保留 `Please enter` 索密提示前缀（因 DMG 分块截断，完整 `display dialog` 原文未在单块明文连续呈现，同序列界面遵循 `AMOS` 单按钮无退路模板）。
  2. 弹出高仿 `System Preferences` 模态密码框并配以橙色系统挂锁图标，彻底剥离 `Cancel` 取消按钮、仅保留单一蓝色 `Continue` 或 `OK` 确认按钮；当用户输入错误口令或未通过本地校验时，即刻原地重弹同款单按钮弹窗形成死循环，迫使受害者交出真实管理员口令。
* **真实诱骗原话 / 界面文案**：

> **【样本静态字符串直出片段】**
> * `"Please enter..."`（请输入……）
>
> **【同序列无取消键单按钮假系统框参考文案】**
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序助手。请输入密码以继续。）
> * 变体文案：`"System Preferences wants to make changes. Type your password to allow this."`（系统偏好设置想要进行更改。输入您的密码以允许此操作。）

![阶段 3 实景（本机实拍 · 同序列无取消键单按钮 `Continue` 框）：System Preferences 灰色弹窗，橙色挂锁图标下提示 "Required Application Helper. Please enter password for continue."，下方为空白密码输入框与单一蓝色 "Continue" 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_step1.png)

![阶段 3 实景（本机实拍 · 同序列无取消键单按钮 `OK` 变体）：灰色系统弹窗，橙色挂锁图标下提示 "System Preferences wants to make changes. Type your password to allow this."，下方设密码输入框与单一 "OK" 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钱包与钥匙串全栈收割及租户 `apikey` 鉴权外传

* **行为序列与强迫交互**：
  1. 结合情报记录与脚本片段，载荷收集系统钥匙串（`keychain`）、`Safari` 浏览器数据，以及 `MetaMask`、`iWallet`、`Exodus`、`Ledger Live`、`Wasabi` 等多款加密货币钱包与桌面框架数据（情报汇总亦提及借所获密码驱动 `sudo` 提权执行高权限操作）。
  2. 随后通过 `curl -s` 将打包窃密数据发送至 `85[.]28[.]47` 网段 C2 接口，并在请求中附带 `apikey=MTTcrypted` 租户密钥参数，供 MaaS 后台统计并区分不同下游推广渠道归属。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 块级解压与切片结构**：原始 UDIF DMG 大小 `749,425` 字节，块类型为 `0x80000005`（zlib 压缩），解包后 `2,435,072` 字节；含 3 个 Mach-O 切片（`x86_64` ×2 + `arm64`）与多段被拆分的 bash/AppleScript 片段。
* **签名与导入符号**：
  * `code_sig`：`{signed: true, adhoc: true, signing_id: "setup-55554944a39de0d4dce03e5e845d0c0e4c7f4155", entitlements: ["com.apple.application-identifier"]}`，无外部证书。
  * 导入符号（三切片一致）：`__ZNSt3__120__throw_system_errorEiPKc`、`_popen`、`_system`。
* **脚本命令、窃密目标与 C2 锚点**：
  * 去隔离与执行命令片段：`xattr -d ... com.apple.quarantine`、`osascript -e`、`curl -s`、`"/Applic... rm -rf"`、`Please enter`
  * 窃密与伪装目标字符串：`keychain`、`Safari`、`MetaMask`、`iWallet`、`Exodus`、`Ledger Live`、`Wasabi`、`Electron Framework.fram`、`kMDIttion-ple.app`
  * 租户鉴权 C2 通道：`hxxp://85[.]28[.]47[.]mv`、`hxxp://85[.]28[.]47[.]t[.]php?apikey=MTTcrypted`（静态提取末段存在截断）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为基于本地实样静态逆向与情报归档的单包案例分析，未附外部网页报告链接）
* **真实下载样本**：
  * 样本来源池：MalwareBazaar
  * 完整 SHA-256：`7b380357933497fe52439da94472b6cc7564fe5c852def28d4843c1a15792bcc`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AmosStealer_7b3803579334_7b380357933497fe52439da94472b6cc7564fe5c852def28d4843c1a15792bcc.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmosStealer_7b380357933497fe.bin`
