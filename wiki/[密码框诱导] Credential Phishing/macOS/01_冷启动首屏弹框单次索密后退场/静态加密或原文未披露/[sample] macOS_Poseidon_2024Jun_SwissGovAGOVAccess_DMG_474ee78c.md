# [sample] macOS 平台 PoseidonStealer 定向仿冒瑞士联邦政务电子身份客户端 AGOV-Access.dmg 实样分析

* **攻击类型**：密码框诱导（地理围栏搜索广告仿冒国家级电子政务身份认证客户端 DMG + 前置假系统密码框窃密 + 假损坏弹窗掩护退场）
* **活跃时间与地区**：2024 年 6 月 28 日首次捕获 · 定向瑞士（`CHE`）德语区与法语区公民及企业财务人员（具体发案数、感染量与涉案金额未披露）
* **涉事软件与样本**：
  * **原始交付文件名**：`AGOV-Access.dmg`（`171,970` 字节，约 172.0 KB；仿冒瑞士联邦政府官方电子身份认证应用 **AGOV Access**——正版为移动端 App 而非 172 KB Mac DMG）
  * **恶意家族**：`Poseidon-SwissGov`（`PoseidonStealer`）
  * **压缩与封装形态**：采用 LZFSE 压缩块（块类型 `0x80000007`）的 macOS DMG 磁盘映像，文件魔数 `6276786e00020000`
  * **MalwareBazaar 情报标签**：`CHE`、`dmg`、`geo`、`macOS`、`PoseidonStealer`
  * **样本哈希**：
    * 载荷 `AGOV-Access.dmg` SHA-256：`474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa`
    * 归档包 SHA-256：`729d6daf9d85b1103d66e4e178e0fb6adf34f2d316d1e4101a2a33451af121de`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon-SwissGov_474ee78c6636_474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon-SwissGov_474ee78c6636ee47.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地理围栏与政务/报税社工引流

* **行为序列与强迫交互**：
  1. 攻击者利用地理围栏策略，通过钓鱼邮件或搜索引擎广告精准定向瑞士（`CHE`）德语区与法语区用户，重点瞄准有在线报税或政务门户登录需求的个人与企业财务人员。
  2. 利用官方品牌 **AGOV Access** 权威背书，诱导受害者下载名为 `AGOV-Access.dmg`（`171,970` 字节）的假冒桌面客户端磁盘映像（实际官方 AGOV Access 仅提供移动端 App）。
* **真实诱骗原话 / 界面文案**：原文未披露落地页或钓鱼邮件具体原话。

#### 阶段 2：政务身份马甲伪装与 Gatekeeper 侧载绕过

* **行为序列与强迫交互**：
  1. 依据 `Poseidon-SwissGov` 家族已知动态特征，恶意应用在包名、图标与版本号上仿冒瑞士联邦电子身份（eID）组件，并采取挂载 DMG 拖拽安装布局降低用户防备。
  2. 因载荷未获 Apple 开发者公证，攻击流程依赖引导用户通过右键「打开」等方式手动绕过 macOS Gatekeeper 限制，且部分同族变种会结合地区与语言环境检查后再触发窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：前置系统/政务身份验证模态密码框索密

* **行为序列与强迫交互**：
  1. 依据 PoseidonStealer 家族同序列动态行为（本样本 DMG 因采用 LZFSE 压缩未能静态解包内部文件），程序启动后在展现任何实质政务功能之前，直接弹出高仿系统设置或电子身份解锁样式的模态密码框。
  2. 对话框借「解锁数字身份证书」或「系统偏好设置想要进行更改」的名义要求用户输入 macOS 登录密码；若输入错误则提示密码错误并重新弹窗，迫使受害者提交真实口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 因本样本内部采用 LZFSE 压缩尚未在静态阶段提取到明文文本，原档案依据 Poseidon/AMOS 家族同族行为转述：其启动后显示仿官方电子身份客户端登录提示或系统认证弹窗，以解锁数字身份证书或允许系统更改为名义要求用户输入 Mac 账户密码，错误时提示密码错误并重试。

![图 1：步骤 1（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`Poseidon-SwissGov` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串、网银会话与钱包窃取及假损坏弹窗退场

* **行为序列与强迫交互**：
  1. 依据 Poseidon 家族动态执行逻辑，木马采集口令后结合 `security` / `dscl` 验证并读取系统钥匙串（Keychain）、网银会话、浏览器 Cookie/密码以及加密货币钱包文件，随后打包外传至 C2 服务器。
  2. 凭据窃取完成后，同序列攻击会在退场时弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」警告窗口，诱导用户自行推出 DMG 镜像，掩盖后台静默窃密完成且并无真实客户端运行的事实。
* **真实诱骗原话 / 界面文案**：原文未披露本样本静默退场阶段具体原话（详见下附同序列参考截图）。

![图 2：步骤 2（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 体积与 LZFSE 压缩对抗特征**：
  * 实样 `AGOV-Access.dmg` 仅 `171,970` 字节，文件魔数为 `6276786e00020000`。
  * 磁盘映像内部压缩块类型包含 `0x2`、`0x80000007`（LZFSE 压缩算法）与 `0xffffffff`。由于常规通用静态解包器在未支持 LZFSE 块解压时无法挂载提取文件系统，导致容器内部 Mach-O、plist、脚本、证书与 URL 在纯静态层面不可见。
* **静态与动态取证边界说明**：
  * 本地磁盘实样哈希与体积、LZFSE 压缩块特征及外部情报记录的原始交付名 `AGOV-Access.dmg`、地理围栏标签（`CHE`、`geo`）均已核验；而假密码框交互文案与钥匙串/网银/钱包窃密流程因 LZFSE 解包受阻，系依据 MalwareBazaar 对 `PoseidonStealer` 的家族归因与同族动态行为链补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地实样静态检验与情报标签对照的独立样本档案，原始档案未提供独立外部网页报告 URL（样本来源池为 MalwareBazaar，标签 `CHE, dmg, geo, macOS, PoseidonStealer`；关联主事件线索：Poseidon Stealer 借搜索广告伪造 macOS 软件 DMG 引导右键打开并弹假密码框案）。
* **真实下载样本**：
  * 载荷 `AGOV-Access.dmg` SHA-256：`474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa`
  * 归档压缩包 SHA-256：`729d6daf9d85b1103d66e4e178e0fb6adf34f2d316d1e4101a2a33451af121de`
  * 本地样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Poseidon-SwissGov_474ee78c6636_474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Poseidon-SwissGov_474ee78c6636ee47.dmg`
  * 本地原始解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\474ee78c6636ee47\474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.dmg`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\474ee78c6636ee478ea7f4521559679fbc468bb326357737bfc465e63ed153fa.zip`
