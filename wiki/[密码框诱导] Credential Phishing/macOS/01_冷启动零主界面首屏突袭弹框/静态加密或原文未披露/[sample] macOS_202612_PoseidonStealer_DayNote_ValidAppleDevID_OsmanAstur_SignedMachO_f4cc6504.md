# [sample] macOS 2026-12-06 Poseidon Stealer 携带有效 Apple 开发者签名伪装笔记应用 DayNote 实样

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 合法开发者签名滥用绕过 Gatekeeper、笔记应用 `DayNote` 伪装投递、`/tmp` 临时脚本落地、前置模态假密码框索密与钥匙串钱包窃取
* **活跃时间与地区**：2026 年 12 月 6 日（MalwareBazaar 实时捕获） · macOS 桌面平台（未限定特定地区） · 原旧档案未披露具体感染数量与涉案总金额
* **涉事软件与样本**：原始载荷 `daynote_daynote_f4cc6504711e.macho`（`170,032` 字节双架构 `x86_64`+`arm64` Mach-O）；伪装应用与标识 `studio.daynote.app`（`DayNote` 笔记应用 / `Library/Application Support/DayNote`）；有效 Apple 代码签名链 `Apple Root CA` → `Developer ID Certification Authority` → `Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`（`adhoc=false`，`entitlements=[]`，含 `ocsp.apple.com/ocsp03-devid06` 及 `crl.apple.com/timestamp.crl`）；恶意家族 `PoseidonStealer`（`PoseidonStealer-AppleDevID-MachO`）；临时落盘路径 `/tmp/daynote-helper-run.sh`；SHA-256 `f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-AppleDevID-MachO_f4cc6504711e_f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-AppleDevID-MachO_f4cc6504711e4c7b.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充笔记应用 `DayNote` 投递并凭有效 Apple Developer ID 穿透 Gatekeeper

* **行为序列与强迫交互**：
  1. 攻击者将 170 KB 双架构 `Poseidon Stealer` 载荷伪装为笔记软件 `DayNote`（签名标识 `studio.daynote.app`）向 macOS 用户分发。
  2. 样本携带真实有效的苹果开发者证书签名（`Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`），使系统 Gatekeeper 首次启动校验直接通过，无需诱导用户右键“仍要打开”即可零拦截运行，在无需额外 entitlements 的前提下进入后续执行阶段。
* **真实诱骗原话 / 界面文案**：原文与静态样本未提取到前置下载页文案；有效 Apple Developer ID 签名核验穿透 Gatekeeper 的典型界面参见下方参照图。

![阶段 1 实景（同行为序列签名准入参照）：持有有效 Apple Developer ID 签名链且无拦截通过 Gatekeeper 核验的界面示例](../../../../assets/samples/macos/ref_lab_objsee_valid_apple_devid_signed.png)

#### 阶段 2：`/tmp` 脚本执行与启动前置模态假密码框索密

* **行为序列与强迫交互**：
  1. 既有静态分析记录显示，程序通过清洗回车符将脚本写入 `${TMPDIR:-/tmp}/daynote-helper-run.sh`，授予可执行权限（`chmod +x`）并交由 `exec /bin/zsh` 执行；本地符号表同步证实二进制导入 `_OBJC_CLASS_$_NSTask` 与 `launchAndReturnError:`、`setStandardError:`，具备派生外部 shell 或 `osascript` 的完整能力。
  2. 依 `Poseidon Stealer` 同家族行为，进程在后台或无主窗口状态下弹出高仿 macOS 系统密码框，以验证身份或初始化软件组件为由索要用户开机登录密码。
* **真实诱骗原话 / 界面文案**：本样本行为字符串经过编译期加密，弹窗逐字文案不可静态直读；同家族前置 `System Preferences` 模态密码框实测文案参见下方参照图。

> **【同家族前置模态索密参照界面实景文案（见图 2）】**
> * 弹窗提示：`"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * 辅助说明：`"Type your password to allow this."`（键入您的密码以允许此操作。）
> * 输入框占位符与按钮：`"Password"`（密码） / `"OK"`（好）

![阶段 2 实景（同家族同行为序列参照）：灰色系统弹窗配橙色挂锁图标的 System Preferences 模态密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：文件与凭据窃密封装外传及假损坏尾窗退场掩护

* **行为序列与强迫交互**：
  1. 二进制导入 `_OBJC_CLASS_$_NSWorkspace` 以及 `stringWithContentsOfFile:encoding:error:`、`JSONObjectWithData:options:error:`、`writeToFile:atomically:encoding:error:` 等 Objective-C 方法，用于读取本地敏感文件、JSON 封装与暂存，配合同家族逻辑收割 Keychain、浏览器凭据、加密钱包及文本文件后外传至控制端。
  2. 收割结束后，同行为序列样本会于前台弹出伪造的“应用已损坏、建议推出磁盘映像”警告弹窗，诱导用户自行清理载体并掩盖后台窃密。
* **真实诱骗原话 / 界面文案**：本样本静态二进制未明文暴露 C2 与尾窗报错文案；同行为序列退场掩护报错窗实景文案参见下方参照图。

> **【同行为序列退场掩护参照界面实景文案（见图 3）】**
> * 报错主标题：`"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。）
> * 辅助说明：`"This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像“TinkaOTP.dmg”上。Chrome 于今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。）
> * 按钮选项：`"Eject Disk Image"`（推出磁盘映像） / `"Cancel"`（取消）

![阶段 3 实景（同行为序列参照）：伪造应用损坏与建议推出磁盘映像的系统警告尾窗](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与 Apple Developer ID 代码签名链**：
  * 双架构（`x86_64` + `arm64`）Mach-O，体积 `170,032` 字节，含 `22` 条加载命令与 `50` 个符号，无 Go/Rust 运行时特征。
  * `CodeDirectory` 实测：`signed=true`、`adhoc=false`、`signing_id=studio.daynote.app`、`entitlements=[]`；签名证书为 `Developer ID Application: OSMAN ASTUR (8T6UCTT38A)`，证书链包含 `Developer ID Certification Authority` 与 `Apple Root CA`，二进制明文可见 Apple CRL/OCSP 吊销校验端点（`hxxp://crl[.]apple[.]com/timestamp[.]crl0`、`hxxp://ocsp[.]apple[.]com/ocsp03-devid060`）。
* **Objective-C 进程派生与文件处理符号**：
  * 导入类：`_OBJC_CLASS_$_NSTask`、`_OBJC_CLASS_$_NSWorkspace`。
  * ObjC 方法选择器：`launchAndReturnError:`、`setStandardError:`、`writeToFile:atomically:encoding:error:`、`JSONObjectWithData:options:error:`、`stringWithContentsOfFile:encoding:error:`。
* **既有脚本落地记录与静态可见性边界**：
  * 既有静态取证记录的 `/tmp` 脚本执行原语如下：
    ```sh
    tmp='${TMPDIR:-/tmp}/daynote-helper-run[.]sh'
    /usr/bin/tr -d '\r' < '$1' > '$tmp' && /bin/chmod +x '$tmp' && cd '$2' && exec /bin/z
    ```
  * 在对压缩段与通用可读字符串表进行的直接扫描中，明文主要呈现 Apple 证书链与 plist 片段（`printable_ratio=0.001`），核心行为字符串与 C2 端点在编译期经过加密封装，假密码框逐字文案与实际外传域名需依托动态沙箱运行确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本归档（daynote_daynote_f4cc6504711e.macho）](https://bazaar.abuse.ch/sample/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6](https://bazaar.abuse.ch/sample/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6)
  * SHA-256：`f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/PoseidonStealer-AppleDevID-MachO_f4cc6504711e_f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/PoseidonStealer-AppleDevID-MachO_f4cc6504711e4c7b.macho`
  * 本地归档实样路径：`corpus/samples/unpacked/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.macho`、`corpus/samples/raw/f4cc6504711e4c7b/f4cc6504711e4c7be6f140f1ed4031dbb5d7c1d028c6fc23dc2b6a223c2901e6.zip`
