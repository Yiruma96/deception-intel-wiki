# [事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案

* **攻击类型**：多语言跨平台后门与 macOS 间谍软件预加载器（伪装开源工具插件及苹果系统安全检查组件 `XProtectCheck` / `AppleAccountAssistant.app`，探测设备空闲状态并核验 TCC 屏幕录制、辅助功能与完全磁盘访问权限）
* **活跃时间与地区**：2023 年 2 月 – 2023 年 6 月（QRLog 投毒推特披露于 2023-02-10；VirusTotal 首批样本上传于 2023-04-18，后续样本上传于 2023-06-01 至 2023-06-06；Bitdefender 与 SentinelOne 分别于 2023-06-16 与 2023-06-28 发布分析） · 全球多个组织机构，已证实包含一家日本大型加密货币交易所（Japanese cryptocurrency exchange）
* **涉事软件与样本**：
  * **恶意家族**：`JokerSpy`（Bitdefender 检测名：`Trojan.Python.JokerSpy.A/B/C`、`Trojan.MAC.JokerSpy.A/B/C`）
  * **初始投递/疑似入口载体**：被木马化的开源 Java 二维码生成项目 `QRLog`（恶意代码植入 `QRCodeWriter.java`，释放 `p.dat` 与 `prefTmp.java`）；以及通过 `IntelliJ IDEA`（`/Applications/IntelliJ IDEA.app/Contents/MacOS/idea`）、`iTerm2`（`/Applications/iTerm.app/Contents/MacOS/iTerm2`）、`Visual Studio Code`（`/Applications/Visual Studio Code.app/Contents/MacOS/Electron`）触发执行的疑似恶意插件或依赖包
  * **核心后门与伪装组件**：Python 跨平台后门 `shared.dat`、`sh.py`（配置存于 `~/Public/Safari/sar.dat`）；释放的伪装苹果应用 `/Users/Shared/AppleAccount.tgz` -> `/Users/Shared/TempUser/AppleAccountAssistant.app`；Swift 编写的 macOS TCC 探测二进制 `xcc`（Launch Services 标识符：`com.apple.xprotectcheck`，代码目录标识：`XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`，内嵌构建路径 `/Users/joker/Downloads/Spy/XProtectCheck/`）；开源红队侦察工具 `SwiftBelt`（落地路径 `/Users/shared/sb`，输出至 `/Users/shared/sb.log`）
  * **C2 基础设施**：`https://www[.]git-hub[.]me/view.php`、`app.influmarket[.]org`、`45[.]76[.]238[.]53`、`45[.]77[.]123[.]18`
  * **权威报告披露哈希（SHA-1 / SHA-256）**：
    * `shared.dat`：SHA-1 `937a9811b3e5482eb8f96832454723d59229f945`（2023-04-18）、`c7d6ede0f6ac9f060ae53bb1db40a4fbe96f9ceb`（2023-06-01）
    * `sh.py`：SHA-1 `bd8626420ecfd1ab5f4576d83be35edecd8fa70e`（2023-06-01）；VirusTotal 截图对应 SHA-256 `aa951c053baf011d08f3a60a10c1d09bbac32f332413db5b38b8737558a08dc1`
    * `xcc`：SHA-1 `370a0bb4177eeebb2a75651a8addb0477b7d610b`（2023-06-01）、`76b790eb3bed4a625250b961a5dda86ca5cd3a11`（2023-06-01）、`1ed2c5ee95ab77f8e1c1f5e2bd246589526c6362`（2023-06-06 FAT 二进制）、`21ffda8a6a05a007ef92088f99ab54485cfe473d`
    * `QRLog` 相关：`QRCodeWriter.java` SHA-1 `2234c9fc3c3d340f0367c49c6599379b96544b5a`；`QRLog sample.zip` SHA-1 `c304aef96a783a39aedf1af30de5d5f1c33c68ca`；`SwiftBelt` SHA-1 `1f99081affd7bef83d44e0072eb860d515893698`
  * **关联本地高危 TCC 监控实样**：无签名 x86_64 Mach-O（SHA-256：`f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794`，体积 `98,304` 字节；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-TCCSpy_f409b059205d9a77.macho`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借木马化开发工具链与开源二维码项目植入初始后门

* **行为序列与强迫交互**：
  1. 2023 年 2 月，安全研究者 Mauro Eldritch 披露了名为 `QRLog` 的恶意开源二维码生成工具：攻击者将恶意代码埋藏在看似正常的开源 Java 项目文件 `QRCodeWriter.java` 中。
  2. 目标人员运行该工具后，`QRLog` 首先检测宿主操作系统（Windows 或类 Unix 的 macOS/Linux）并适配路径分隔符，随后解码内嵌的 Base64 载荷写入临时目录并执行，向 C2 服务器 `hxxps[:]//www[.]git-hub[.]me/view.php` 发起通信。
  3. 收到 C2 特定响应后，`QRLog` 在 `$TEMP` 目录写入 `p.dat` 与 `prefTmp.java` 并执行后者，从而向攻击者建立反向 Shell，赋予攻击者初步的远程命令执行权限。
  4. 在 Elastic 对受害企业（含日本某加密货币交易所）的溯源中，研究人员还观察到多起由开发者常用工具（`IntelliJ IDEA`、`iTerm2`、`Visual Studio Code`）拉起恶意组件的记录，提示攻击者可能同样通过木马化的 IDE 插件或第三方开发依赖完成初始入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：部署跨平台 Python 后门并释放伪装系统助手应用

* **行为序列与强迫交互**：
  1. 取得初步立足点后，攻击者向受害终端投放两个跨平台 Python 后门 `shared.dat` 与 `sh.py`（后者在 VirusTotal 上传初期检出率极低，仅 6/60 家引擎报毒）。
  2. `shared.dat` 通过 `rot13` 替换混淆路径与关键字，生成唯一设备 UID（并据此命名临时文件 `<uid>.dat`），以 `GITHUB_REQ` / `GITHUB_RES` 自定义数据包格式轮询硬编码 C2（同样指向 `www[.]git-hub[.]me/view.php`），支持四类指令：`501`（采集时间、用户名、主机名、系统版本、`ifconfig -a`、`ps -ef` 等信息并写入 `b.dat`）、`502 CmdExec`（经 Base64 编解码执行 `subprocess.Popen` 命令）、`503 DownExec` 及 `504 KillSelf`。
  3. 在 macOS 设备上执行 `503 DownExec` 时，`shared.dat` 将服务器下发的 Base64 归档解码写入 `/Users/Shared/AppleAccount.tgz`，解压至 `/Users/Shared` 目录后，直接打开伪装成苹果官方账户组件的 `/Users/Shared/TempUser/AppleAccountAssistant.app`。
  4. 另一 Python 后门 `sh.py` 将配置（9 位 UID、`SleepCycleMin`、双 `ServerUrl`，例如 `app.influmarket[.]org`）经 Base64 编码后持久化保存于 `~/Public/Safari/sar.dat`，默认每 5 秒向 C2 发送心跳并支持 `l`（列目录）、`c`/`xs`/`xsi`（执行命令）、`u`/`d`（上传下载）等全套远控指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Bitdefender 披露的 JokerSpy Python 后门 sh.py 在 VirusTotal 的早期检测结果截图（6/60 引擎检出为 Trojan.Python.JokerSpy.A）](../../../../assets/report_screenshots/p1_perm/www-bitdefender-com-2f4fd84b06_d044e972.png)

#### 阶段 3：伪装 XProtect 组件部署 `xcc` 侦察 TCC 隐私权限与窗口空闲态

* **行为序列与强迫交互**：
  1. 在 Bitdefender 与 Elastic 分析的两起已知入侵事件中，均观测到一个仅针对 macOS 12 及以上版本的 Swift 编写 Mach-O 二进制组件 `xcc`。
  2. `xcc` 采用临时自签名（`ad-hoc`，未关联受认可的 Apple Developer ID），却在 Launch Services 标识符中伪装为苹果内置安全机制 `com.apple.xprotectcheck`，并将代码标识符设为 `XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4`。
  3. 执行后，`xcc` 系统性探测当前主机与前台应用的隐私控制状态，并将结果打印至标准输出 `stdout`：
     * 调用 `SystemIdleTime()` 查询 `IOServiceMatching()` 与 `IOHIDSystem` 的 `HIDIdleTime` 值，精准掌握用户最近一次键鼠/触控板交互距今的空闲时长，以便选择用户离席或无操作时段发起后续监控动作；
     * 通过 `frontmostApplication` 获取 `getTopWindowApp`（当前前台激活应用）及屏幕锁定/解锁状态；
     * 核验当前活跃应用及进程在苹果 TCC（Transparency, Consent and Control，透明度、同意与控制）框架下的高危权限状态，包括 **完全磁盘访问权限（Full Disk Access）**、**屏幕录制（Screen Recording，调用 `CGPreflightScreenCaptureAccess()`）** 以及 **辅助功能（Accessibility，调用 `AXIsProcessTrusted()`）**。
  4. 关联本地同类 `macOS-TCCSpy` 无签名 98 KB x86_64 监控二进制实样（`f409b059`）进一步印证了获权后的底层利用能力：直接链接 `CoreGraphics` 与 `CoreFoundation`，并通过 `CGEventTapCreate` 建立全局键盘事件监听 tap，实现对用户跨进程击键与屏幕内容的捕获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`xcc` 在报道中作为权限与环境探测前哨运行，在终端标准输出打印状态信息，未附带公开的 GUI 弹窗文本截图）。

#### 阶段 4：借助开源侦察工具 `SwiftBelt` 与持久后门实施信息窃取

* **行为序列与强迫交互**：
  1. 在针对日本加密货币交易所的攻击链中，攻击者利用 `sh.py` 投放并执行开源 macOS 红队枚举工具 `SwiftBelt`：`/bin/sh -c /users/shared/sb > /users/shared/sb.log 2>&1`，系统性收集本机凭证、配置与权限信息。
  2. 结合 `xcc` 对 TCC 屏幕录制、辅助功能与完全磁盘访问权限的核验结果以及用户空闲时段画像，攻击者可据此调度后续屏幕监控与数据外传组件（Bitdefender 指出样本构建路径 `/Users/joker/Downloads/Spy/XProtectCheck/` 明确指向其间谍监控用途），并通过 `sh.py` 的 `d` 指令分批 Base64 回传敏感文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 1 实景（同行为序列真实参照）：冒充 com.apple.audio.driver2 等系统驱动或辅助组件弹出 macOS 管理员密码授权框以降低用户警惕](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同行为序列真实参照）：macOS 系统设置「输入监听（Input Monitoring）」面板，红框与箭头引导用户在列表中勾选开启目标服务开关以允许跨应用监听键盘输入](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

### 真实样本静态逆向与代码对抗特征

* **`xcc`（`com.apple.xprotectcheck`）代码签名与 TCC 探测接口（来自 SentinelOne 与 Bitdefender 逆向分析）**：
  * `codesign` 信息显示其为双架构通用二进制（`x86_64` + `arm64`），采用无受信任开发者身份的 `adhoc` 签名并伪装苹果 `XProtectCheck` 前缀：
  ```text
  Identifier=XProtectCheck-55554944f74096a836b73310bd55d97d1dff5cd4
  Format=Mach-O universal (x86_64 arm64)
  CodeDirectory v=20400 size=911 flags=0x2(adhoc) hashes=17+7 location=embedded
  Hash type=sha256 size=32
  CandidateCDHash sha256=89706d1258b6f1c165ff8d1d6d13346e02b48e22
  CandidateCDHashFull sha256=89706d1258b6f1c165ff8d1d6d13346e02b48e22d1a741ff451d1cb6ba81bab2
  Signature=adhoc
  Info.plist=not bound
  TeamIdentifier=not set
  Sealed Resources=none
  # designated => cdhash H"89706d1258b6f1c165ff8d1d6d13346e02b48e22" or cdhash H"9860c28299d58e71540c64e56c709aa619cfac27"
  ```
  * **关键系统 API 与路径特征**：
    * 辅助功能与录屏权限核验：`AXIsProcessTrusted`、`CGPreflightScreenCaptureAccess()`、`getTopWindowApp`（读取 `frontmostApplication`）；
    * 设备空闲时间探测：`SystemIdleTime()` 调用 `IOServiceMatching()` 与 `IOHIDSystem` 查询 `HIDIdleTime`；
    * 遗留调试路径：`/Users/joker/Downloads/Spy/XProtectCheck/`。
* **`sh.py` 跨平台后门指令与 `SwiftBelt` 调用（来自 Bitdefender 与 SentinelOne）**：
  * 配置存储于 `~/Public/Safari/sar.dat`（Base64 编码），包含 `UID`、`SleepCycleMin` 与双元素 `ServerUrl` 数组。
  * `process_command` 支持指令：`l`（列文件）、`c`（命令执行输出）、`cd`（切换目录）、`xs` / `xsi`（`exec` 直接/Base64 解码执行）、`r`（删除文件/目录）、`e`（带参执行路径文件）、`u`（Base64 解码写入文件）、`d`（读取文件分批 Base64 外传）、`g` / `w`（读写配置）。
  * 投放枚举工具执行命令：
  ```sh
  /bin/sh -c /users/shared/sb > /users/shared/sb.log 2>&1
  ```
* **关联本地实样静态核验（`macOS-TCCSpy`，SHA-256：`f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794`）**：
  * **基础形态**：`98,304` 字节 `x86_64` 裸 Mach-O（magic `cffaedfe07000001`，`ncmds=18`），无 App bundle 外壳，完全未签名（`code_sig.signed=false`，证书数组为空）。
  * **符号表剥离与静态极简对抗**：本地符号表被完全剥离（`sym_count=0`，`objc_classes`、`objc_methods`、`urls` 均为空），静态可见字符串面极薄，仅显式链接三大系统框架：`CoreFoundation`、`CoreGraphics` 与 `Security`（`/System/Library/Frameworks/Security[.]framework/Versions/A/Security`）。
  * **TCC 高危监听能力**：在样本指纹档案关联核验中命中 TCC 敏感 API `CGEventTapCreate`，具备在获得输入监听/辅助功能授权后截获全局键盘事件的能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fragments of Cross-Platform Backdoor Hint at Larger Mac OS Attack - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/fragments-of-cross-platform-backdoor-hint-at-larger-mac-os-attack)
  * [JokerSpy | Unknown Adversary Targeting Organizations with Multi-Stage macOS Malware - SentinelOne](https://www.sentinelone.com/blog/jokerspy-unknown-adversary-targeting-organizations-with-multi-stage-macos-malware)
* **真实下载样本**：
  * `macOS-TCCSpy` 无签名 TCC 监听二进制：SHA-256 `f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794`（来源：MalwareBazaar；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-TCCSpy_f409b059205d_f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-TCCSpy_f409b059205d9a77.macho`）
* [The Mac Malware of 2023: JokerSpy Spotlight FDA Probing and Backdoor Analysis - Objective-See](https://objective-see.org/blog/blog_0x77.html)
* 无新增外部网页报告（本篇为本地 MalwareBazaar 样本独立逆向归档；关联主事件见 `[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案`）。
* 来源池：`MalwareBazaar`（macOS 本地验证样本库）
* 完整 SHA-256：`f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794`（加密归档 SHA-256：`2f65e0b9cd6c8100bc430cb0d318e9cd902aa3e5ca869e1576e9a1a6ccc31ac9`）
* 本地样本总库归档路径：
* `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/macOS-TCCSpy_f409b059205d_f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip`
* `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/macOS-TCCSpy_f409b059205d9a77.macho`
