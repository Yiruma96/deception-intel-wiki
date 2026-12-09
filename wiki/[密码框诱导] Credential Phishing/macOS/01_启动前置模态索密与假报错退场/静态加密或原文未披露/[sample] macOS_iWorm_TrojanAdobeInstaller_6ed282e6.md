# [sample] macOS iWorm 木马化 Adobe 安装器提权与 LaunchDaemons 持久化样本剖析（6ed282e6）

* **攻击类型**：高危权限诱导 · 盗版/木马化创意软件安装器诱骗（macOS UPX 加壳 Mach-O、管理员提权、LaunchDaemons 系统级持久化与僵尸网络 C2）
* **活跃时间与地区**：2014 年在野爆发 · 全球 macOS 平台 · 公开情报披露累计感染逾 17,000 台 Mac 主机（归档自 Objective-See macOS 恶意样本数据集）
* **涉事软件与样本**：伪装载体：木马化 Adobe 安装器 `Install.app`（内含合法签名动态库 `AdobePIM.dylib`） · 伪装 Bundle ID / 名称：`com.adobe.AAM.AdobeUpdaterInventoryFramework` / `UpdaterInventory`（`LSUIElement=None`） · 恶意家族：`OSX.iWorm` · 签名状态：主载荷无签名（`code_sig.signed=false`，`id=N/A`） · 加壳特征：UPX 可执行压缩壳（`hxxp://upx[.]sf[.]net`） · 持久化路径：`Library/LaunchDaemons/` · 主载荷 SHA-256：`6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6`（`Install.app/Contents/MacOS/0`，32 位 Mach-O，177,044 字节） · 归档包 `iWorm.zip` SHA-256：`ad8f82ff0012aabbd6e31f41cc828c4499130506240cc1a209d7e8356619359c` · 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.iWorm_6ed282e6e54c_iWorm.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.iWorm_6ed282e6e54ccbec.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版 Adobe 安装包投递与真假组件混装

* **行为序列与强迫交互**：
  1. 攻击者通过盗版与破解软件分发渠道投放木马化的 Adobe（Photoshop / Creative Suite）安装程序 `Install.app`。
  2. 为提升安装包的表面可信度，`Install.app` 内部刻意混杂保留了带有正版有效数字签名的 `AdobePIM.dylib` 动态库，而将核心恶意载荷 `Contents/MacOS/0`（177,044 字节的 32 位 Mach-O）保持无签名状态并采用 UPX 进行加壳压缩，以此隐蔽内部恶意逻辑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 依托盗版 Adobe 安装向导外衣并将载荷命名为 `UpdaterInventory`（`com.adobe.AAM.AdobeUpdaterInventoryFramework`），诱使目标用户将其当作正常生产力/创意软件安装组件执行。

#### 阶段 2：安装向导触发管理员密码提权与终端/TCC 授权引导（含同序列机制参照）

* **行为序列与强迫交互**：
  1. 根据家族公开解壳分析，恶意安装器运行后通过安装向导弹出系统管理员密码授权对话框（指向 `AuthorizationExecuteWithPrivileges` 提权路径），以完成软件或后台服务安装为由诱导用户输入管理员账户凭据。
  2. 在同类 macOS 开发者/软件安装引导链中，攻击者还常通过终端命令引导页、仿冒 `com.apple.*` 系统服务弹窗或诱导开启「Security & Privacy → Accessibility」辅助功能控制权，获取持久化提权与跨界面操控能力。
  *(注：因本样本主载荷采用 UPX 加壳，具体弹窗逐字文本无法从静态字节直接还原；以下 3 幅截图为同行为序列真实实验室参照界面。)*
* **真实诱骗原话 / 界面文案**：

> **【同序列 macOS 安装与授权弹窗参照文案】**
> * `"Installer wants to make changes. Enter your password to allow this."`（“安装器想要进行更改。输入您的密码以允许此操作。”）
> * `"Installation via Terminal command: 1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the \"Return\" button. 3. Enter your device password and confirm the installation."`（“通过终端命令安装：1. 复制上方的安装命令。2. 打开设备上的终端并粘贴命令，然后按下‘Return’键。3. 输入设备密码并确认安装。”）
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（“com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。”）
> * `"Allow the apps below to control your computer."` / `"Click the lock to make changes."`（“允许下面的应用控制您的电脑。” / “点按锁按钮以进行更改。”）

![阶段 2 实景（同序列安装引导参照）：终端命令引导与 Installer 管理员密码弹窗](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

![阶段 2 实景（同序列系统授权参照）：仿冒系统服务请求管理员密码授权](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同序列系统设置参照）：Security & Privacy 中 Accessibility 控制权授权面板](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：LaunchDaemons 系统级守护进程持久化

* **行为序列与强迫交互**：
  1. 恶意主载荷获得高权限后，利用导入的唯一业务系统调用符号 `_system$UNIX2003` 拉起 Shell 命令。
  2. 通过执行 `launchctl load` 与 `launchctl start` 将恶意程序写入并注册为 `Library/LaunchDaemons/` 系统级守护进程，实现 root 权限级别的开机自启与持久化驻留，防止普通用户轻易移除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Reddit 死信箱寻址与僵尸网络指令控制

* **行为序列与强迫交互**：
  1. 依据 `OSX.iWorm` 家族公开技术报告，驻留后的僵尸木马并不直接硬编码全部控制服务器地址，而是以搜索特定 Reddit 帖子内容作为死信箱（Dead Drop Resolver）动态解析 C2 节点列表。
  2. 成功寻址并接入僵尸网络后，持续等待并执行远程攻击者下发的控制指令，累计波及逾 1.7 万台 Mac 设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制封装与加壳对抗**：主载荷 `iWorm/Install.app/Contents/MacOS/0` 为 177,044 字节的 32 位 Mach-O（魔数 `cefaedfe`），无代码签名（`code_sig.signed=false`、`id=N/A`），内嵌 UPX 加壳标记字符串 `"This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net"` 及通用 plist DOCTYPE 头。
* **真假混装结构**：在 `.app` 安装包内保留合法签名的 `AdobePIM.dylib`，借以降低常规签名检查或人工核查时的警觉。
* **静态导入符号与持久化字符串**：仅导出/导入 16 个符号，其中唯一业务调用为 `_system$UNIX2003`；可观测到的高价值明文字符串包含 `'launchctl load'`、`'launchctl start'` 与 `'Library/LaunchDaemons/'`。
* **静态与动态分析边界**：`UPX` 加壳、`signed=false`、`_system$UNIX2003` 调用及 `launchctl` / `LaunchDaemons` 持久化路径均为本地磁盘样本字节实测证据；而 `AuthorizationExecuteWithPrivileges` 提权调用、安装向导密码框前端文案以及 Reddit 搜索死信箱寻址逻辑位于加壳压缩区段内，须脱壳或动态执行后方可复核，归档内容源自 `OSX.iWorm` 家族既有脱壳分析与公开情报。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部新增网页链接（本案基于 Objective-See 本地恶意样本归档与家族公开分析整理）
* **真实下载样本**：
  * 主载荷 SHA-256：`6ed282e6e54ccbec80b16bb39fbdf465576215a94ff1b7875fc8b28d29392fb6`（归档包 SHA-256：`ad8f82ff0012aabbd6e31f41cc828c4499130506240cc1a209d7e8356619359c`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.iWorm_6ed282e6e54c_iWorm.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.iWorm_6ed282e6e54ccbec.bin`
  * 本地解包实体与原档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ed282e6e54ccbec\0`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\iWorm.zip`
