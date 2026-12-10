# [sample] Odyssey_ATTActiveArmorDMG_9a4b14a7（仿冒 AT&T ActiveArmor 的 804 KB Odyssey macOS DMG 投递载体与多 Mach-O 假密码框链剖析）

* **攻击类型**：密码框诱导 / macOS 仿冒安全套件 DMG 拖拽绕过与前置假系统密码弹窗窃密
* **活跃时间与地区**：2025-10-22（MalwareBazaar 捕获收录；具体受害地区与感染数量未在样本档案中披露）
* **涉事软件与样本**：伪装品牌 `AT&T ActiveArmor`（原始文件名 `ATTActiveArmor.dmg`）；恶意家族 `Odyssey`（`OdysseyStealer`）；内层 3 个 Mach-O 均使用同一 Ad-Hoc 签名 `ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`（无开发者证书、无公证）；zlib 压缩 DMG 体积 `804,019` 字节（解压后 `1,816,576` 字节）；SHA-256 `9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_9a4b14a7ff3c_9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_9a4b14a7ff3cc644.dmg`（已解包本地实样路径 `C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a4b14a7ff3cc644\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒运营商安全套件投递带视觉诱导背景的 DMG 镜像

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼网站或恶意下载链接向 macOS 用户投递名为 `ATTActiveArmor.dmg` 的 804,019 字节磁盘映像，冒充美国电信运营商 AT&T 的官方安全防护套件 `AT&T ActiveArmor`。
  2. 受害者双击挂载 DMG 后，Finder 窗口呈现自定义黑色点阵背景图（`has_bg_image=true`），镜像内无安装脚本（纯手动拖拽操作）。
  3. 背景图左上角以白色苹果徽标搭配 `"certified Developer"` 制造苹果认证开发者的虚假背书，右侧附 MacBook 桌面示意图，左下角以提示语引导受害者对图标执行「右键点击 -> 打开」以手动绕过 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 背景图原话】**
> * `"certified Developer"`（“认证开发者”，紧邻苹果图标用于背书伪装）
> * `"Setup"` / `"Right-click on the icon -> open"`（“安装：右键点击图标 -> 打开”，诱导受害者手动绕过未公证可执行体的 Gatekeeper 拦截）

![阶段 1 实景（本样本实提 DMG 背景图，SHA-256 前缀 9a4b14a7ff3c）：黑色点阵背景左上角印有苹果标志与白色“certified Developer”字样，右侧为 MacBook 桌面展示图，左下角写有“Setup Right-click on the icon -> open”](../../../../assets/samples/macos/9a4b14a7ff3c_dmg_background.png)

#### 阶段 2：手动放行后通过 `_system()` 拉起前置假系统密码弹窗

* **行为序列与强迫交互**：
  1. 映像内层包含 3 个 Mach-O 二进制（`x86_64` × 2、`arm64` × 1），全部仅采用 Ad-Hoc 签名 `ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`，无官方开发者证书与公证。
  2. 受害者依 DMG 背景图指引右键打开（或拖入应用程序运行）后，内层可执行体通过唯一导入的 POSIX 执行原语 `_system` 调起脚本引擎 `osascript`（同族动态行为参考）。
  3. 在展示任何真实安全软件主界面之前，前台先行弹出仿 macOS 系统设置或安全验证样式的模态密码框，借「验证身份 / 继续安装安全组件」名义索取系统登录口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 弹窗正文按「验证身份 / 继续安装」语义要求用户输入系统登录密码，输入栏采用隐藏字符形式，底部配「OK / Cancel」双按钮（注：内层命令及脚本经编译期加密，逐字弹窗原文未在静态结构中暴露）。

![阶段 2 实景（同行为序列真实权限弹窗参照）：灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：静默窃密外传与假“应用已损坏”尾窗退场掩护

* **行为序列与强迫交互**：
  1. 获取密码后，载荷依 Odyssey 家族行为链在后台收集浏览器凭据与钥匙串条目并打包外传（因 DMG 经 zlib 压缩且内层命令加密，容器内未见明文域名或 C2 端点）。
  2. 凭据收割完毕后，同行为序列样本在前台主动弹出伪造的“应用已损坏且无法打开、建议推出磁盘映像”报错尾窗，诱导用户点击「推出磁盘映像（Eject Disk Image）」自行清理挂载镜像并掩盖失窃事实。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗界面文案】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（参考警示框文案：“应用已损坏且无法打开，建议推出磁盘映像”，底部提供 `"Eject Disk Image"` 与 `"Cancel"` 按钮）

![阶段 3 实景（同行为序列真实退场报错弹窗参照）：深色系统警告弹窗配黄色感叹号三角图标，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **DMG 压缩容器与结构实测**：
  * 本地实样 `9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg` 体积 `804,019` 字节，文件头 Magic 为 `78da636018054318`（zlib 压缩磁盘映像），解压后体积 `1,816,576` 字节，容器标记 `has_bg_image=true`。
  * 解包结构中 `plists=[]`、`scripts=[]`、`certs=[]`、`urls=[]`、`dmg_strings=[]`，确认不含安装脚本与明文诱骗文本，属于纯手动拖拽投递载体。
* **内层多 Mach-O 符号与签名特征**：
  * 映像内共析出 `macho_count=3`（`x86_64` × 2、`arm64` × 1），三者共用完全一致的 Ad-Hoc 签名身份 `ATTActiveArmor-55554944e65abbc8b09b4ec1a8920b036767a03d`（`adhoc=true`、`certs=[]`）。
  * 三个内层 Mach-O 的 `LC_SYMTAB` 导入符号均仅为 `_system`，且 `objc_classes`、`objc_methods` 与 `frameworks` 全为空，表明运行时所有 `osascript` 弹窗与窃密逻辑均封装于编译期加密载荷并直接经 `_system()` 交付 shell 执行。
  * 静态边界说明：DMG 背景图诱导文本、无脚本纯拖拽投递及内层三二进制的同签名 `_system` 入口均由磁盘字节与解包结构直接证实；弹窗逐字原文与外传 C2 端点因 zlib 压缩与编译期加密双重屏蔽，归为 Odyssey 同族行为参考。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为本地样本库单包逆向实证档案，关联专题：`[密码框诱导] Credential Phishing` / `Odyssey` 与 `MacSync` macOS 窃密器案）
* **真实下载样本**：
  * 核心载荷 SHA-256：`9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Odyssey_9a4b14a7ff3c_9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.zip`
  * 样本总库载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Odyssey_9a4b14a7ff3cc644.dmg`
  * 本地已解包实样路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a4b14a7ff3cc644\9a4b14a7ff3cc6443a2b9e3a95a2259295d5809b81cd5829d12fa87d4e60ed71.dmg`
