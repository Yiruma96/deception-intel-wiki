# [事件] MacStealer伪装设计文档磁盘映像弹出高仿系统偏好设置密码框窃取钥匙串案

* **攻击类型**：信息窃取木马与高仿系统认证弹窗诱骗（依托 `.DMG` 磁盘映像投递未签名窃密载荷并伪造系统偏好设置密码框骗取登录凭据）
* **活跃时间与地区**：2023 年由 Uptycs 威胁研究团队（Shilpesh Trivedi、Pratik Jeware）在暗网狩猎期间发现披露 · 全球范围（影响运行于 Intel、M1 与 M2 处理器的 macOS Catalina 及后续版本） · 暗网以 100 美元/次构建（`$100/build`）对外售卖且存在批量生产订单；Uptycs 关联 VirusTotal 图谱发现至少 18 组样本与同一 C2 域名关联
* **涉事软件与样本**：恶意家族 `MacStealer`（Python 编译生成的未签名 Mach-O 窃密器，经 `.DMG` 磁盘映像分发） · 核心样本 SHA-256：`weed.dmg`（`9b17aee4c8a5c6e069fbb123578410c0a7f44b438a4c988be2b65ab4296cff5e`）、`MACH-O`（`6a4f8b65a568a779801b72bce215036bea298e2c08ec54906bb3ebbe5c16c712`） · 关联同源样本 SHA-256：`e51416f12f8c60e7593bef8b9fc55e04990aa047ad7e8abc22b511e7eb7586f6`、`1b5ef101ac0b3c0c98874546ec4277e6a926c36733ab824cece9212373559818`、`f14dd83e60b8ca6d52e667ed85adafa9b849df33e428b005b05b7c6732de526a`、`977cf1a74467e72b7fd9434bebd9e171a45b520ade960771b31f3bd5e9e4a5aa`、`5031aa79912fb23bcbe2209e015974fccb4b9e9334a9e8801833f07bd3a5ccfc`、`15d1afca780e2ea6ffec8c4862a3401e003b5e79ce5f9076b4eea4ab599bc4ce`、`821ecdae151ed78eb4792d40a7787127927900a763f3249b31f37d7b67b5e1e5`、`df71b5c99052b63de167f9c22b3cf6ded513ed6d1e1c74eff7af8cf9e4692714`、`1153fca0b395b3f219a6ec7ecfc33f522e7b8fc6676ecb1e40d1827f43ad22be`、`e01eec798a326a1e0beb767cdd0f185e19361871de82e23568042e9fc6128bb6`、`acef9f3f215335462e2e2e4bacbe6c52e48e764e7174fe46966e29902f6a1890`、`d61666b49ef700cbd59c744bf5fca2e850be55a52f415102cf3ea1c1c2db18d4`、`2abc380ad22c47db0035df1f0e6e00a7fabcb5d4afd913e2474478ea11ea6a63`、`7eed5a8f486aaba3948307f165a636df83857ab6cea21b8fd5e0ff758bb134b3`、`61f3cd0a7c8191745080aa7b2e0695c3a57327f1f226d9fc7a4be3cee14a2375`、`1b0684ab02071f8bb03967866596efcea92a48e49f8b1013a6301653f7687e74` · C2 与外传通道：`hxxp[:]//mac[.]cracked23[.]site/uploadLog`（域名 `mac[.]cracked23[.]site`，IP `89[.]116[.]236[.]26`）、Telegram 公开频道 `hxxps[:]//t[.]me/macos_stealer_2023`、私人 Telegram 机器人 `hxxps[:]//t[.]me/macos_logsbot`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（暗网商业化构建与 `.DMG` 载体投递）

* **行为序列与强迫交互**：
  1. 威胁行为者在暗网论坛公开发布售卖广告，以 100 美元/次构建的价格向外分发支持 Intel 与 Apple Silicon（M1/M2）架构的 `MacStealer` 载荷，并承接其他威胁行为者的批量订单。
  2. 分发方将未签名的 Mach-O 恶意二进制打包入 `.DMG` 磁盘映像（如 `weed.dmg`）面向终端受害者投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对终端受害者的具体诱导话术。

#### 阶段 2：挂载执行与高仿系统偏好设置弹窗诱导

* **行为序列与强迫交互**：
  1. 受害者挂载恶意 `.DMG` 映像并执行其中的未签名 Mach-O 文件。
  2. 恶意程序立即调用系统脚本界面弹出高仿「系统偏好设置」警告对话框，配置警示图标与隐蔽输入文本框，以需要访问系统偏好设置为由诱骗用户交付密码。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统偏好设置密码框原话】**
> * 弹窗标题：`"System Preferences"`（「系统偏好设置」）
> * 提示正文：`"MacOS wants to access the System Preferences,"`（「MacOS 想要访问系统偏好设置，」）

#### 阶段 3：凭据骗取与本地多源隐私资产归集

* **行为序列与强迫交互**：
  1. 受害者在隐藏密码输入框中填写并提交本机登录密码。
  2. 窃密器随即采集 Firefox、Google Chrome 与 Brave 浏览器存储的密码、Cookie 及信用卡数据，抽取指定扩展名文件（`.txt`、`.doc`、`.docx`、`.pdf`、`.xls`、`.xlsx`、`.ppt`、`.pptx`、`.jpg`、`.png`、`.csv`、`.bmp`、`.mp3`、`.zip`、`.rar`、`.py`、`.db`），并提取 Base64 编码的 KeyChain 钥匙串数据库，统一暂存于 `/var/folders/{name}/{randomname}/T/{randomname}/files/` 子目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：双通道外传与本地清理抹痕

* **行为序列与强迫交互**：
  1. 样本将归集数据压缩成 ZIP 归档，借助携带 Python User-Agent 的 HTTP POST 请求上传至 C2 接口 `hxxp[:]//mac[.]cracked23[.]site/uploadLog`，同时向 Telegram 公共频道 `hxxps[:]//t[.]me/macos_stealer_2023` 推送基础主机信息。
  2. C2 服务端随后将加密收集到的完整 ZIP 文件转发至攻击者私人 Telegram 机器人 `hxxps[:]//t[.]me/macos_logsbot`，端侧程序同步删除本地临时归集目录与 ZIP 压缩包以消除痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未签名 Python 编译跨架构载荷**：分析确认该 Mach-O 文件未携带任何数字签名，内部由 Python 代码编译封装并依赖对应库与 API 导入运行，兼容 macOS Catalina 及更新系统上的 Intel、M1 与 M2 设备。
* **高仿系统弹窗视觉欺骗架构**：载荷借助系统 `osascript` 对话框渲染能力，组合警示图标、`"System Preferences"` 标题栏与隐藏输入字段构造仿冒系统权限提示框，引导用户将普通未签名进程的口令采集误认为系统原生鉴权。
* **本地暂存、C2 中继与 Telegram 分发机制**：恶意逻辑在用户临时卷 `/var/folders/.../T/.../files/` 下完成浏览器、文档与 KeyChain 数据汇集后打包上传，由 C2 后端联动 Telegram 频道与机器人完成双路接收并在端侧即时清理原始压缩文件。
* **端侧防御与加固要点**：保持系统及补丁处于最新状态，在系统安全性设置中仅允许运行来自「App Store」或「App Store 和被认可的开发者」的已签名软件；同时重点校验口令弹窗发起进程的签名归属，拦截非系统进程调用脚本渲染仿冒认证对话框及打包读取 KeyChain、浏览器敏感目录的异常行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacStealer: Unveiling a Newly Identified MacOS-based Stealer Malware - Uptycs](https://www.uptycs.com/blog/threat-research-report-team/macstealer-command-and-control-c2-malware)
* [MacStealer, FakeGPT & SmoothOperator: Commercial Mac Trojans Stealing Keychain Passwords, Brave/Chrome/Firefox Data & Wallets - Intego](https://www.intego.com/mac-security-blog/macstealer-mac-trojan-malware-steals-passwords-wallets-and-files)
* 本地真实样本总库归档（SHA-256 `15d1afca780e2ea6ffec8c4862a3401e003b5e79ce5f9076b4eea4ab599bc4ce`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_15d1afca780e2ea6ffec8c4862a3401e003b5e79ce5f9076b4eea4ab599bc4ce.zip`
* 本地真实样本总库归档（SHA-256 `f14dd83e60b8ca6d52e667ed85adafa9b849df33e428b005b05b7c6732de526a`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_f14dd83e60b8ca6d52e667ed85adafa9b849df33e428b005b05b7c6732de526a.zip`
