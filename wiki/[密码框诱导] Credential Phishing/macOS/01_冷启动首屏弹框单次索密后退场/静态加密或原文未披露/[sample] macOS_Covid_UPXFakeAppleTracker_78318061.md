# [sample] macOS_Covid_UPXFakeAppleTracker_78318061（OSX.Covid 704 KB UPX 加壳样本：借疫情热点伪装苹果相关组件投毒 macOS）

* **攻击类型**：密码框诱导 · 公共卫生热点社会工程学诱饵与 UPX 加壳窃密木马（`OSX.Covid` 家族）
* **活跃时间与地区**：由安全厂商 SentinelOne 前线披露（本地收录自 `ObjectiveSee_Local` 样本库，归档 `Covid.zip`）；原文未披露具体发案起止时间、受影响国家地区及感染量等定量指标。
* **涉事软件与样本**：
  * 伪装应用 / 交付文件：`Covid.zip` / `Covid/covid`（借 COVID 疫情热点冒充苹果相关疫情工具/官方组件）
  * 恶意家族：`OSX.Covid`
  * 签名状态：`无代码签名`（`code_sig.signed = false`、`adhoc = false`、`entitlements = []`）
  * 载荷形态与体积：`Mach-O x86_64`（`magic = cffaedfe`），`704,528` 字节（约 704 KB），经 UPX 加壳压缩
  * 样本哈希与本地归档：
    * 主载荷 SHA-256：`7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419`
    * 归档包 SHA-256：`809631d5c1dfd10a9e185e7ca312eeddcdb46b3ba4afa60ab8cb61accbf3a5fa`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Covid_783180617285_Covid.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Covid_7831806172857a56.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借疫情热点分发未签名 UPX 加壳载荷

* **行为序列与强迫交互**：
  1. 攻击者围绕公共卫生热点主题构造诱饵，将名为 `covid` 的 704,528 字节 `x86_64` Mach-O 可执行文件打包为 `Covid.zip` 分发，冒充与苹果相关的疫情追踪或健康组件诱使 macOS 用户下载解压并执行。
  2. 该二进制完全没有开发者签名与授权声明，双击运行会触发系统 Gatekeeper 拦截，攻击链需诱导用户通过右键「打开 / 仍要打开」手动放行；同时二进制整体经 UPX 加壳以隐藏内部导入表与明文字符串。
* **真实诱骗原话 / 界面文案**：原样本因 UPX 压缩加壳，静态字节层未提取到具体投递引导原文；仅以归档及载荷名称 `Covid.zip` / `covid` 与家族档案中的疫情诱饵属性为据。

#### 阶段 2：启动前置 `System Preferences` 模态假密码框索密

* **行为序列与强迫交互**：
  1. 根据同家族及同行为序列档案记录，`OSX.Covid` 在展示任何真实应用主界面之前，先行通过 `osascript display dialog`（或原生 `NSAlert` 类弹窗）调起系统级模态口令框，标题与图标伪装成 Apple 官方组件或 `System Preferences`（系统偏好设置），以安装初始化或安全组件校验为由索取管理员密码。
  2. 结合家族档案标注，后续还可能联动系统设置跳转及辅助功能级联授权。因本样本本地实体仍处于 UPX 压缩态，弹窗具体调用与逐字文案无法从静态未脱壳字节中直接读取，以下截图为同行为序列实景参照。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录同家族行为以「输入密码以继续 / 验证您的身份」等系统口吻冒充 Apple 官方组件索要管理员密码，弹窗按钮包含确认（如「好」/ `OK`）与取消。
>
> **【同行为序列实景参照界面英文文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。键入您的密码以允许此操作。）

![图 1：步骤 1（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`OSX.Covid` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：后台隐身持久化与假损坏报错尾窗掩护

* **行为序列与强迫交互**：
  1. 据 `OSX.Covid` 同家族动态行为参考与 SentinelOne 披露信息，程序在窃取系统凭据后将其加密打包并回传至 C2 服务器，同时建立持久化机制（如写入 `LaunchAgent`）并采用 `LSUIElement` 式无 Dock 图标的后台隐身模式驻留。
  2. 在同序列窃密完成后，恶意程序常主动弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」报错尾窗，诱导受害者自行关闭并推出挂载映像，从而掩盖后台已完成静默窃密的事实（本地静态字节因 UPX 压缩，真实 C2 域名未明文可见）。
* **真实诱骗原话 / 界面文案**：原文未披露本样本自带尾窗的逐字原话；以下参照截图展示同行为序列退场掩护尾窗通用英文界面文案：`"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）。

![图 2：步骤 2（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与加壳特征**：
  * 载荷架构：`x86_64` Mach-O（`magic = cffaedfe`），体积 `704,528` 字节，`ncmds = 5`，`sym_count = 0`。
  * UPX 加壳标记：整体载荷被 UPX 压缩（`runtimes = UPX_PACKED`），导致导入表、Objective-C 类表与业务字符串全部隐藏（`api_symbols = []`、`objc_classes = []`、`high_value_strings = []`）。
  * 静态可见唯一壳字符串：
    ```text
    $Info: This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net $
    ```
* **签名与静态分析边界**：
  * 签名状态：`code_sig.signed = false`、`adhoc = false`、`entitlements = []`，无任何有效证书链。
  * 静态仅可确认 UPX 加壳、未签名属性及上述 UPX 官方 URL（非恶意 C2）；内层窃密与弹窗逻辑需在脱壳后或动态执行环境中进一步还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地独立单包实样分析档案，原始归档未附外部网页 URL（档案提及 SentinelOne 对 `OSX.Covid` 家族的披露；库内关联主事件：`[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案`）。
* **真实下载样本**：
  * 样本来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419`
  * 归档包 SHA-256：`809631d5c1dfd10a9e185e7ca312eeddcdb46b3ba4afa60ab8cb61accbf3a5fa`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Covid_783180617285_Covid.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Covid_7831806172857a56.bin`
  * 本地解包实体路径：[covid](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7831806172857a56/covid)
  * 本地加密归档包（Objective-See，密码 `infect3d`）：[Covid.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Covid.zip)
