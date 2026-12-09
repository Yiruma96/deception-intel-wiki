# [事件] OSX EvilQuest捆绑盗版防火墙与混音软件安装向导骗取管理员密码提权窃密案

* **攻击类型**：高危权限诱导 · 盗版安装包捆绑（Trojanized Installer）与 macOS 安装向导 / AppleScript 管理员提权诱骗
* **活跃时间与地区**：2020 年 6 月底首次公开披露（2020-06-29 研究人员披露，2020-07-08 厂商发布检测与处置通告） · 全球范围（主要通过 BitTorrent 种子站面向 macOS 用户传播；公开信源未披露具体感染数量与赎金收益统计）
* **涉事软件与样本**：
  * **恶意家族**：`OSX.EvilQuest`（亦称 `ThiefQuest`）
  * **伪装载体**：盗版 DJ 混音软件 `Mixed In Key 8`（`Mixed In Key 8.dmg`，SHA-1：`98040c4d358a6fb9fed970df283a9b25f0ab393b`；内含未签名安装包 `Mixed In Key 8.pkg`）、盗版防火墙等热门 macOS 商业软件，以及早期伪装为 Google Software Update 程序的变体
  * **关联文件与路径**：`/Applications/Utils/patch`（原始未签名 64 位 Mach-O 载荷，SHA-1：`efbb681a61967e6f5a811f8649ec26efe16f50ae`）、`/Library/mixednkey/toolroomd`、`/Library/AppQuest/com.apple.questd`、`~/Library/AppQuest/com.apple.questd`（MD5：`322f4fb8f257a2e651b128c41df92b1d`）、`/Library/LaunchDaemons/com.apple.questd.plist`、`~/Library/LaunchAgents/com.apple.questd.plist`、隐藏自救副本 `~/Library/.9W4S5dtNK`
  * **关联哈希（早期 Google Software Update 伪装样本 MD5）**：`522962021E383C44AFBD0BC788CF6DA3`、`6D1A07F57DA74F474B050228C6422790`、`98638D7CD7FE750B6EAB5B46FF102ABD`
  * **C2 与收款地址**：`andrewka6.pythonanywhere.com`、`167.71.237.219`；比特币收款地址 `13roGMpWd7Pb3ZoJyce8eoQpfegQvGHHK7`
  * **高危权限**：macOS Installer root 安装权限（`system.privilege.admin`）、全局键盘事件监听权限（`CGEventTapCreate`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（盗版种子站投毒与合法软件捆绑）

* **行为序列与强迫交互**：
  1. 攻击者在热门 BitTorrent 种子站点发布热门 macOS 商业软件的“破解/盗版”安装包（包括 DJ 混音软件 `Mixed In Key 8` 等，另有变体伪装为 Google Software Update 程序，初期在 VirusTotal 检出率为 0）。
  2. 以 `Mixed In Key 8.dmg` 为例，镜像中封装了一个未签名的 `Mixed In Key 8.pkg` 安装包；包内同时携带经过开发者有效签名的正版 `Mixed In Key 8` 应用程序与一个名为 `patch` 的未签名恶意二进制文件，制造“标准安装包可正常安装使用软件”的假象。
* **真实诱骗原话 / 界面文案**：原文未披露种子下载页面的具体宣传文案；恶意变体在文件名与程序标识上冒充 `"Google Software Update"`（Google 软件更新程序）或商业软件 `"Mixed In Key 8"`。

#### 阶段 2：诱导挂载镜像并绕过 Gatekeeper 未签名警告

* **行为序列与强迫交互**：
  1. 受害者下载并双击挂载磁盘镜像 `Mixed In Key 8.dmg`（挂载至 `/Volumes/Mixed In Key 8/`），点击运行其中的 `Mixed In Key 8.pkg`。
  2. 由于 `Mixed In Key 8.pkg` 完全未经过开发者代码签名（`errSecCSUnsigned`），macOS Gatekeeper 弹出安全拦截提示，要求用户明确同意打开未知/未签名安装包。
  3. 试图安装盗版或破解软件的用户倾向于将未签名提示视为“破解版正常现象”，主动忽略系统告警并点击“打开（Open）”，放行安装器进入安装流程。
* **真实诱骗原话 / 界面文案**：

> **【系统与安装包校验状态（分析工具实测核验界面）】**
> * `"Mixed In Key 8 is not signed"`（Mixed In Key 8 未签名）
> * `"sign auth: unsigned ('errSecCSUnsigned')"`（签名状态：未签名 `errSecCSUnsigned`）

![阶段 2 实景（报告原图）：Suspicious Package 显示 Mixed In Key 8.pkg 为未签名安装包（errSecCSUnsigned）](../../../../assets/report_screenshots/p1_perm/objective-see-org-7d41bd14de_82212009.png)

#### 阶段 3：借标准安装向导与 AppleScript 认证框诱骗输入管理员密码提权

* **行为序列与强迫交互**：
  1. 放行后，macOS 系统标准安装器（`Installer.app`）启动 `Mixed In Key 8.pkg` 安装向导。
  2. 由于安装过程需要向 `/Applications` 与系统目录写入文件，安装向导在授权步骤向受害者请求管理员密码以获取 `root` 权限；受害者误以为这是完成商业软件安装与“打补丁（patch）”的常规操作，遂输入管理员密码授权。
  3. 获取 `root` 权限后，安装器以 `user: 0` 身份执行内嵌的 `postinstall` 后置脚本，创建 `/Library/mixednkey` 目录，将 `/Applications/Utils/patch` 移动并重命名为 `/Library/mixednkey/toolroomd`，赋予可执行权限并在后台启动。
  4. 若后续 `toolroomd` 在非 `root` 环境下运行（且未传入 `--noroot` 参数），其内置的 `ei_rootgainer_main` 与 `run_daemon` 逻辑还会进一步调用 `osascript` 弹出带 `"with administrator privileges"` 的系统密码认证弹窗，以执行 `sudo` 或加载系统级守护进程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（安装器提权与命令行提示逻辑）】**
> * 安装包在安装过程中通过标准安装向导界面请求 `root` 管理员权限，促使 `postinstall` 脚本及其释放的 `toolroomd` 二进制文件同步以 `root` 权限运行；在非 `root` 环境下运行时，`ei_rootgainer_main` 模块通过 AppleScript 触发管理员认证框要求授权，并在调试字符串中包含 `"This application has to be run by root"`（此应用程序必须以 root 身份运行）及 `system.privilege.admin` 权限标识。

#### 阶段 4：终止安全软件、双层持久化、全局窃密与勒索收割

* **行为序列与强迫交互**：
  1. **对抗分析与清理安全软件**：`toolroomd` 启动后依次检测沙箱时间加速（`is_virtual_mchn`）、调试器标志（`sysctl` 检查 `P_TRACED`）并调用 `ptrace(PT_DENY_ATTACH)` 阻止附加调试；随后调用 `kill_unwanted` 枚举进程并强行终止系统中的安全防护软件（包括 `Little Snitch`、`Kaspersky`、`Norton`、`Avast`、`DrWeb`、`Mcaffee`、`Bitdefender`、`Bullguard`）。
  2. **多点持久化与可执行体感染**：恶意程序将自身复制至 `~/Library/AppQuest/com.apple.questd`（若具 `root` 权限则同时写入 `/Library/AppQuest/com.apple.questd`），创建 `~/Library/LaunchAgents/com.apple.questd.plist` 与 `/Library/LaunchDaemons/com.apple.questd.plist`（标签为 `questd`，配置 `RunAtLoad` 与 `KeepAlive`），并在用户 `Library` 目录生成带随机字符的隐藏自救副本（如 `~/Library/.9W4S5dtNK`）及向宿主机其他可执行文件注入寄生代码。
  3. **窃密、键盘记录与远程控制**：利用 `CGEventTapCreate` / `CGEventTapEnable` 实施全局键盘记录；按正则扫描并向 C2 服务器（`andrewka6.pythonanywhere.com`、`167.71.237.219`）外传 SSH 私钥、证书与加密货币钱包文件（如 `*id_rsa*`、`*.pem`、`*.ppk`、`known_hosts`、`*.crt`、`*.pfx`、`*.p12`、`*key*.pdf/png/jpg/jpeg`、`*wallet*.pdf/png/jpg/jpeg`）。
  4. **文件加密与弹窗/文本勒索**：批量加密用户目录下的文档、图片、音视频、代码与归档文件（覆盖 `.doc`/`.docx`/`.pdf`/`.jpg`/`.mp4`/`.zip`/`.sqlite` 等数十种扩展名），在桌面等目录投递勒索信 `READ_ME_NOW.txt`，并通过 `osascript` 蜂鸣提示、语音播报、弹出严重警告弹窗及自动将比特币收款地址写入剪贴板，胁迫受害者在 72 小时内支付价值 50 美元的比特币。
* **真实诱骗原话 / 界面文案**：

> **【恶意弹窗文案（`osascript` critical alert 弹窗文本）】**
> * `"Your files are encrypted"`（你的文件已被加密）
> * `"Many of your important documents, photos, videos, images and other files are no longer accessible because they have been encrypted. Maybe you are busy looking for a way to recover your files, but do not waste your time. Nobody can recover your files without our decryption service. We guarantee however that you can recover your files safely and easily and this will cost you 50 USD without any additional fees. Our offer is valid FOR 3 DAYS (starting now!). Full details can be found in the file: READ_ME_NOW.txt located on your Desktop"`（你的许多重要文档、照片、视频、图片及其他文件因已被加密而无法访问。你可能正忙于寻找恢复文件的方法，但不要浪费时间。没有我们的解密服务，无人能恢复你的文件。不过我们保证你可以安全轻松地恢复文件，只需支付 50 美元且无任何额外费用。我们的报价自此刻起 3 天内有效。完整详情见桌面文件 `READ_ME_NOW.txt`。）
>
> **【桌面勒索信全文（`READ_ME_NOW.txt`）】**
> * `"YOUR IMPORTANT FILES ARE ENCRYPTED"`（你的重要文件已被加密）
> * `"We use 256-bit AES algorithm so it will take you more than a billion years to break this encryption without knowing the key (you can read Wikipedia about AES if you don't believe this statement). Anyways, we guarantee that you can recover your files safely and easily. This will require us to use some processing power, electricity and storage on our side, so there's a fixed processing fee of 50 USD. This is a one-time payment, no additional fees included. In order to accept this offer, you have to deposit payment within 72 hours (3 days) after receiving this message, otherwise this offer will expire and you will lose your files forever. Payment has to be deposited in Bitcoin based on Bitcoin/USD exchange rate at the moment of payment."`（我们使用 256 位 AES 算法……为安全轻松恢复文件，我们侧需消耗算力、电力与存储，因此收取固定 50 美元一次性处理费。须在收到本消息后 72 小时即 3 天内按当前比特币/美元汇率存入比特币，否则报价过期且文件将永久丢失。）

---


![阶段 1 实景（序列实拍参照）：面向开发与工具用户的构建/终端命令授权与系统口令引导参照场景（深色终端窗口执行脚本命令，前端叠出原生黄色警告三角「Installer」密码请求弹窗，页面下方分步引导复制命令、终端粘贴回车并输入设备密码确认安装）](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

![阶段 3 实景（序列实拍参照）：macOS 系统设置「Input Monitoring（输入监听）」权限面板参照场景（界面说明允许下方应用在使用其他应用时监听键盘输入，列表项开关被红框与箭头标注以引导用户开启全局键击捕获）](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

### 真实样本静态逆向与代码对抗特征

* **安装包后置脚本提权链**：`Mixed In Key 8.pkg` 内的 `postinstall` 脚本在安装向导获取 `root` 后由 `/bin/sh`（`user: 0`）执行，将捆绑在 `/Applications/Utils/patch` 的无签名载荷移至 `/Library/mixednkey/toolroomd` 并赋权启动，绕过对主体 App 签名的单独校验（原版 `Mixed In Key 8` 应用保持有效签名不变）。
* **核心符号与功能模块化分布**：通过 `nm` 导出 `patch` 符号表可见三大功能组——反分析与防调试（`_is_virtual_mchn`、`_is_debugging`、`_prevent_trace`）、权限提升与持久化（`_ei_rootgainer_main`、`_acquire_root`、`_ei_persistence_main`、`_persist_executable`、`_ei_selfretain_main`、`_create_rescue_executable`、`_lfsc_pack_binary`）、键盘记录与勒索加密（`_CGEventTapCreate`、`_CGEventTapEnable`、`_eip_encrypt`、`__tp_encrypt`、`__generate_xkey`）以及内存动态加载符号（`_NSCreateObjectFileImageFromMemory`、`_NSLinkModule`）。
* **字符串加密与解密逻辑**：关键路径、C2 域名、目标文件正则与勒索提示语在 `__cstring` 段中加密存储，运行时由 `_ei_str` 初始化 `_eib_string_key`（经 `_eip_decrypt` 解出密钥 `"PPK76!dfa82^g"`）并调用 `_eib_secure_decode` 按需解密。
* **AppleScript 提权与持久化配置特征**：`ei_rootgainer_main` 与 `run_daemon` 使用 `osascript` 调用带 `with administrator privileges` 的 `do shell script` 请求提权或加载 `/Library/LaunchDaemons/com.apple.questd.plist`；`plist` 模板将 `Label` 设为 `questd`、`RunAtLoad` 与 `KeepAlive` 均设为 `true`，并在 `LaunchDaemons` 版本中以 `sudo /Library/AppQuest/com.apple.questd --silent` 作为启动参数。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX.EvilQuest Uncovered: part i: infection, persistence, and more! - Objective-See](https://objective-see.org/blog/blog_0x59.html)
  * [Detecting, Preventing, and Remediating EvilQuest Ransomware - Jamf](https://www.jamf.com/blog/detecting-preventing-and-remediating-evilquest-ransomware)
* 本案基于本地恶意样本实体及历史归档记录整理（归档内 `readme.txt` 附带参考线索：`hxxps://objective-see[.]com/blog/blog_0x59[.]html`）。
* **真实下载样本**：
* 核心载荷 SHA-256：`5a024ffabefa6082031dccdb1e74a7fec9f60f257cd0b1ab0f698ba2a5baca6b`（`EvilQuest/patch`）
* 归档包 SHA-256：`d71f49598c6865d54701fcda9b20b6224ec42e9d711e339d9b0b91ea12655b23`（`EvilQuest.zip`）
* 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.EvilQuest_5a024ffabefa_EvilQuest.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.EvilQuest_5a024ffabefa6082.bin`
* 本地解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5a024ffabefa6082\inner_extracted\5a024ffa_patch`
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] ThiefQuest捆绑盗版软件DMG安装向导诱导忽略告警实施勒索窃密.md`）：`b34738e181a6119f23e930476ae949fc0c7c4ded6efa003019fa946c4e5b287a`、`f8d91b8798bd9d5d348beab33604a540e13ce40b88adc096c8f1b3311187e6fa`
* [New Mac ransomware spreading through piracy - Malwarebytes ThreatDown](https://www.threatdown.com/blog/new-mac-ransomware-spreading-through-piracy)
* [OSX.ThiefQuest Data Stealer and Keylogger Distributed via Little Snitch Installer - Malwarebytes](https://www.malwarebytes.com/blog/detections/osx-thiefquest)
* [Ransom.OSX.EvilQuest Threat Analysis - Malwarebytes Labs](https://www.malwarebytes.com/blog/detections/ransom-osx-evilquest)
