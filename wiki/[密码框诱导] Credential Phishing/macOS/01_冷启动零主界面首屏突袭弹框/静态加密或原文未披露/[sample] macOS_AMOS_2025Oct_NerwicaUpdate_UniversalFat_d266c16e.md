# [sample] macOS_AMOS_2025Oct_NerwicaUpdate_UniversalFat_d266c16e（2025-10-09 AMOS 被黑站点 nerwica[.]org 投递 update 双架构实样）

* **攻击类型**：密码框诱导（macOS 假系统模态密码框）· 被黑站点水坑投递 + 无明文双架构载荷窃密
* **活跃时间与地区**：2025-10-09 首次捕获 · 经波兰语被黑健康论坛 `nerwica[.]org` 分发 · 面向 macOS Intel (`x86_64`) 与 Apple Silicon (`arm64`) 双架构用户（波兰语区水坑引流，未披露具体感染人数与涉案金额）
* **涉事软件与样本**：
  * **伪装交付文件名**：`update`（479,320 字节，裸 Universal Fat Mach-O，无 DMG/PKG 外层容器）
  * **恶意家族**：`AMOS`（`Atomic macOS Stealer` / `AmosStealer`）
  * **涉事分发站点**：波兰语被黑健康论坛 `nerwica[.]org`（MalwareBazaar 情报标签：`AMOS`、`AmosStealer`、`macho`、`nerwica.org`）
  * **签名与标识**：静态二进制未检出开发者证书链与公证信息（`certs=[]`、`entitlements=[]`；外部情报记录其采用 Ad-Hoc 临时签名，CodeSign ID 伪装为 `setup`）
  * **高危能力与 API**：导入 `_system`（`libSystem` 命令执行入口，可派生 `osascript` / shell 子进程）；同家族动态窃密覆盖系统密码、macOS 钥匙串、浏览器凭据与加密钱包
  * **样本 SHA-256**：`d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694`
  * **归档包 SHA-256**：`e56f9e588453decc2b8d0e152d40698ab8f23976279dc9e2e83e16064e107bad`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_d266c16e4cb4_d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_d266c16e4cb401f0.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被黑站点水坑接触与假更新投递

* **行为序列与强迫交互**：
  1. 攻击者利用波兰语健康论坛 `nerwica[.]org` 的被黑站点入口实施水坑分发，以软件或浏览器/系统组件「更新」为名向访问者投递名为 `update` 的恶意载荷。
  2. 该样本直接以 479,320 字节的裸 Universal Fat Mach-O 可执行文件形式交付，未封装在 `.dmg` 磁盘映像或 `.pkg` 安装包内，覆盖 `x86_64` 与 `arm64` 双架构 Mac 设备。
* **真实诱骗原话 / 界面文案**：原文未披露被黑站点页面的具体文字话术。

#### 阶段 2：无公证二进制侧载与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 载荷静态侧无任何 Apple 开发者证书与官方公证链（`certs=[]`、`entitlements=[]`），正常双击会受 macOS Gatekeeper 限制。
  2. 攻击链利用文件名 `update` 及 `setup` 伪装标识降低用户警觉，依赖受害者通过右键「打开」或终端移除隔离属性（如 `xattr -d com.apple.quarantine`）手动放行执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

#### 阶段 3：前置系统模态假密码框强迫索密

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族行为序列，进程启动后在展示任何真实应用主界面之前，即通过 `_system` 派生 `osascript`（`display dialog ... with hidden answer`）或原生 `NSAlert` + `NSSecureTextField` 弹出高度仿冒 `System Preferences`（系统偏好设置）或系统更新的模态密码框。
  2. 弹窗以安装初始化、更新授权或安全组件校验为借口要求输入 macOS 开机/管理员密码，用户提交后口令明文落入进程内存并经管道传递至后续提权与校验命令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 启动/安装首屏即弹出模态口令框，借浏览器或系统更新初始化、安装组件校验名义要求用户输入 macOS 登录/管理员密码以允许继续操作（本样本二进制静态明文已被剥离，以下配图为同家族序列真实系统权限密码框界面参照）。
>
> **【同家族序列参照界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同家族序列真实界面参照）：AMOS 在展示任何真实应用主界面之前先行弹出灰色系统样式模态口令框，附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为隐藏回显密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：本地提权验密、钥匙串与钱包窃密外传

* **行为序列与强迫交互**：
  1. 获取用户密码后，恶意程序通过 `_system` 派生的 shell 子进程执行 `dscl` / `sudo -S` 校验口令有效性。
  2. 随后调用 `security` 命令（如 `security find-generic-password`）提取 macOS 钥匙串（`login.keychain-db`）凭据，并遍历浏览器配置文件（`Login Data`、`Cookies`）与加密货币钱包扩展目录。
  3. 所有敏感数据打包压缩为归档文件后，经 HTTPS POST 外传至 C2 服务器或 Telegram Bot 接口；在 `AMOS` 2025 演进分支中还会投放 `LaunchAgent` 实现持久化驻留（本样本静态层未暴露明文持久化配置与 C2 地址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：假「版本不兼容/缺少组件」报错退场掩护

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族退场掩护序列，在后台完成钥匙串与钱包数据打包外传后，前台故意弹出伪造的兼容性错误提示，假装软件因缺少组件或扩展而无法在当前 Mac 上运行。
  2. 借此诱导受害者认为程序只是损坏或版本不匹配并自行关闭窗口，从而掩盖后台已静默完成凭据收割的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族序列参照界面文案】**
> * `"Please click the ▶ button on the top bar to continue. The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the \"Compatibility Wizard\" with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“请点击顶栏的 ▶ 按钮继续。由于兼容性问题无法打开该文件，这通常发生在缺少所需组件或扩展时。使用 ▶（或 ⌘+R）启动‘兼容性向导’将解决该问题，它将自动安装最新组件和所需扩展。”）

![阶段 5 实景（同家族序列真实界面参照）：后台窃密完成后前台弹出白底假兼容性报错页面，顶部提示点击顶栏按钮继续，正文称文件因缺少组件或扩展无法打开并引导按快捷键启动 Compatibility Wizard，页面无实体按钮](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构格式与文件头**：Universal Fat Mach-O（魔数 `0xcafebabe00000002`），同时包含 `x86_64` 与 `arm64` 两个架构切片；文件总体积 `479,320` 字节，`ncmds = 17`，`LC_SYMTAB sym_count = 31`。
* **导入符号表特征**：`api_symbols` 仅提取出 `_system`（`libSystem` 系统命令执行接口），用于派生 `osascript` 弹窗与后续 shell 窃密指令链。
* **代码签名与元数据状态**：静态解析显示 `signed = false`、`adhoc = false`、`certs = []`、`entitlements = []`，无任何 Apple 开发者证书或公证票据（外部情报标注其交付侧 `CodeSign ID` 为 `setup`）。
* **静态全量剥离与高频变体对抗**：二进制内 `high_value_strings = []`、`urls = []`、`objc_classes = []`、`objc_methods = []`，完全脱去明文弹窗文案、窃密路径与 C2 域名，推测通过编译期字符串加密或剥离处理规避静态特征匹配；与同系列 3.28 MB 变体（`e52dd701`）对比可见，攻击者服务端支持按次动态生成不同体积与标识符（`setup` 与 `bigdeals`）的双架构载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地捕获样本与 MalwareBazaar 情报归档整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[AMOS `d266c16e4cb401f0` 样本页](https://bazaar.abuse.ch/sample/d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694/)
  * 样本 SHA-256：`d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694`（加密归档包 SHA-256：`e56f9e588453decc2b8d0e152d40698ab8f23976279dc9e2e83e16064e107bad`）
  * 本地总库加密包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_d266c16e4cb4_d266c16e4cb401f00ce3df5860d06e80819821085dce3a7c76edc74c40356694.zip`
  * 本地总库解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_d266c16e4cb401f0.macho`
