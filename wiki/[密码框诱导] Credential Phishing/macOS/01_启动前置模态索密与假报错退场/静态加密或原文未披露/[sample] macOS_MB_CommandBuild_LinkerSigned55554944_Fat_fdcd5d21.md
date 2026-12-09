# [sample] macOS 双架构窃密样本 commandbuild 静态结构与同族模态密码框诱骗链剖析

* **攻击类型**：密码框诱导 / macOS 双架构 Mach-O 恶意窃密载荷（静态字符串与证书已剥离，同族归属 AMOS / AtomicStealer 模态密码框窃密谱系）
* **活跃时间与地区**：2025–2026 年（本地样本入库分析于 2026-12-07） · 活跃地区原文未披露 · 单样本载荷体积 442,752 字节（Universal Fat 双架构含 `x86_64` 与 `arm64` 2 个切片，18 条 Load Command、125 个符号）
* **涉事软件与样本**：
  * **关联恶意家族**：`AMOS-LinkerSigned-Cluster`（归一化家族：`AMOS (AtomicStealer)`）
  * **构建名与签名记录**：`commandbuild`；Ad-Hoc 链接器临时签名记录为 `commandbuild-5555494484aea808191c4ee193e897855c89951d`（无内嵌开发者签名证书链，无 entitlements）
  * **高敏导入符号**：`std::filesystem` 文件枚举/复制符号链（`__copy_file`、`__create_directories`、`__symlink_status`、`directory_iterator::__increment`、`__status`）、shell 执行符号（`_popen`、`_system`）
  * **SHA-256 哈希**：主载荷 `fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96`；加密归档包 `a9daff7d50c668f8b27202a634aca6fee33800626754ff113ab20db0d885dc1e`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-LinkerSigned-Cluster_fdcd5d218a0c_fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-LinkerSigned-Cluster_fdcd5d218a0cc440.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递入口与双架构免公证执行

* **行为序列与强迫交互**：
  1. 载荷以 442,752 字节的 Universal Fat Mach-O 形态投递，内部同时包含 `x86_64` 与 `arm64` 两个架构切片，确保在 Intel 与 Apple Silicon Mac 终端均可直接执行。
  2. 二进制采用 Ad-Hoc 临时签名（无有效开发者证书链、无 entitlements 与公证信息），通过同族常用的伪造安装器、DMG 映像或伪造系统/软件更新页面诱导目标用户下载后双击启动（本单包静态未记录外层投递载体与网址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（载荷编译期已剥离/加密明文字符串）。

#### 阶段 2：启动前置仿系统模态密码框诱导（同族动态序列参照）

* **行为序列与强迫交互**：
  1. 本样本因编译期字符串加密与剥离，静态字节未保留明文弹窗语句与 Objective-C UI 类引用，其前端交互归类参照同家族 `AMOS` 已知动态行为链路。
  2. 在同序列执行流程中，载荷在展示任何真实应用主界面之前，即通过 `osascript` `display dialog` 或原生 `NSAlert` 弹出仿 macOS 系统设置（`System Preferences`）样式的模态密码框，配备 Apple 风格挂锁图标、隐藏密码输入框，主按钮高亮而取消按钮弱化或缺失。
  3. 弹窗借安装初始化、系统更新或安全组件校验名义，诱使受害者输入 macOS 开机登录密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态参考界面文案）】**
> * 同族参考模态弹窗标题伪装为 `System Update` / `Verification` 或 `System Preferences`，正文提示用户输入密码以继续（`Enter your password to continue`），配合隐藏密码输入框及确认按钮。（注：本单包实样静态已隐藏明文，弹窗具体文案需在动态运行环境下核验；以下截图为同行为序列真实界面参照。）

![阶段 2 实景（同序列真实权限/密码界面参照）：启动/安装首屏即弹 System Preferences 模态密码框，灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与单 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：本地敏感目录遍历收集与 Shell 打包

* **行为序列与强迫交互**：
  1. 载荷通过静态实证的 C++ `std::filesystem` 符号链（`directory_iterator` 构造与 `__increment`、`__symlink_status`、`__status`、`__create_directories`、`__copy_file`）在本地递归枚举并复制用户敏感目录文件至临时暂存目录，对应同族对 `~/Library`、浏览器凭据与钱包数据的批量收集。
  2. 随后调用导入符号 `_popen` 与 `_system` 派生 shell 命令，完成数据压缩打包及钥匙串读取操作。
  3. 同族载荷打包后经 HTTP/JSON 接口向远端 C2 外传（本样本静态未暴露明文外传域名或 URL）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假损坏报错尾窗退场掩护（同序列参照）

* **行为序列与强迫交互**：
  1. 按同序列窃密器的退场掩护模式，后台完成口令与文件收割后，前台主动弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」系统警告尾窗，诱导用户点击推出映像并掩盖后台已完成静默窃密的事实。
* **真实诱骗原话 / 界面文案**：原文未披露本样本自产报错原话；以下为同序列参照界面形态。

![阶段 4 实景（同序列真实权限/密码界面参照）：窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗，深色警告弹窗配黄色三角图标，提示“"TinkaOTP" is damaged and can't be opened. You should eject the disk image.”，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与双架构形态**：魔数为 `cafebabe00000002`，确认为包含 `x86_64` 与 `arm64` 2 个架构切片的 Universal Fat Mach-O，实测体积 `442,752` 字节，包含 18 条 Load Command 与 125 个符号，编译运行时为 C++。
* **签名与静态隐藏对抗**：Ad-Hoc 临时签名记录为 `commandbuild-5555494484aea808191c4ee193e897855c89951d`，无签名证书链且 `entitlements` 为空；编译期对全部明文字符串、域名与 Objective-C UI 调用实施剥离与隐藏，静态扫描高价值字符串与 URL 均为空集，属于不透明原生载荷。
* **C++ 文件系统与命令执行符号链**：
  * 文件遍历与复制：`std::filesystem::__copy_file`、`__create_directories`、`__symlink_status`、`directory_iterator::__increment`、`__status`。
  * Shell 执行通道：导入 `_popen`、`_system`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立网页报告（本档案基于本地样本静态逆向与事件档案 `[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密` 整理）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_MacLocal`
  * 主载荷 SHA-256：`fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96`
  * 加密归档包 SHA-256：`a9daff7d50c668f8b27202a634aca6fee33800626754ff113ab20db0d885dc1e`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-LinkerSigned-Cluster_fdcd5d218a0c_fdcd5d218a0cc440c6da0e7e4189d92f9d6792db48bedcf07137991f965ebc96.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-LinkerSigned-Cluster_fdcd5d218a0cc440.macho`
