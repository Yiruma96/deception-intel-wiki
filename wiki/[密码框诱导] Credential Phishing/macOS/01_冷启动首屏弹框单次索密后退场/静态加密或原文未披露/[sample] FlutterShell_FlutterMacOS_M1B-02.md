# [sample] FlutterShell macOS 双诱饵 DMG 木马（`PDF-Brain` / `PodcastsLounge`）自绘界面与凭据窃取样本剖析

* **攻击类型**：密码框诱导 / 后门投放 · macOS 跨平台 Flutter 自绘框架（Skia Canvas）假认证模态密码框与双诱饵 DMG 投递
* **活跃时间与地区**：2026-12-06（档案分析与样本入库核验时间） · macOS 桌面端用户 · Objective-See macOS 恶意软件库收录样本（归档包 `FlutterShell.zip` 全包 `42,717,036` 字节，含两份诱饵 DMG 载荷与 1 份 104 字节说明文本）
* **涉事软件与样本**：
  * **恶意家族**：`FlutterShell`
  * **双诱饵 DMG 载体**：`PDF-Brain.dmg`（`22.9 MB`，解压后 `29.4 MB`，伪装 PDF 工具）与 `PodcastsLounge.dmg`（`19.9 MB`，解压后 `29.9 MB`，伪装播客播放器）
  * **内层归档登记关联标识**：`CFBundleName = "FlutterMacOS"`、`CFBundleExecutable = "FlutterMacOS"`、`CFBundleIdentifier = "io.flutter.flutter-macos"`（保留引擎默认 Bundle ID）
  * **说明文本与本地核验文件**：`FlutterShell/readme.txt`（`104` 字节，SHA-256 `ee86aa2512779cd21376225670b521c5e8581c260ec87285d10953a25531120d`，内含外链 `hxxps://unit42[.]paloaltonetworks[.]com/flutterbridge-new-fluttershell-backdoor/`）
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FlutterShell_ee86aa251277_FlutterShell.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FlutterShell_ee86aa2512779cd2.txt`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：实用工具双马甲 DMG 投递与身份伪装

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷打包为两款毫无关联的日常实用工具 DMG 镜像——`PDF-Brain.dmg`（伪装 PDF 阅读/处理工具）与 `PodcastsLounge.dmg`（伪装播客客户端），以低敏感品类降低用户的安全戒备。
  2. 受害者下载并打开磁盘映像启动应用，进入应用界面流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动前置自绘认证模态框诱骗输入口令

* **行为序列与强迫交互**：
  1. 根据档案记录的行为序列，应用在展示完整业务内容或打开“受保护 PDF / 付费播客”前，借助内置跨平台 Flutter 自绘框架（`io.flutter.flutter-macos`）或模态窗口（`NSAlert`）弹出伪造认证/解锁弹窗。
  2. 由于画面由 Flutter/Canvas 自主绘制而非完全暴露原生 AppKit `NSTextField` 语义节点，该窗体在原生无障碍控件树中可呈现空文本状态（`text_density = 0`），掩盖后台索密意图。
* **真实诱骗原话 / 界面文案**：

> **【同序列 macOS 模态密码框参照文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。输入密码以允许此操作。）

![阶段 2 实景（同序列机制参照）：macOS 启动或安装前置模态密码框，灰色系统弹窗配橙色挂锁图标，提示「System Preferences wants to make changes. Type your password to allow this.」，下方附密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：假损坏报错退场掩护与后台后门驻留

* **行为序列与强迫交互**：
  1. 凭据收集与后门初始化完成后，同序列 macOS 木马常弹出伪造的“应用程序已损坏、无法打开、建议推出磁盘映像”警告窗口，诱导受害者主动点击 `Eject Disk Image` 推出 DMG，从而掩盖后台已启动的 `FlutterShell` 后门（远程控制、文件窃取与凭据外传）行为。
* **真实诱骗原话 / 界面文案**：

> **【同序列 macOS 假损坏警告参照文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。）

![阶段 3 实景（同序列机制参照）：macOS 假损坏报错退场弹窗，深色警告框带黄色三角叹号图标，提示「“TinkaOTP” is damaged and can’t be opened. You should eject the disk image.」，含「Eject Disk Image」与「Cancel」按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **归档成员结构与静态核验边界**：
  * 本地归档包 `FlutterShell.zip` 解包包含 3 个成员：`FlutterShell/PDF-Brain.dmg`、`FlutterShell/PodcastsLounge.dmg` 以及 `FlutterShell/readme.txt`（`104` 字节，SHA-256 `ee86aa2512779cd21376225670b521c5e8581c260ec87285d10953a25531120d`）。
  * `readme.txt` 明文内容指向 Palo Alto Networks Unit 42 公开报告：`hxxps://unit42[.]paloaltonetworks[.]com/flutterbridge-new-fluttershell-backdoor/`。需客观说明静态分析边界：本地样本库对两份 UDIF DMG 镜像未作进一步挂载解包，因此以下 `Info.plist` 与符号级逆向信息系来自原样本分析档案（编号 `M1B-02`）记录。
* **原档案登记的框架与符号特征**：
  * **未修改框架默认 `Info.plist` 字段**：`CFBundleName = "FlutterMacOS"`、`CFBundleExecutable = "FlutterMacOS"`、`CFBundleIdentifier = "io.flutter.flutter-macos"`（正常商业应用发布前通常会替换为自有反向域名）。
  * **关键 UI 与无障碍桥接符号**：`@_OBJC_CLASS_$_NSAlert`、`flutter::AccessibilityBridgeMac::MacOSEventsFromAXEvent`、`FlutterEngineUpdateAccessibilityFeatures`、`UpdateSemanticsEnabled`、`flutter/accessibility`。在未向系统无障碍暴露语义树或渲染自绘 Canvas 弹窗时，原生无障碍树仅呈现单一空画布容器，导致纯控件树文本采集出现盲区。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42 FlutterShell 后门分析外链记录（源自随包 readme.txt）](hxxps://unit42[.]paloaltonetworks[.]com/flutterbridge-new-fluttershell-backdoor/)
* **真实下载样本**：
  * **SHA-256（随包 `readme.txt` 精确校验值）**：`ee86aa2512779cd21376225670b521c5e8581c260ec87285d10953a25531120d`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FlutterShell_ee86aa251277_FlutterShell.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FlutterShell_ee86aa2512779cd2.txt`
