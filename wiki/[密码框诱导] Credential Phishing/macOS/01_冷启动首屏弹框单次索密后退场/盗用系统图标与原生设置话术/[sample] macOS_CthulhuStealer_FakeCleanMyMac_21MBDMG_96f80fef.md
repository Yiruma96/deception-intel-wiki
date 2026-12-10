# [sample] macOS_CthulhuStealer_FakeCleanMyMac_21MBDMG_96f80fef（Cthulhu Stealer 仿 CleanMyMac 21.7 MB DMG 实样：引导右键打开绕过 Gatekeeper 与双密码框窃密）

* **攻击类型**：密码框诱导 · 仿冒热门清理工具磁盘映像与连环 `osascript` 假密码框窃密（`Cthulhu-Stealer` MaaS 家族）
* **活跃时间与地区**：流行于 2024–2025 年（本地收录自 `ObjectiveSee_Local` 样本库，归档 `Cthulhu.zip`）；原文未披露具体受害地区及感染量、涉案金额等定量指标。
* **涉事软件与样本**：
  * 伪装应用 / 交付文件：`CleanMyMac.dmg`（归档内路径 `Cthulhu/CleanMyMac.dmg`，冒充 MacPaw 旗下热门清理工具 CleanMyMac 破解版安装包）
  * 恶意家族：`Cthulhu-Stealer`
  * 签名状态：`无代码签名`（解包后 3 个内层 Mach-O 均无代码签名与证书链，`code_sig.signed = false`）
  * 载荷形态与体积：`DMG` 磁盘映像（`21,660,330` 字节 / 约 21.7 MB；解包后含 3 个 Mach-O 切片：`x86_64` × 2 + `arm64`，Go 语言编译并链接 `CoreFoundation`、`Security` 框架及 `sqlite3` 运行时）
  * 外联域名与云探测 URL（实测解包提取）：
    * 第三方文件外传：`hxxps://api[.]gofile[.]io`
    * 地理定位接口：`hxxps://ipinfo[.]io/json`
    * 云元数据与凭证探测：`hxxp://169[.]254[.]169[.]254/latest/meta-data/iam/security-credentials/a`、`hxxps://sts[.]amazonaws[.]com/?Action=AssumeRoleWithWebIdentity`
  * 样本哈希与本地归档：
    * 主载荷 SHA-256：`96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288`
    * 归档包 SHA-256：`0e966edb1734ca086554f74df678058476b799a0eb3ce98918a2d27c6da3d283`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Cthulhu-Stealer_96f80fef3323_Cthulhu.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Cthulhu-Stealer_96f80fef3323e5bc.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒热门工具 DMG 分发与引导右键绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 攻击者通过非官方下载站或钓鱼页分发 21.7 MB（`21,660,330` 字节）的未签名磁盘映像 `CleanMyMac.dmg`，刻意保持接近正版桌面清理软件的体积以打消用户疑虑。
  2. 用户双击挂载 DMG 后，紫色渐变安装背景图清晰展示两步式诱导指令——先在图标上右键点击，再从右键菜单中点击「Open」，以此诱导受害者主动覆盖并绕过 macOS Gatekeeper 对未签名应用的拦截。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 安装背景图英文文案】**
> * `"STEP 1 Right click"`（第一步：右键点击）
> * `"STEP 2 Click \"Open\""`（第二步：点击“打开”）

![图 1：步骤 1（本样本实提载荷前置诱导界面，SHA-256 前缀 `96f80fef3323`）：诱导受害者执行右键打开、终端拖放或快捷键启动以触发后续假密码框（画面实景：紫色渐变DMG安装背景，左右两方框分别标注"STEP 1 Right click"配鼠标图标与"STEP 2 Click 'Open'"配光标图标，中间为空白拖放框）](../../../../assets/samples/macos/96f80fef3323_dmg_background.png)

#### 阶段 2：连续弹出 `System Preferences` 与 MetaMask 双假密码框

* **行为序列与强迫交互**：
  1. 应用被放行启动后，在展示任何真实清理工具主界面之前，样本立即调用 `osascript` 的 `display dialog` 弹出第一阶段假系统密码框：窗口标题伪装为 `"System Preferences"`，配合 `default answer "" with hidden answer` 隐藏输入字符，声称需要更新系统设置以启动应用，诱导用户键入 macOS 开机登录密码。
  2. 紧接着，样本针对性触发第二阶段假密码框，冒充 macOS 系统请求访问 MetaMask 加密钱包，进一步套取钱包解锁口令，形成「系统口令 + 钱包口令」的双重收割。（注：部分静态字节切片因 Go 编译特征未将提示词全部明文落盘，上述两条 `osascript` 原文已从 DMG 解包脚本层实测提取。）
* **真实诱骗原话 / 界面文案**：

> **【本样本实测提取 `osascript` 弹窗原话】**
> * 假系统设置弹窗（标题 `"System Preferences"`）：`"To launch the application, you need to update the system settings... Please enter your password."`（要启动该应用程序，您需要更新系统设置……请输入您的密码。）
> * 假 MetaMask 访问弹窗：`"MacOS wants to access the MetaMask"`（macOS 想要访问 MetaMask）

![图 2：步骤 2（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`Cthulhu-Stealer` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串、钱包与云凭证窃取、Gofile 外传及假损坏退场掩护

* **行为序列与强迫交互**：
  1. 收割密码后，载荷调用 `chainbreaker` 解析 macOS 钥匙串（Keychain），收集 Chrome 浏览器的 `Login Data` 与 `Cookies`、iCloud 凭证、Telegram 会话文件，以及 Electrum、MetaMask、Coinbase 等多款加密钱包目录数据。
  2. 样本同时请求 `ipinfo.io/json` 获取受害主机地理位置，探测 `169.254.169.254` 云元数据及 AWS STS 凭证接口（`AssumeRoleWithWebIdentity`），并借助 `sqlite3` 组件组织本地窃密数据后打包上传至第三方文件托管平台 Gofile（`api.gofile.io`）。
  3. 在同行为序列收割完成后，恶意程序常主动弹出伪造的「应用已损坏且无法打开、建议推出磁盘映像」报错尾窗，诱导用户自行推出 DMG 镜像以掩盖后台静默窃密事实。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段本样本自带退场尾窗的逐字原话；以下参照截图展示同行为序列退场掩护尾窗通用英文界面文案：`"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）。

![图 3：步骤 3（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 解包结构与二进制特征**：
  * 容器体积：`21,660,330` 字节未签名 DMG，解包后内含 3 个无代码签名 Mach-O 切片（`x86_64` × 2 + `arm64`，`code_sig.signed = false`、`sym_count` 为 `18,251` / `18,314`）及多条明文 `osascript` 脚本与 DMG 诱导背景图。
  * 链接框架与运行时：链接 `CoreFoundation` 与 `Security` 框架；二进制符号表包含 Go 运行时与 `sqlite3` 符号（如 `sqlite3[.]SQLiteConn`、`sqlite3[.]SQLiteBackup`）。
* **实测提取的 `osascript` 假密码框脚本片段**：
  ```applescript
  display dialog "To launch the application, you need to update the system settings... Please enter your password." default answer "" with hidden answer -- 窗口标题: "System Preferences"
  display dialog "MacOS wants to access the MetaMask" default answer ""
  ```
* **实测提取的窃密路径与外联 IOC**：
  * 本地敏感目标：`chainbreaker` Keychain 解析、Chrome `Login Data` / `Cookies`、Electrum / MetaMask / Coinbase 钱包目录路径。
  * 网络探测与外传端点：`hxxps://api[.]gofile[.]io`、`hxxps://ipinfo[.]io/json`、`hxxp://169[.]254[.]169[.]254/latest/meta-data/iam/security-credentials/a`、`hxxps://sts[.]amazonaws[.]com/?Action=AssumeRoleWithWebIdentity`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地独立单包实样分析档案，原始归档未附外部网页报道链接（库内关联主事件：`[事件] Cthulhu Stealer冒充CleanMyMac等热门软件磁盘映像引导右键打开并连弹双密码框窃取钥匙串案`）。
* **真实下载样本**：
  * 样本来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`96f80fef3323e5bc0ce067cd7a93b9739174e29f786b09357125550a033b0288`
  * 归档包 SHA-256：`0e966edb1734ca086554f74df678058476b799a0eb3ce98918a2d27c6da3d283`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Cthulhu-Stealer_96f80fef3323_Cthulhu.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Cthulhu-Stealer_96f80fef3323e5bc.dmg`
  * 本地解包实体路径：[CleanMyMac.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/96f80fef3323e5bc/CleanMyMac.dmg)
  * 本地加密归档包（Objective-See，密码 `infect3d`）：[Cthulhu.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Cthulhu.zip)
