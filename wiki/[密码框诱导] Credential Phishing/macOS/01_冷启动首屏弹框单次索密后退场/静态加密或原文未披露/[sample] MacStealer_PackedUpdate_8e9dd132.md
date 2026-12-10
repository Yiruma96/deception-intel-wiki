# [sample] MacStealer_PackedUpdate_8e9dd132（4.18 MB 全字符串加密 Ad-Hoc 伪更新 Universal Fat 窃密载荷）

* **攻击类型**：密码框诱导 · macOS 伪软件更新载体结合编译期全字符串加密与子进程隐蔽拉起窃密
* **活跃时间与地区**：2026 年 5 月 24 日（MalwareBazaar 捕获收录） · 跨地区在野分发（原档案未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`MacStealer-Generic`（归属 MacStealer / AMOS 生态）
  * **伪装文件名与形态**：伪装通用更新程序 `update`；`Mach-O Universal Fat` 双架构二进制（`x86_64` + `arm64`，魔数 `cafebabe00000002`，体积 `4,186,528` 字节）
  * **签名与标识**：Ad-Hoc 临时签名（`flags=0x2`，CodeDirectory `signing_id` 为 `setup-555549445f14d851c0d138df80c8a8be4f09fd96`；无 Developer ID 证书链，Entitlements 为空）
  * **核心载荷 SHA-256**：`8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Generic_8e9dd132e044_8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip`；解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Generic_8e9dd132e044d2d4.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪更新包投递与 Ad-Hoc 身份伪装

* **行为序列与强迫交互**：
  1. 攻击者以 `4,186,528` 字节的 `Universal Fat` 双架构可执行文件 `update` 作为投递载荷，同时兼容 Intel `x86_64` 与 Apple Silicon `arm64` 机型，归档于 MacStealer 家族针对 macOS 用户的 DMG / 伪软件更新分发链中。
  2. 载荷在代码签名段填入 `setup-555549445f14d851c0d138df80c8a8be4f09fd96` 临时标识（`adhoc=true`），既伪装成软件安装器（`setup` / `update`），又缺失任何真实苹果开发者证书链与授权声明。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术（外层投递网页或 DMG 挂载引导文案未随单包 Mach-O 留存）。

#### 阶段 2：冷启动自解密与子进程隐蔽拉起

* **行为序列与强迫交互**：
  1. 载荷启动后在内存中对编译期加密的字符串与逻辑段进行自解密；由于静态阶段几乎全部业务字符串及目标 URL 均被加密或压缩，程序在静默完成解密前不会暴露任何常规应用主界面。
  2. 静态符号表显示载荷导入了 `_posix_spawn` 及 `_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_addclose`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_destroy`，用于在解密后拉起子进程并重定向标准输出/错误流，以隐蔽执行下一阶段脚本或系统命令。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本阶段具体话术。

#### 阶段 3：前置模态假密码框索取系统口令（同家族序列参照）

* **行为序列与强迫交互**：
  1. 在 MacStealer-Generic 同家族动态行为序列中，程序在展示任何正常软件功能前，先借安装初始化、软件更新或安全组件校验名义，在前台弹出高仿 macOS `System Preferences` 样式的模态密码输入窗口，诱导用户输入开机登录密码。
  2. 注：由于本样本 `4.18 MB` 二进制本体采用近乎全量字符串加密（静态高价值字符串、URL 与 ObjC 类表均为空），具体弹窗逐字文本需依赖动态运行抓屏确认，此处基于同家族序列给出真实参照界面。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本自有的逐字弹窗话术（受限于载荷全字符串加密，静态字节中无明文 UI 文本；同序列标准参照界面样式见下方实景图）。

![阶段 3 实景（同家族行为序列参照 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：灰色系统风格弹窗，附橙色挂锁图标及“System Preferences wants to make changes. Type your password to allow this.”提示，下方仅设密码输入框与 OK 按钮，借安装更新或组件校验名义在展示真实界面前套取开机口令](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：静默窃密收割与假兼容性报错退场掩护（同家族序列参照）

* **行为序列与强迫交互**：
  1. 在同家族标准攻击链中，恶意进程获取登录密码后会在后台批量采集系统钥匙串、浏览器凭据与加密钱包数据并外传。
  2. 为消除受害者发现软件未正常启动后的怀疑，同序列常在窃密收割完成后，在前台故意弹出伪造的“版本不兼容 / 缺少组件或扩展”兼容性错误提示界面，误导用户认为当前 Mac 环境不满足运行条件而主动放弃排查。
* **真实诱骗原话 / 界面文案**：原文与当前静态样本字节未披露本样本自有的逐字退场提示话术（同序列常见退场掩护页面样式见下方实景图）。

![阶段 4 实景（同家族行为序列参照 · 窃密完成后弹出假“版本不兼容/缺少组件”报错退场页）：白底页面顶部提示点击顶栏按钮继续，正文称文件因兼容性问题无法打开、通常由缺少所需组件或扩展所致，按快捷键启动“Compatibility Wizard”可自动安装最新组件并修复问题，借此掩盖后台已完成的静默窃密](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 双架构与大体积膨胀特征**：
  * 磁盘实测为 `4,186,528` 字节（约 `4.18 MB`）Universal Fat Mach-O（魔数 `cafebabe00000002`，内含 `x86_64` 与 `arm64` 双切片），仅动态链接 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`。
* **CodeDirectory 与签名边界**：
  * Ad-Hoc 临时签名（`flags=0x2`，`adhoc=true`），CodeDirectory `signing_id` 为 `setup-555549445f14d851c0d138df80c8a8be4f09fd96`，`certs` 与 `entitlements` 均为空。
* **极简导入符号与全字符串加密对抗**：
  * 全文件符号表极度精简（`sym_count=41`），`frameworks`、`objc_classes`、`objc_methods`、`urls` 与 `high_value_strings` 均为空；全文件针对常规窃密关键词扫描仅暴露 `1` 条系统动态库路径，无明文 AppleScript、钱包路径或 C2 地址。
  * 已观测的关键导入符号集中于进程派生与文件描述符重定向：`_posix_spawn`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_addclose`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_destroy`。
* **静态与动态边界说明**：
  * 静态字节直接证实了 `4.18 MB` Universal Fat 结构、伪 `setup` Ad-Hoc 标识、全字符串加密及 `posix_spawn` 子进程拉起能力；外层 DMG 载体、假密码框逐字文案、钥匙串读取及外传地址在静态层面不可见，需结合动态沙箱运行观测补齐。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇基于 MalwareBazaar 在野捕获实样及关联事件 `MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram` 逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本检索：[8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0](https://bazaar.abuse.ch/sample/8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0/)
  * 核心载荷 SHA-256：`8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacStealer-Generic_8e9dd132e044_8e9dd132e044d2d44ef09c4bcce1ab64f089100a7c6414c9b8d0c95c57cabcd0.zip`
  * 本地解包载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacStealer-Generic_8e9dd132e044d2d4.macho`
