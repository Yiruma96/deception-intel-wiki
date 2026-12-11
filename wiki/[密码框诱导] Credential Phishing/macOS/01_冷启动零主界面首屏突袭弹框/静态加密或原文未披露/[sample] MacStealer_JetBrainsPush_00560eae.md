# [sample] MacStealer_JetBrainsPush_00560eae（冒充 `io.jetbrains.push` 开发者组件的 Universal Fat 全加密窃密载荷实样剖析）

* **攻击类型**：密码框诱导（Credential Phishing） · 冒充 JetBrains 开发者推送标识 `io.jetbrains.push` 的 Ad-Hoc 签名 Universal Fat 载荷（编译期全字符串加密 + 同族前置索密与假损坏退场序列）
* **活跃时间与地区**：MalwareBazaar 历史在野样本池 · 面向 macOS 开发者终端（未限定特定国家或地区；单包实样档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **伪装标识与家族**：CodeDirectory 签名标识伪造为 `io.jetbrains.push`（`adhoc=true`，无任何 JetBrains 合法证书链） · 所属家族 `MacStealer-DevTarget`
  * **载荷形态与体积**：`Mach-O Universal Fat`（含 `x86_64` 与 `arm64` 双架构，魔数 `cafebabe00000002`；ZIP 归档体积 `848,029` 字节，解压后内层 Mach-O 实测 `1,232,048` 字节 / 约 1.2 MB）
  * **静态加密特征**：全字符串表编译期加密，仅残留单条高熵 Base64 样不可读加密载荷（`3DsU1KWas2OyuF2i…H64sDn6ty`），外部导入仅 `_system`
  * **核心载荷 SHA-256**：`00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa`（外层 ZIP 归档 SHA-256：`55080940a9d08beeb13f25bccda49ee9f3763c80ac2db35e85a50363327ab160`）
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-DevTarget_00560eaec8e7_00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip`
    * 脱壳载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-DevTarget_00560eaec8e7b170.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向开发者生态的品牌标识伪装与投递

* **行为序列与强迫交互**：
  1. 攻击者将双架构 `Universal Fat` Mach-O（`x86_64` + `arm64`）随破解版 IDE / Toolbox 更新包或伪造开发者安装引导投递给 macOS 开发者。
  2. 载荷在 `code_sig` 中将 `signing_id` 伪造为知名开发工具厂商标识 `io.jetbrains.push`，但签名属性为 `adhoc=true` 且无任何证书链（`certs=[]`），借此利用开发者对官方更新组件的习惯性信任。
* **真实诱骗原话 / 界面文案**：本样本二进制静态字节中未包含投递网页原文。

#### 阶段 2：极简符号与全加密高熵载荷运行期解密（含同序列终端引导参考）

* **行为序列与强迫交互**：
  1. 1.23 MB 双架构 Mach-O 仅链接 `CoreFoundation`、`libSystem.B.dylib` 与 `libc++.1.dylib`，且 `objc_classes=[]`、`objc_methods=[]`，全部 `38` 个符号中外部函数仅导入 `_system`（`libc`），静态文本区仅剩单条高熵加密字符串。
  2. 运行时，程序在内存中解密该高熵载荷并拼接 shell 指令通过 `_system` 执行；在同族面向开发者的投递场景中，亦常配合终端命令复制粘贴指引拉起本地安装器确认弹窗。
* **真实诱骗原话 / 界面文案**：

> **【同族面向开发者终端安装引导参考文案（提取自 Jamf 实测界面参照图）】**
> * `"Installation via Terminal command"`（通过终端命令安装）
> * `"1. Copy the installation command above."`（1. 复制上方安装命令。）
> * `"2. Open the terminal on your device and paste the command, then press the \"Return\" button."`（2. 在您的设备上打开终端并粘贴命令，然后按“Return”键。）
> * `"3. Enter your device password and confirm the installation."`（3. 输入您的设备密码并确认安装。）
> * 前景提示弹窗：`"Installer"` / `"Installer wants to make changes. Enter your password to allow this."`（“安装程序”想要进行更改。输入您的密码以允许此操作。）

![阶段 2 实景（同序列参考 · 开发者终端安装引导）：伪装终端命令行安装页面叠加 Terminal 与 Installer 密码确认弹窗（画面实景：浏览器页展示“Installation via Terminal command”三步指引，前景 Terminal 窗口运行 base64 解码管道命令并弹出黄色三角警告“Installer wants to make changes. Enter your password to allow this.”弹窗与 Continue 按钮）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 3：前置模态假系统密码框索取开发者口令（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 本样本因字符串全加密而在静态字节中不可直读 UI 文本；依据 `MacStealer-DevTarget` 同族动态行为链，载荷解密后在展示任何正常界面前即弹出模态假系统密码框，冒充系统偏好设置或 IDE 更新授权索取 macOS 登录密码。
  2. 受害者输入密码并点击确认后，载荷获得解锁钥匙串与读取开发者敏感凭据的口令条件。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列实景参照图）】**
> * 前置模态索密框：`"System Preferences wants to make changes."`（“系统偏好设置”想要进行更改。） / `"Type your password to allow this."`（键入您的密码以允许此操作。）

![阶段 3 实景（同序列参考 · 前置模态索密态）：System Preferences 风格模态密码弹窗（画面实景：灰色系统弹窗，橙色挂锁图标旁提示“System Preferences wants to make changes.”与“Type your password to allow this.”，下方为 Password 输入框与单个 OK 按钮）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：开发者凭据窃取与「应用已损坏建议推出映像」伪造告警退场（同序列动态行为参考）

* **行为序列与强迫交互**：
  1. 同族载荷解密执行后重点搜集开发者本机钥匙串、SSH/Git 凭据、浏览器 Cookie 与钱包数据并外传（具体 C2 端点封装在加密载荷内，静态不可见）。
  2. 窃密完毕后，同序列变体常主动弹出高仿 macOS Gatekeeper 的「应用已损坏且无法打开，建议推出磁盘映像」伪造警告弹窗，诱使受害者自行点击 `Eject Disk Image` 清理挂载镜像，从而掩盖后台已完成静默窃密的事实。
* **真实诱骗原话 / 界面文案**：

> **【同族同序列参考界面文案（提取自同行为序列假损坏退场参照图）】**
> * 假损坏告警弹窗：`"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出该磁盘映像。） / `"This item is on the disk image "TinkaOTP.dmg". Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像“TinkaOTP.dmg”上。Chrome 今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。）

![阶段 4 实景（同序列参考 · 伪造损坏告警退场掩护）：窃密完毕后弹出伪造磁盘映像损坏提示诱导用户自行推出 DMG（画面实景：深色系统警告框，黄色感叹号图标旁提示““TinkaOTP” is damaged and can't be opened. You should eject the disk image.”并注明“This item is on the disk image "TinkaOTP.dmg". Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com.”，附 Eject Disk Image 与 Cancel 按钮）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 结构与体积核验**：
  * 外层归档 `55080940a9d08beeb13f25bccda49ee9f3763c80ac2db35e85a50363327ab160` 体积为 `848,029` 字节（内含 1 个成员）；解包后内层 `00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho` 实测为 `1,232,048` 字节（约 1.2 MB），魔数 `cafebabe00000002`（涵盖 `x86_64` 与 `arm64` 双架构的 Universal Fat Mach-O）。
* **伪造品牌签名标识与编译期全加密特征**：
  * CodeDirectory `signing_id` 伪填为 `io.jetbrains.push`，但实测呈 Ad-Hoc 临时自签状态（`adhoc=true`、`entitlements=[]`、`certs=[]` 无签名证书链），与 JetBrains 官方公证签发证书链直接冲突。
  * 二进制共计 `18 ncmds`、`38` 个符号，仅链接 `CoreFoundation`、`libSystem.B.dylib` 与 `libc++.1.dylib`，无 Objective-C 类/方法（`objc_classes=[]`、`objc_methods=[]`）。
  * 外部函数仅导入 `_system`，静态明文表中仅残留单条高熵 Base64 样不可读字符串，确认全部有效载荷、C2 与弹窗逻辑均处于编译期加密状态：
    ```text
    3DsU1KWas2OyuF2i…H64sDn6ty
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件归档：`wiki/[密码框诱导] Credential Phishing/[密码框诱导] Credential Phishing.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`
  * 完整 SHA-256：`00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-DevTarget_00560eaec8e7_00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-DevTarget_00560eaec8e7b170.macho`
