# [sample] macOS_AMOS_20261206_48MB_Base64Padded_UniversalFat_b6fb9958（2026-12-06 AMOS 4.81 MB Base64 高熵加密块填充双架构实样）

* **攻击类型**：密码框诱导（macOS 假系统模态密码框）· 高熵 Base64 密文块填充对抗双架构窃密木马
* **活跃时间与地区**：2026-12-06 首次捕获 · 面向 macOS Intel (`x86_64`) 与 Apple Silicon (`arm64`) 双架构用户 · 实测样本大小 `4,923,424` 字节（4.81 MB，较 4 天前 706 KB 紧凑版 `6cbcd5c5` 体积增长 6.8 倍；未披露具体感染量与涉案金额）
* **涉事软件与样本**：
  * **原始交付文件名**：`macho_b6fb99589ce2.bin`（4,923,424 字节，Universal Fat Mach-O）
  * **恶意家族**：`AMOS`（`Atomic macOS Stealer`）
  * **签名与标识**：Ad-Hoc 自签标识 `signing_id = "watchdafd3"`（`signed = true`、`adhoc = true`、`certs = []`、`entitlements = []`，无开发者证书与 Apple 公证链）
  * **链接框架**：`CoreGraphics`
  * **高危能力与对抗特征**：数据段高密度填充 90–130 字符定长 Base64 密文块包裹二阶段载荷或配置；同家族动态行为包含内存解码后弹出假系统密码框、窃取钥匙串、浏览器会话及加密钱包
  * **样本 SHA-256**：`b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_b6fb99589ce2_b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_b6fb99589ce2ae4d.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置引流与大容量加密填充载荷投递

* **行为序列与强迫交互**：
  1. 攻击者结合前置 ClickFix 诱骗或假工具安装镜像投递 `4,923,424` 字节（4.81 MB）的 `AMOS` Universal Fat Mach-O 变种。
  2. 载荷内部填充大量高熵 Base64 加密块以撑大体量并稀释静态特征密度，规避常规静态特征检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Ad-Hoc 随机签名与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 二进制仅携带自签随机标识 `watchdafd3`（`adhoc = true`），无有效开发者证书链与 Entitlements，触发 macOS Gatekeeper 未验证开发者告警。
  2. 攻击流程诱导受害者通过右键「仍要打开」等方式手动绕过 Gatekeeper 限制启动程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：内存解码与前置假系统模态密码框索密

* **行为序列与强迫交互**：
  1. 启动后在内存中对填充的 Base64 密文块进行解码，恢复二阶段执行脚本与配置清单（静态层因加密遮蔽而无法直接读取明文）。
  2. 依据 `AMOS` 同家族动态行为序列，随即在展示正常主界面前弹出假冒 `System Preferences`（系统设置）的原生隐藏回显密码框，诱导用户输入 macOS 登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 内存解码 Base64 加密载荷后启动标准隐藏回显系统密码框，借系统设置或更新授权名义索取用户开机登录密码（本样本静态字串均为加密 Base64 块，以下配图为同家族序列真实系统权限密码框界面参照）。
>
> **【同家族序列参照界面文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。输入您的密码以允许此操作。”）

![阶段 3 实景（同家族序列真实界面参照）：AMOS 在展示任何真实应用主界面之前先行弹出灰色系统样式模态口令框，附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为隐藏回显密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串、浏览器会话与钱包窃密外传

* **行为序列与强迫交互**：
  1. 获取用户口令后，依据 `AMOS` 同家族链路调用 `dscl` / `security` 验证并提取系统钥匙串凭据，遍历浏览器会话数据与加密货币钱包目录。
  2. 所链接的 `CoreGraphics` 框架另反映其具备潜在屏幕/图形上下文交互与采集能力；收集完成后打包经 HTTPS 外传至 C2 或 Telegram Bot，并可能部署 `LaunchAgent` 持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：假「应用已损坏建议推出映像」报错尾窗退场掩护

* **行为序列与强迫交互**：
  1. 依据 `AMOS` 同家族退场掩护序列，在后台凭据与钱包收割完毕后，前台主动弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」警告窗口。
  2. 诱导受害者自行点击推出映像并放弃继续排查，从而掩盖后台已完成静默窃密的事实。
* **真实诱骗原话 / 界面文案**：

> **【同家族序列参照界面文案（参照样本 TinkaOTP 实拍）】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image. This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（“‘TinkaOTP’已损坏且无法打开。你应该推出该磁盘映像。此项目位于磁盘映像‘TinkaOTP.dmg’中。Chrome 于今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。”）

![阶段 5 实景（同家族序列真实界面参照）：深色系统警告弹窗，附黄色叹号三角图标，伪造提示应用已损坏且无法打开并建议推出磁盘映像，底部提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 双架构结构**：Universal Fat Mach-O（魔数 `0xcafebabe`），`archs = [x86_64, arm64]`，文件大小 `4,923,424` 字节，`ncmds = 18`，`LC_SYMTAB sym_count = 75`。
* **代码签名与框架链接**：`code_sig` 显示 `signed = true`、`adhoc = true`、`signing_id = "watchdafd3"`、`entitlements = []`、`certs = []`；链接系统框架 `CoreGraphics`。
* **高熵 Base64 密文块群聚对抗**：`printable_ratio` 仅 `0.001`，`api_symbols = []`、`objc_classes = []`、`objc_methods = []`、`high_value_strings = []`、`urls = []`；数据段连续排布 17,053 条抽样中的大量 90–130 字符定长高熵 Base64 字符串（如 `+3gKEm00KF3C...`、`0OyCUFRrKbTH...`、`uWat/71d5uGq/g5VS3iRyDnnraeKSMfT7NF2JBASHDh7ok+reL3nHb0+bBc7FKzTk18rL`），替代明文 AppleScript 与 C2 路径，静态关键词几乎归零。
* **同家族体量膨胀谱系**：在同类变体中呈现 `706 KB (6cbcd5c5) -> 4.81 MB (b6fb9958) -> 15.55 MB (5d522023)` 的动态加密块/垃圾块膨胀趋势。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本档案基于本地捕获样本与 MalwareBazaar 情报归档整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：[AMOS `b6fb99589ce2ae4d` 样本页](https://bazaar.abuse.ch/sample/b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558/)
  * 样本 SHA-256：`b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558`
  * 本地总库加密包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS_b6fb99589ce2_b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip`
  * 本地总库解包载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS_b6fb99589ce2ae4d.macho`
