# [APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动

* **攻击类型**：国家级 APT 定向间谍软件投递与 macOS / 跨平台持久化监控（PDF 捆绑诱饵加载器、系统组件马甲伪装、LaunchAgents/LaunchDaemons 驻留、安全框架与通讯录访问、跨平台 JAR 远控木马）
* **活跃时间与地区**：2016 年起持续活跃（Unit 42 于 2016 年 9 月披露 `OSX.Komplex`；Intego 披露 `OSX.CallMe`；Objective-See 收录 `OSX.CDDS` 含 `2019`、`2021` 版本组件；EFF 与 Lookout 联合披露 Dark Caracal `CrossRAT`） · 靶向外交机构、航天规划领域及特定社会活动人士（含藏人活动人士等） · 原文与本地样本档案未披露具体发案起数、感染总量或经济损失金额。
* **涉事软件与样本**：
  * **恶意家族**：`OSX.Komplex`（APT28 / Sofacy）、`OSX.CallMe`、`OSX.CDDS`、`CrossRAT`（Dark Caracal）
  * **伪装载体与系统标识**：
    * `OSX.Komplex`：捆绑加载器 `binder`（配套组件 `kextd`），持久化 plist 伪装为 `com.apple.updates.plist`（或 `apple_update.plist`），外联探测串含 `http://www.google.com`、`http://www.iec.ch`
    * `OSX.CDDS`：监控客户端 `client`（同包配套 `UserAgent_v2019`、`UserAgent_v2021`、`installer_v2021`、`kAgent`、`at`、`arch` 及 `install_flash_player_osx.dmg`），持久化项伪装为 `/Library/LaunchAgents/com.UserAgent.va.plist`，通过 `http://cgi1.apnic.net/cgi-bin/my-ip.php` 探测公网 IP
    * `OSX.CallMe`：定向间谍载荷 `CallMe`，持久化服务名伪装为 `systm`（同时写入 `/Library/LaunchDaemons/systm` 与 `/Users/%s/Library/LaunchAgents/systm`）
    * `CrossRAT`：跨平台 Java 归档载荷 `hmar6.jar`（诱骗目标安装 Java 运行环境后执行）
  * **签名证书**：`OSX.Komplex`、`OSX.CallMe`、`OSX.CDDS` 实测 Mach-O 二进制均无代码签名证书（`signed=false`，证书与 Entitlements 均为空）；`CrossRAT` 为未签名跨平台 Java JAR/ZIP 归档
  * **高危 API 与框架**：`NSTask`、`_system`、`_dlopen`、`_popen`、`/bin/sh`、`/bin/bash`、`Security.framework`、`AddressBook.framework`、`launchctl`、`pthread_mutexattr_init`
  * **实测样本 SHA-256 与本地样本总库路径**：
    * `OSX.Komplex`（`Komplex/binder`，`1,766,908` 字节 x86_64 Mach-O）：`2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Komplex_2a06f142d87b_Komplex.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Komplex_2a06f142d87bd9b6.bin`（同包第二 Mach-O 组件 `Komplex/kextd`：`89,116` 字节，SHA-256：`227b7fe495ad9951aebf0aae3c317c1ac526cdd255953f111341b0b11be3bbc5`）
    * `OSX.CallMe`（`CallMe/CallMe`，`104,140` 字节 i386 Mach-O）：`c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CallMe_c4b6845e50fd_CallMe.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CallMe_c4b6845e50fd4dce.bin`
    * `OSX.CDDS`（`CDDS/client`，`2,816,772` 字节 x86_64 Mach-O）：`623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CDDS_623f99cbe20a_CDDS.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CDDS_623f99cbe20af8b7.bin`
    * `CrossRAT`（`CrossRat/hmar6.jar`，`222,543` 字节 JAR/ZIP）：`15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649` | `样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/CrossRAT-DarkCaracal_15af5bbf3c8d_CrossRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/CrossRAT-DarkCaracal_15af5bbf3c8d5e5d.jar`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉投递与文档/安装包伪装接触

* **行为序列与强迫交互**：
  1. **APT28 `OSX.Komplex`（PDF 捆绑加载器路线）**：攻击者通过鱼叉邮件或定向链接向外交与航空航天领域目标投递捆绑压缩包或 DMG，内含表面伪装为常规 PDF 文档的恶意应用包及首阶段加载器 `binder`。
  2. **Dark Caracal `CrossRAT`（跨平台 JRE 诱骗路线）**：攻击者通过定向社交工程投递单份跨平台载荷 `hmar6.jar`（`222,543` 字节），并以“打开文档或运行程序需要 Java 运行环境”为名诱导目标安装 JRE，借跨平台 JAR 同时覆盖 Windows、macOS 与 Linux 终端。
  3. **`OSX.CDDS` 与 `OSX.CallMe`（定向社会活动人士投递路线）**：`OSX.CDDS` 归档内包含 `install_flash_player_osx.dmg`、`installer_v2021` 等安装器诱饵及 `UserAgent_v2019`/`UserAgent_v2021` 组件；`OSX.CallMe`（`44,382` 字节归档，内层载荷 `104,140` 字节）则据 Intego 披露用于针对藏人社会活动人士的鱼叉攻击投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗邮件正文或界面原话；已知 `OSX.CDDS` 归档中使用 `install_flash_player_osx.dmg` 作为 Flash Player 安装器伪装文件名，`OSX.Komplex` 内含 `http://www.google.com` 与 `http://www.iec.ch`（国际电工委员会域名）探测/主题线索。

#### 阶段 2：冷启动执行、系统马甲伪装与持久化驻留

* **行为序列与强迫交互**：
  1. **`OSX.Komplex` 首阶段掩护与释放**：目标双击无签名 Mach-O 载荷 `binder` 后（若遇 Gatekeeper 提示需依赖右键“打开”绕过），加载器前台展示正常诱饵文档画面作掩护，无任何安全警告或交互按钮；后台通过 `NSTask`、`_system` 与 `_dlopen` 执行内嵌 Shell 脚本并加载后续组件（同包包含 `kextd`）。
  2. **`OSX.Komplex` 伪装苹果更新持久化**：内嵌脚本在用户目录创建 `LaunchAgents` 文件夹，将 `/Users/Shared/com.apple.updates.plist` 复制到 `$HOME/Library/LaunchAgents/`，随后执行 `launchctl load -w ~/Library/LaunchAgents/com.apple.updates.plist` 完成登录自启驻留，以系统更新文件名规避排查。
  3. **`OSX.CallMe` 双路径提权持久化**：`CallMe` 不渲染任何诱导窗口或假密码框，静默驻留后台；通过 `writeToFile:atomically:` 与 `/bin/bash` 分别写入用户级 `/Users/%s/Library/LaunchAgents/systm`，并尝试借助 `sudo cp -f %s /Library/LaunchDaemons/systm` 写入系统级守护进程，再用 `launchctl load %s` 加载，服务名 `systm` 近似系统组件命名。
  4. **`OSX.CDDS` 防撤权式自启重载**：`CDDS/client` 将持久化配置伪装为 `/Library/LaunchAgents/com.UserAgent.va.plist`，在命令中串联 `launchctl unload -w` 与 `launchctl load -w` 强制覆盖 `disabled` 禁用状态，确保被人工禁用后仍可重新激活常驻。
* **真实诱骗原话 / 界面文案**：各载荷本阶段均以无 UI 后台静默执行或系统进程名伪装为主，未自绘诱骗弹窗；其中 `OSX.Komplex` 使用 `com.apple.updates.plist`、`OSX.CDDS` 使用 `com.UserAgent.va.plist`、`OSX.CallMe` 使用 `systm` 作为系统级名称伪装。

#### 阶段 3：系统授权触发与本地环境探测

* **行为序列与强迫交互**：
  1. **`OSX.CallMe` 框架权限访问**：`CallMe` 二进制链接系统 `AddressBook.framework` 与 `Security.framework`，首次尝试访问本地通讯录数据时将触发 macOS 原生联系人访问授权（或系统安全框架凭据访问）。
  2. **`OSX.CDDS` 原生辅助功能借势授权与 IP 探测**：据 Objective-See 对 `CDDS` 家族的公开分析，其运行时依赖系统原生辅助功能授权提示诱导目标在“系统设置”中放行；同时实测 `CDDS/client` 内含 `curl -o %s http://cgi1.apnic.net/cgi-bin/my-ip.php` 命令，在本地采集终端公网出口 IP。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用自绘引导文案；各载荷未包含 `NSAlert` 或 `osascript` 自绘密码框字符串，权限提示依赖操作系统原生授权弹窗呈现。

#### 阶段 4：情报收割、多线程监听与隐蔽回传

* **行为序列与强迫交互**：
  1. **`OSX.Komplex` 二阶段回连**：持久化脚本常驻后，结合同包组件 `kextd` 及二阶段载荷（与 `XAgent` 共同构成 APT28 macOS 杀伤链）建立长期远控与间谍采集能力。
  2. **`OSX.CallMe` 通道执行与情报导出**：通过 `_popen` 与 `_system$UNIX2003` 打开双向 Shell 管道接收远端指令并执行，结合 `AddressBook.framework` 与 `Security.framework` 导出目标社交联系人网络与安全凭据。
  3. **`OSX.CDDS` 多线程采集与自定义状态协议外传**：`CDDS/client` 导入 `_pthread_mutexattr_init` 与 `_pthread_mutexattr_settype` 支撑多线程监控同步，集成网络流量、屏幕及击键采集能力（公开分析披露其结合 `libpcap` 与辅助功能接口），并通过 `CDDSClientStatus` / `CDDSClearDataRequest` 自定义二进制状态协议向服务端回传并清理数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`OSX.Komplex`（`2a06f142_binder`）核心实证特征**：
  * **文件结构与签名**：64 位 `x86_64` Mach-O（magic `cffaedfe`，`CPUTYPE=0x01000007`），`1,766,908` 字节，`ncmds=17`，`sym_count=484`；`code_sig.signed=false`（无签名、无 `signing_id`、无证书与 Entitlements）。同 ZIP 归档还包含第二 Mach-O 组件 `Komplex/kextd`（`89,116` 字节，SHA-256：`227b7fe495ad9951aebf0aae3c317c1ac526cdd255953f111341b0b11be3bbc5`）与 `readme.txt`。
  * **导入符号与框架**：链接 `CoreFoundation`、`Foundation`、`libobjc.A`，导入符号含 `_OBJC_CLASS_$_NSTask`、`_system`、`_dlopen`。
  * **明文内嵌持久化脚本与外部 URL 字符串**：
    ```sh
    mkdir -p ~/Library/LaunchAgents/ &> /dev/null
    cp /Users/Shared/com.apple.updates.plist $HOME/Library/LaunchAgents/
    launchctl load -w ~/Library/LaunchAgents/com.apple.updates.plist
    ```
    * 二进制明文字符串含 `http://www.google.com`、`http://www.iec.ch` 及 Apple Property List DTD 定义地址 `http://www.apple.com/DTDs/PropertyList-1.0.dtd`。

* **`OSX.CallMe`（`c4b6845e_CallMe`）核心实证特征**：
  * **文件结构与签名**：32 位 `i386` Mach-O（magic `cefaedfe`），`104,140` 字节，含 `234` 个符号，无代码签名（`signed=false`）。
  * **系统框架与命令执行符号**：导入 `_popen` 与 `_system$UNIX2003`；引用路径 `/System/Library/Frameworks/Security.framework/Versions/A/Security` 与 `/bin/bash`，静态框架列表包含 `AddressBook` 与 `Security`。
  * **双路径 launchd 持久化模板与写入 API**：
    ```text
    sudo cp -f %s /Library/LaunchDaemons/systm
    /Users/%s/Library/LaunchAgents/systm
    launchctl load %s
    writeToFile:atomically:
    ```

* **`OSX.CDDS`（`623f99cb_client`）核心实证特征**：
  * **文件结构与签名**：`x86_64` Mach-O（magic `cffaedfe`），`2,816,772` 字节，含 `909` 个符号，无代码签名（`bin_certs` 为空）。归档内同步包含配套组件 `kAgent`（`67,376` 字节 Mach-O，SHA-256 前缀 `570cd76b...bdbe6`）、`UserAgent_v2019`、`UserAgent_v2021`、`installer_v2021`、`at`、`arch` 及诱饵镜像 `install_flash_player_osx.dmg`。
  * **导入符号、防撤权重载与公网 IP 探测**：
    * 导入符号：`_system`、`_pthread_mutexattr_init`、`_pthread_mutexattr_settype`。
    * 明文持久化与公网探测命令：
    ```sh
    /Library/LaunchAgents/com.UserAgent.va.plist
    launchctl unload -w
    launchctl load -w
    curl -o %s http://cgi1.apnic.net/cgi-bin/my-ip.php
    ```
    * 自定义二进制通信协议标识：`CDDSClientStatus`、`CDDSClearDataRequest`、`com.UserAgent.va`。

* **`CrossRAT`（`hmar6.jar`）核心实证特征**：
  * **文件结构**：标准跨平台 Java 归档容器（ZIP/JAR header magic `504b030414000808`），体积 `222,543` 字节，SHA-256 为 `15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649`，以单一 JAR 包形式面向 Windows、macOS、Linux 多端运行环境投递。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: Sofacy's 'Komplex' OS X Trojan](http://researchcenter.paloaltonetworks.com/2016/09/unit42-sofacys-komplex-os-x-trojan/)
  * [Intego: New Targeted Attack on Tibetan Activists Using OS X Discovered (CallMe)](https://www.intego.com/mac-security-blog/new-targeted-attack-on-tibetan-activists-using-os-x-discovered/)
* **真实下载样本**：
  * **OSX.Komplex (`binder`)**：[VirusTotal](https://www.virustotal.com/#/file/2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134/) | SHA-256: `2a06f142d87bd9b66621a30088683d6fcec019ba5cc9e5793e54f8d920ab0134` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.Komplex_2a06f142d87b_Komplex.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.Komplex_2a06f142d87bd9b6.bin`
  * **OSX.CallMe (`CallMe`)**：[VirusTotal](https://www.virustotal.com/#/file/c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7/) | SHA-256: `c4b6845e50fd4dce0fa69b25c7e9f7d25e6a04bbca23c279cc13f8b274d865c7` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CallMe_c4b6845e50fd_CallMe.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CallMe_c4b6845e50fd4dce.bin`
  * **OSX.CDDS (`client`)**：SHA-256: `623f99cbe20af8b79cbfea7f485d47d3462d927153d24cac4745d7043c15619a` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.CDDS_623f99cbe20a_CDDS.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.CDDS_623f99cbe20af8b7.bin`
  * **Dark Caracal (`CrossRAT / hmar6.jar`)**：SHA-256: `15af5bbf3c8d5e5db41fd7c3d722e8b247b40f2da747d5c334f7fd80b715a649` | 本地路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/raw_archives/CrossRAT-DarkCaracal_15af5bbf3c8d_CrossRAT.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Cross-Platform/malicious_samples/payloads/CrossRAT-DarkCaracal_15af5bbf3c8d5e5d.jar`
