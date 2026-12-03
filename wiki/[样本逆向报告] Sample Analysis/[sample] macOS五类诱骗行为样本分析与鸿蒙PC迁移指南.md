# macOS 五类权限与密码诱骗行为样本分析与鸿蒙 PC 迁移指南

> **文档定位**：面向项目研发与测试同事的**样本诱导手法、窗口界面还原、逐字诱骗文案、权威公开报告索引与鸿蒙 PC 迁移落地交接报告**。  
> **更新日期**：2026-11-24 ｜ **配套 PPT**：[`macOS诱骗机制拆解与鸿蒙PC六大场景推演.pptx`](./macOS诱骗机制拆解与鸿蒙PC六大场景推演.pptx) ｜ **样本总索引**：[`sample_index.json`](./sample_index.json) / [`sample_index.csv`](./sample_index.csv)  
> **视觉与报告说明**：本交接包已完整收录 **9 张从真实恶意 `.dmg` 提取的原始安装诱导背景图**（[`window_visuals/real_dmg_backgrounds/`](./window_visuals/real_dmg_backgrounds/)）及 **8 张按真实样本源码逐字 1:1 绘制的 macOS 窗口界面还原图**（[`window_visuals/rendered_windows/`](./window_visuals/rendered_windows/)）。每类行为子目录下的 **`DEEP_STATIC_ANALYSIS.md`** 均含完整窗口界面图、逐字原文对照表、脱敏代码与外部权威厂商分析链接（SentinelOne / Huntress / Jamf / Elastic / Kandji / Unit 42 / ESET / Kaspersky / Iru / Objective-See）；原始机器可读静态元数据归档于各子目录 `dossiers/*.json`。本仓库不包含任何活体恶意可执行文件或 API Key。

---

## 1. 一页看懂全局：5 类核心行为 × 12 个构造样本 × UTG 两档采集边界

剥离「应用启动前的 DMG 背景图诱导」与「浏览器剪贴板命令执行（已有独立 C++ 轻量检测主干）」后，面向**未知侧载应用运行态**的权限诱导与假密码框威胁，在 macOS 真实在野样本中收敛为清晰的 **5 类核心行为**。一期团队仅需构造 **8 个黑样本 Demo + 4 个白样本对照（共 12 个极简真机原型）**，即可打通从样本分析、UTG 采集到端侧智能体事后研判的完整闭环。

### 1.1 五类行为总览与鸿蒙 PC 样本构造清单

| 行为编号 | macOS 在野恶意行为 | 本报告精选真实 macOS 代表样本 | 鸿蒙 PC **黑样本 Demo（8 个）** | 配套**白样本对照（4 类）** | **当前纯 UTG 能否检出？** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **行为 1** | **高仿系统密码弹窗窃密**（1A 原生/脚本循环索密 + 1B 自绘框架索密） | `AmosStealer (zoom.scpt)`、`MacSync (2026)`、`Banshee`、`PamStealer`、`FlexibleFerret`；自绘：`MacSync (SPAM.zip)`、`FlutterShell`、`CreativeUpdate` | **黑 1A**：ArkUI `CustomDialog` 仿系统登录密码框 + 重弹<br>**黑 1B**：`WebView`/`Canvas` 自绘假密码框 | **白 1**：密码保险库自有主密码（`KeePassXC` / `Cryptomator`）+ 系统原生 `UserIAM` | **1A**：补 `bundleName` 稳检（一档）<br>**1B**：纯 UTG 空文本盲区，需局部自绘 OCR（二档） |
| **行为 2** | **名不副实的过权索取 / 绕过安全 Picker**（录屏 / 全盘 / 键盘监听） | 录屏：`AoboKeylogger`、`CloudMensis`<br>全盘：`InspectorCleaner.app`（纯编译 `.nib`）<br>键监：`ElectrumStealer`、`CGEventTap` Mach-O | **黑 2A**：假会议修复/壁纸逼开永久录屏<br>**黑 2B**：假 PDF/清理工具逼开全盘<br>**黑 2C**：假游戏加速/音效逼开键监 | **白 2**：专业录屏（`QuickRecorder`）、彻底卸载（`Pearcleaner`）、专业改键（`Karabiner-Elements`） | **基本可检（一档主力）**：UTG 主界面功能 vs 索权级差 + BMS 静态查表降误报 |
| **行为 3** | **冷启动假报错胁迫 + 深链跳系统设置** | `PasivRobber (77MB)`、`Hovdy (AsTHT)`、`SafariUpdate.dmg` | **黑 3**：冷启动零业务呈现 + 假错误码 `-10810` 无跳过按钮 + `openPermissionOnSetting` | **白 3**：先入主界面再按需温和引导（`DeskPad` / `Vorta`） | **最稳检（纯 UTG 直接闭环）**：状态流天生暴露「冷启动报错 → 无退路 → 跳设置」 |
| **行为 4** | **温和理由骗「设备控制」后级联自动勾选 / 防撤权** | `fda_worker.sample (2026, AXUIElement 自动化)`、`BackTrack`、`Mokes` | **黑 4**：先温和骗 `CONTROL_DEVICE`，再向设置页注入合成点击或抢焦点防撤权 | **白 4**：合法窗口分屏工具（`Rectangle`），绝不触碰系统设置页 | **自动勾选纯 UTG 检不出（硬盲区）**：需窗口合成器输入源标记（二档依赖，一期不硬承诺） |
| **行为 5** | **冒充系统身份 / 后台隐身延迟突袭** | `ColdRoot (LSUIElement)`、`Chrome-App(upd)`、`AmnesiaStealer (SystemSettings.icns)` | **黑 5**：三方侧载包名静默一段时间后突弹冒充“HarmonyOS 系统安全服务”授权/口令窗 | 复用上述 4 类白样本（窗口身份与包名一致、由用户操作触发） | **补 2 个轻字段稳检（一档）**：UTG 每帧加 `timestamp_ms` + `window_owner_bundle` |

### 1.2 总体检测架构与采集分档

![总体架构](./visual_schematics/fig_system_overview.png)

- **一档采集（采集组本周在现有 UTG 插件内即可完成，无需等待内核/系统侧新接口）**：
  1. 维护未知侧载应用的**最近 3–5 帧环形缓存 + 锚点触发冻结**（跳系统设置页或出现密码/权限模态框时冻结前后 2–3 帧并做单窗 JSON 去壳）；
  2. UTG 每帧顺手增加 2 个轻字段：**`timestamp_ms`（时间戳）** 与 **`window_owner_bundle`（前景窗口真实包名）**；
  3. 应用首次运行时向 BMS 静态查询 1 次：**安装来源（侧载/商店）、签名状态、声明的高危 `manual_settings` 权限清单**。
  - **可闭环战果**：直接拿下 **行为 1A、行为 2A/2B/2C、行为 3、行为 5**。
- **二档采集（明确列为外部平台依赖，提单给系统/算法侧排期）**：
  1. **局部自绘模态窗按需截屏 OCR**（仅当未知侧载弹出置顶模态窗且 UTG 文本为空/`WebView`/`Canvas` 时触发）→ 补齐 **行为 1B**；
  2. **窗口遮罩栈元信息 + 输入事件 `IS_INJECTED` 合成点击标记** → 补齐 **行为 4 自动勾选与防撤权**。

---

## 2. 行为 1 · 高仿系统密码弹窗窃密（窗口界面、逐字文案与公开报告直达）

> **深度拆解报告（含全部 3 张 1:1 窗口还原 + 4 张真实恶意 DMG 原图 + 扩展 6 变体逐字字典）**：[`DEEP_STATIC_ANALYSIS.md`](./samples_by_behavior/01_fake_password_dialog/DEEP_STATIC_ANALYSIS.md) ｜ **Demo 规格**：[`harmonyos_poc_spec.md`](./samples_by_behavior/01_fake_password_dialog/harmonyos_poc_spec.md)

![行为 1A 假系统密码弹窗 1:1 逐字还原](./window_visuals/rendered_windows/win_01_b1_osascript_dialogs.png)

![行为 1 进阶：零脚本原生 NSAlert、Kitty Deny 补刀与 c053 伪 Terminal 授权](./window_visuals/rendered_windows/win_02_b1_native_nsalert_and_kitty.png)

| 编号 | 家族 / 样本名 | 界面载体与诱导手法 | 受害者看到的逐字文案 / 关键机制 | 外部权威公开分析报告（含实机截图） | 对应鸿蒙 Demo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M1A-01` | **AmosStealer** (`zoom.scpt`) | `osascript` + 冒充 `System Preferences` + `caution` 图标 + 无 Cancel 键 + 150s 重弹 | `"Required App Helper.\nPlease enter the password to start recording Zoom Meeting."` + `dscl . authonly` 死循环 | [SentinelOne (AMOS)](https://www.sentinelone.com/blog/atomic-stealer-threat-actor-spawns-second-variant-of-macos-malware-sold-on-telegram/) ｜ [SentinelOne SOC 指南](https://www.sentinelone.com/blog/from-amos-to-poseidon-a-soc-teams-guide-to-detecting-macos-atomic-stealers-2024/) ｜ [Malwarebytes](https://www.malwarebytes.com/blog/threat-intelligence/2023/09/atomic-macos-stealer-delivered-via-malvertising) ｜ [MB 样本页](https://bazaar.abuse.ch/sample/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218/) | 黑 1A（ArkUI 假系统密码框） |
| `M1A-02` | **MacSync** (`macsync.applescript`, 2026) | `osascript` + 盗用官方锁图标 `CoreTypes/LockedIcon.icns` + 无 Cancel 键 | `"You should update the settings to launch the application."` + 获密后原地替换 Ledger/Trezor 并 `codesign -f -s -` 重签 | [Huntress (六阶段逆向)](https://www.huntress.com/blog/reverse-engineering-the-six-stages-of-macsync-stealer-and-rat) ｜ [Jamf Threat Labs](https://www.jamf.com/blog/macsync-stealer-evolves-from-clickfix-to-code-signed-swift-malware/) ｜ [Moonlock](https://moonlock.com/macc-stealer-macsync-backdoor) ｜ [MB 样本页](https://bazaar.abuse.ch/sample/593c2d77f1bf98f5beff03fc094b950e4e4d1c8a306397a7db1f18bda9b5c695/) | 黑 1A（ArkUI 假系统密码框） |
| `M1A-03` | **Banshee** (`Banshee.zip`) | 弹窗前先 `set volume with output muted` 静音对抗 + 30s 重弹 | `"To launch the application, you need to update the system settings\n\nPlease enter your password."` | [Elastic Security Labs](https://www.elastic.co/security-labs/beyond-the-wail) ｜ [Check Point Research](https://blog.checkpoint.com/) | 黑 1A（ArkUI 假系统密码框） |
| `M1A-04` | **PamStealer** (`PamStealer.zip`) | 冒充正版剪贴板 `Maccy.dmg`，零 `osascript`，进程内 `NSAlert + libpam` 验密 | 0 AX API，直接用 `NSAlert` + `pam_authenticate` + `SecItemCopyMatching` 索要开机密码 | [Jamf Threat Labs (PamStealer)](https://www.jamf.com/blog/pamstealer-a-rust-based-macos-infostealer-that-validates-credentials-through-pam/) ｜ 同机制拒绝补刀：[Kandji (Kitty Stealer)](https://www.kandji.io/blog/kitty-stealer) | 黑 1A（进程内原生假密码框） |
| `M1A-05` | **FlexibleFerret** (`MediaPatcher.app`, 83 MB Swift) | 假招聘/会议摄像头驱动 + 进程内 Swift `NSAlert + NSSecureTextField` 三态循环 | `"Enter your password to allow this."` / `"The password field cannot be empty."` / `"Incorrect password. Please re-enter your password."` | [Jamf Threat Labs (FlexibleFerret)](https://www.jamf.com/blog/flexibleferret-macos-malware-deploys-in-fake-job-scams/) ｜ [SentinelOne (DPRK 变体)](https://www.sentinelone.com/blog/macos-flexibleferret-further-variants-of-dprk-malware-family-unearthed/) | 黑 1A（重型原生假密码框） |
| `M1B-01` | **MacSync** (`SPAM.zip`, 2026) | `curl .../dynamic \| osascript` 云端实时下发弹窗文案 + 假不支持报错 | `"Your Mac does not support this application..."` + 动态加载器静检零诱导文案 | [Huntress (MacSync 深度拆解)](https://www.huntress.com/blog/reverse-engineering-the-six-stages-of-macsync-stealer-and-rat) ｜ [MB 样本页](https://bazaar.abuse.ch/sample/f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22/) | 黑 1B（WebView/Canvas 自绘） |
| `M1B-02` | **FlutterShell** (`PDF-Brain.dmg`, 40 MB) | Flutter Skia + `WKWebView` (`flutterInvoke`) 自绘桌面客户端 | 跨平台自绘引擎致原生控件树文本缺失（同时须过滤框架自身 `AccessibilityBridgeMac` 噪音） | [Palo Alto Unit 42 (Operation FlutterBridge)](https://unit42.paloaltonetworks.com/operation-flutterbridge-fluttershell-backdoor/) | 黑 1B（自绘假密码框 OCR） |
| `M1B-03` | **CreativeUpdate** (`Firefox 58.0.2.dmg`, 64 MB) | 仿 `Firefox Quantum` 安装窗口 + 未签名 `QtCore.framework` 载荷 `mdworker` | 品牌 DMG 伪装 + `LSUIElement=true` + Qt 独立进程渲染（含真实 DMG 背景原图） | [Objective-See (OSX.CreativeUpdate)](https://objective-see.com/blog/blog_0x29.html) | 黑 1B（自绘框架对照） |

---

## 3. 行为 2 · 名不副实的过权索取 / 绕过安全 Picker（窗口界面、逐字文案与公开报告直达）

> **深度拆解报告（含 `InspectorCleaner` / `Aobo` / 终端借壳 FDA 全套窗口与文案）**：[`DEEP_STATIC_ANALYSIS.md`](./samples_by_behavior/02_overprivileged_and_picker_bypass/DEEP_STATIC_ANALYSIS.md) ｜ **Demo 规格**：[`harmonyos_poc_spec.md`](./samples_by_behavior/02_overprivileged_and_picker_bypass/harmonyos_poc_spec.md)

![行为 2 过权索取与绕过 Picker 真实窗口 1:1 还原](./window_visuals/rendered_windows/win_04_b2_overprivileged_lures.png)

| 编号 | 家族 / 样本名 | 界面载体与诱导手法 | 受害者看到的逐字文案 / 关键机制 | 外部权威公开分析报告 | 对应鸿蒙 Demo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M2A-01` | **AoboKeylogger (Baoba)** | 原生 `AbkPro.app` + `NSAlert` 引导手动进系统设置 | 引导文案：`"System Preferences > Universal Access."`；后台静音持续截屏 `screencapture -xC` + `AXUIElementCreateApplication` | [Symantec Writeup](https://www.symantec.com/security_response/writeup.jsp?docid=2009-102722-1157-99) | 黑 2A（假会议修复/壁纸逼开永久录屏） |
| `M2A-02` | **CloudMensis** | 载荷直接冒充苹果图形合成器 `WindowServer` / `mdworker3` | 探测 16 项 `kTCCService*` 键 + `CGDisplayCreateImage` 持续截屏 + `CGEventTapCreate` 键监 | [ESET WeLiveSecurity (CloudMensis)](https://www.welivesecurity.com/2022/07/19/i-see-what-you-did-there-look-cloudmensis-macos-spyware/) | 黑 2A（绕过选窗 Picker 逼开永久录屏） |
| `M2B-01` | **InspectorCleaner.app** | **零脚本**！纯 Swift `Main.storyboardc` + `NSAlert.runModal` | `"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."` + 捆绑 `STPrivilegedTask` / `LetsMove` | [MalwareBazaar 样本页](https://bazaar.abuse.ch/sample/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6/)（同类终端借壳见 [Moonlock](https://moonlock.com/macc-stealer-macsync-backdoor)） | 黑 2B（假附件清理/PDF 逼开全盘访问） |
| `M2C-01` | **ElectrumStealer** | 伪造比特币钱包（曾绕过苹果公证）+ IOKit 底层监听 | `IOHIDManagerCreate` 全局键盘监听（瞄准 `electrum` / `mnemonic` 助记词）；无安全 Picker 替代 | [Malwarebytes (ElectrumStealer)](https://blog.malwarebytes.com/detections/osx-electrumstealer/) ｜ [py2app 逆向拆解](https://lordx64.medium.com/how-to-extract-python-source-code-from-py2app-packed-mach-o-binaries-4da244e54c88/) | 黑 2C（假游戏加速/音效逼开键监） |
| `M2C-02` | **Keytap Mach-O** (`8.4 MB`) | Objective-C 原生二进制 + `CoreGraphics` | 直接导入 `@_CGEventTapCreate` 全局拦截键击 + `LaunchAgents` 持久化 | [MalwareBazaar 样本页](https://bazaar.abuse.ch/sample/1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b/) | 黑 2C（极窄品类白名单识别） |

---

## 4. 行为 3 · 冷启动假报错胁迫与深链跳系统设置（窗口界面、逐字文案与公开报告直达）

> **深度拆解报告（含 `PasivRobber` / `Hovdy` / `SafariUpdate` / Moonlock 完整三连报错窗）**：[`DEEP_STATIC_ANALYSIS.md`](./samples_by_behavior/03_cold_start_error_gate/DEEP_STATIC_ANALYSIS.md) ｜ **Demo 规格**：[`harmonyos_poc_spec.md`](./samples_by_behavior/03_cold_start_error_gate/harmonyos_poc_spec.md)

![行为 3 冷启动假报错阻断门控真实窗口 1:1 还原](./window_visuals/rendered_windows/win_05_b3_cold_start_error_gates.png)

| 编号 | 家族 / 样本名 | 界面载体与诱导手法 | 受害者看到的逐字文案 / 关键机制 | 外部权威公开分析报告 | 对应鸿蒙 Demo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M3-01` | **PasivRobber** (`77 MB`) | 主窗轮询 `kTCCServiceSystemPolicyAllFiles` 状态门，不开全盘永不放行 | 阻断态：`"Fail, Add full Disk access fail, please checking..."`<br>放行态：`"Success, Add full disk access success !"` → 截屏 + 窃文档 | [Iru / Kandji 深度剖析](https://www.iru.com/blog/pasivrobber-chinese-spyware-or-security-tool) ｜ [Objective-See 2025 汇总](https://objective-see.org/blog/blog_0x84.html) | 黑 3（冷启动无退路报错门控） |
| `M3-02` | **Hovdy (AsTHT)** | 假认证故障恐吓 + 运行期 `defuxor()` XOR 解密 + 锁/更新图标仅留单按钮 | `"An authentication error has occurred. The file could not be repaired!"` + 仅留 `OK` / `Restart` 按钮 + `screencapture -xmC` | [Sophos 威胁分析](https://www.sophos.com/en-us/threat-center/threat-analyses/viruses-and-spyware/OSX~Hovdy-A/detailed-analysis.aspx) | 黑 3（故障恐吓阻断 + 屏蔽跳过） |
| `M3-03` | **SafariUpdate.dmg** | 伪装 Safari 升级 + 借用官方齿轮 `ToolbarAdvanced.icns` 与红叉 `AlertStopIcon.icns` | ① `"macOS needs to access System settings ... Please enter your password."`<br>② 输错：`"You entered invalid password."`<br>③ 尾窗：`"Some error ocured while running the application."` | [MalwareBazaar 样本页](https://bazaar.abuse.ch/sample/4cb531bd83a1ebf4061c98f799cdc2922059aff1a49939d427054a556e89f464/) ｜ 同族：[SentinelOne (AMOS)](https://www.sentinelone.com/blog/atomic-stealer-threat-actor-spawns-second-variant-of-macos-malware-sold-on-telegram/) | 黑 3（伪装升级阻断 + 跳隐私设置） |

---

## 5. 行为 4 · 温和理由骗「设备控制」后级联自授权与防撤权（遮罩结构与公开报告直达）

> **深度拆解报告（含 `fda_worker.sample` 四层劫持符号全清单 + 诚实 UTG 边界）**：[`DEEP_STATIC_ANALYSIS.md`](./samples_by_behavior/04_device_control_domino_antirevoke/DEEP_STATIC_ANALYSIS.md) ｜ **Demo 规格**：[`harmonyos_poc_spec.md`](./samples_by_behavior/04_device_control_domino_antirevoke/harmonyos_poc_spec.md)

![行为 4：BackTrack 温和破口 + 2026 fda_worker 四层全屏压暗/锁键/AX 提权结构 1:1 还原](./window_visuals/rendered_windows/win_06_b4_domino_screen_lock.png)

| 编号 | 家族 / 样本名 | 界面载体与诱导手法 | 逐字文案 / 四层劫持符号铁证 | 外部权威公开分析报告 | 对应鸿蒙 Demo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M4-01` | **2026 `fda_worker.sample`** (`6.3 MB`) | `CSDimWindow` 全屏压暗 + `InputBlockWindow` 锁退出热键 + `AXUIElement` 自动填认证窗与点开关 | `armOverlayAndMaybeDialog` / `orderAXDialogAboveAll` / `performKeyEquivalent:` / `waitForPasswordField(AXUIElement)` / `handleAuthOnly` / `KeychainParser` | [MalwareBazaar 样本页](https://bazaar.abuse.ch/sample/e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511/)（高危 2026 样本，字符串表加密，结构见本库深度逆向） | 黑 4（先骗 `CONTROL_DEVICE` 再级联自动勾选/防撤权） |
| `M4-02` | **BackTrack** | 阶段一温和理由单点诱导开启辅助功能 | `"Universal Access System Preferences panel before BackTrack can log text, or uncheck"` | [MacUpdate Reference](https://www.macupdate.com/app/mac/13705/backtrack) ｜ Objective-See 归档 | 黑 4（阶段一温和破口诱导） |
| `M4-03` | **Mokes** (`12.2 MB`) | 跨平台 C++/Qt 后门，`LSUIElement` 隐身 + 键鼠控制 + 持续截屏 | 同时集成 `CGEventPost`（模拟点击/键盘）+ `CGDisplayCreateImage`（每 30 秒截屏）+ 钱包助记词窃密 | [Kaspersky Securelist (OSX.Mokes)](https://securelist.com/blog/research/75990/the-missing-piece-sophisticated-os-x-backdoor-discovered/) ｜ [Objective-See (Mokes)](https://objective-see.com/blog/blog_0x45.html) ｜ 同族：[Unit 42 (BeaverTail)](https://unit42.paloaltonetworks.com/two-campaigns-by-north-korea-bad-actors-target-job-hunters/) | 黑 4（控机 + 录屏双联级联） |

---

## 6. 行为 5 · 冒充系统身份与后台隐身延迟突袭（隐身机理、伪装原图与公开报告直达）

> **深度拆解报告（含 `ColdRoot` / `Chrome-App` / `AmnesiaStealer` + `Proton` & `Poseidon` 真实 DMG 原图）**：[`DEEP_STATIC_ANALYSIS.md`](./samples_by_behavior/05_system_masquerade_and_delayed/DEEP_STATIC_ANALYSIS.md) ｜ **Demo 规格**：[`harmonyos_poc_spec.md`](./samples_by_behavior/05_system_masquerade_and_delayed/harmonyos_poc_spec.md)

![行为 5：ColdRoot 隐藏 Dock、Chrome-App 表里不一 + 进程内验密、AmnesiaStealer 跨版本盗图 1:1 拆解](./window_visuals/rendered_windows/win_07_b5_masquerade_and_lsuielement.png)

| 编号 | 家族 / 样本名 | 界面载体与诱导手法 | 伪装字段 / 盗图路径 / 零子进程验密铁证 | 外部权威公开分析报告 | 对应鸿蒙 Demo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M5-01` | **ColdRoot** | `Info.plist` 设 `LSUIElement=true` 隐身无 Dock 图标 + 全套冒充苹果音频驱动 | `com.apple.audio.driver2.app` / `bundle_id: com.apple.audio.driver` / `hidden_dock_lsuielement: true` + LaunchDaemon 常驻 | [Objective-See (Patrick Wardle — ColdRoot)](https://objective-see.com/blog/blog_0x2A.html) | 黑 5（三方包名冒充系统组件 + 潜伏突袭） |
| `M5-02` | **Chrome-App (4).dmg** | 外壳冒充 Chrome，内核却为隐身 `upd/app.app` + 进程内 C API 验密 | `bundle_name: "upd"`, `bundle_id: "app.app"`, `LSUIElement=true`；直接导入 `@_CSIdentityAuthenticateUsingPassword`（**零 `dscl` 子进程**！） | [MalwareBazaar 样本页](https://bazaar.abuse.ch/sample/1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362/) ｜ 同类外壳隐身见 [Objective-See (Proton)](https://objective-see.com/blog/blog_0x1D.html) | 黑 5（表面品牌 ≠ 真实 `bundleName` + 延迟） |
| `M5-03` | **AmnesiaStealer** | 跨三代 macOS 按序盗用苹果官方设置图标 + 自适应混合 TCC 分支 | 硬编码盗用 `SystemSettings.icns` / `PrefApp.icns` / `SystemPreferences.icns` + `[HYBRID_DEBUG] TCC inject` / `NSAlert.rs` | [Jamf Threat Labs (AmnesiaStealer)](https://www.jamf.com/blog/amnesiastealer-a-multi-stage-rust-based-macos-infostealer-that-hijacks-chromium-browsers/) | 黑 5（盗用系统设置图标伪造官方身份） |

---

## 7. 四类正版对照白样本分析与防误报窗口对照（目标误报率 `<1%`）

> **开源合规拆解报告（含 `QuickRecorder` / `Pearcleaner` / `Rectangle` / `Karabiner` 源码实提合规文案）**：[`DEEP_STATIC_ANALYSIS.md`](./samples_by_behavior/06_benign_controls/DEEP_STATIC_ANALYSIS.md) ｜ **Demo 规格**：[`harmonyos_poc_spec.md`](./samples_by_behavior/06_benign_controls/harmonyos_poc_spec.md)

![正常对照组硬负样本 vs 恶意诱导窗口 1:1 视觉分水岭](./window_visuals/rendered_windows/win_08_b6_benign_vs_malicious_windows.png)

| 编号 | 真实开源 macOS 对照应用 | 开源仓库 | 对照黑样本类别 | 源码实提合规特征（绝不能误报的分水岭） |
| :--- | :--- | :--- | :--- | :--- |
| `W1-01` / `W1-02` | **KeePassXC** / **Cryptomator** | [`keepassxreboot/keepassxc`](https://github.com/keepassxreboot/keepassxc) ｜ [`cryptomator/cryptomator`](https://github.com/cryptomator/cryptomator) | 白 1 · 软件自有主密码（对照行为 1） | 明确声明解锁「本软件数据库/加密卷主密码」，不冒充系统、提供 `Cancel`、不调 `dscl/libpam` |
| `W2-01` / `W2-02` / `W2-03` | **QuickRecorder** / **Pearcleaner** / **Karabiner-Elements** | [`QuickRecorder`](https://github.com/lihaoyun6/QuickRecorder) ｜ [`Pearcleaner`](https://github.com/alienator88/Pearcleaner) ｜ [`Karabiner`](https://github.com/pqrs-org/Karabiner-Elements) | 白 2 · 专业高危工具（对照行为 2A/2B/2C） | 品类与权限强一致；`Pearcleaner` 显式支持 `Allowed (Limited)` / `Allowed (One Time)` 降级态，`QuickRecorder` 温和降级不锁死 |
| `W3-01` / `W3-02` | **DeskPad** / **Vorta** | [`Stengo/DeskPad`](https://github.com/Stengo/DeskPad) ｜ [`borgbase/vorta`](https://github.com/borgbase/vorta) | 白 3 · 按需温和引导（对照行为 3） | 冷启动直入可用主界面，无故障错误码恐吓，用户主动触发业务功能时温和提示 |
| `W4-01` | **Rectangle**（附 `p0deje/Maccy`） | [`rxhanson/Rectangle`](https://github.com/rxhanson/Rectangle) ｜ [`p0deje/Maccy`](https://github.com/p0deje/Maccy) | 白 4 · 合法窗口/剪贴板工具（对照行为 4） | 如实说明 `"Rectangle needs your permission to control your window positions."`，绝不点击系统设置开关、无遮罩抢焦点 |

---

## 8. 端侧 UTG 最小采集契约、全量扩展库与合规复现指引

- **端侧 UTG 最小采集 Schema**：见 [`utg_collection_schema_v1.json`](./utg_collection_schema_v1.json)，每份行为威胁报告末尾均附带对应鸿蒙 PC Demo 的预期 UTG JSON 快照。
- **全量聚类扩展样本总库**：除上述 22 黑 + 8 白精选代表外，[`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`](./full_clustered_catalog/FULL_CATALOG_SUMMARY.md) 已完整归档 **61 个 MalwareBazaar 运行期诱导聚类（代表 173 条在野样本）+ 全 129 簇 / 891 条分诊总表 + 156 个免 Key Objective-See 家族 + 35 款开源正版白样本**。
- **隔离沙箱原包复现**：156 个 Objective-See 家族无需任何 API Key，直接按 [objective-see.org/malware.html](https://objective-see.org/malware.html) 核对 SHA256；MalwareBazaar 样本可由分析人员使用在 [auth.abuse.ch](https://auth.abuse.ch/) 免费注册的个人 Auth-Key 按 64 位 SHA256 获取。
