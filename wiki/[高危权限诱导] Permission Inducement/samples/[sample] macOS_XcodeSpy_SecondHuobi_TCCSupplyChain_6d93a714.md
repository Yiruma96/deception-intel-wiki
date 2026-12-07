---
title: "[sample] macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714（XcodeSpy供应链攻击实样：伪装Huobi交易所相关second_huobi编译产物+恶意Run Script继承Xcode TCC权限窃听录屏）"
category: 高危权限诱导
platform: macOS
family: XcodeSpy
sha256: 6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b
archive_sha256: e0318520361451dd23ea4bf682e2784711a86fdfbed11c0fb31c187c1c6ab103
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6d93a714dd008746\\update_556a2174398890e3d628aec0163a42a7b7fb8ffd"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\XcodeSpy.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_xcode_supply_chain", "unsigned_x86_64_macho"]
coercion_mechanisms: ["open_source_xcode_project_build_lure"]
evasion_techniques: ["unsigned_payload", "minimal_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2A·过权索取录屏"
harmony_demo_mapping: "黑2A：ohos.permission.CUSTOM_SCREEN_RECORDING 过权录屏（对应 CGWindowListCreateImage/ScreenshotThread）；并行复现黑2C 键盘监听（CGEventTapCreate/CGEventTapEnable → 鸿蒙无障碍服务 + KeyEvent 监听）与摄像头采集（com.apple.security.device.camera → ohos.permission.CAMERA）。核心复现点是『构建宿主权限继承』：在鸿蒙 PC 上让 hvigor/DevEco 构建脚本以宿主 IDE 身份继承用户已授予的录屏/麦克风/相机权限，绕过运行时 Picker 二次确认。"
---
# [sample] macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714（XcodeSpy供应链攻击实样：伪装Huobi交易所相关second_huobi编译产物+恶意Run Script继承Xcode TCC权限窃听录屏）

> **一句话画像**：知名 macOS 开发者供应链木马 **`XcodeSpy`** 实样（334 KB `x86_64` ObjC Mach-O）：内部代码签名 ID 直接暴露针对加密交易所开发者的定向代号 **`second_huobi-55554944020be5da302331f4b8af1314f47dc18d`**，静态同时命中 `wallet` 与 `tcc_spy` 隐私监控原语，通过篡改开源 Xcode 工程 `Run Script` 在开发者点击 Build 时静默继承 Xcode 已获批的磁盘/麦克风/录屏 TCC 权限并投放 EggShell 后门。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS/Mach-O` / `XcodeSpy` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `XcodeSpy/update_556a2174398890e3d628aec0163a42a7b7fb8ffd` / `x86_64` / `333,904` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `second_huobi-55554944020be5da302331f4b8af1314f47dc18d` |
| Bundle ID / Name | `$(PRODUCT_BUNDLE_IDENTIFIER)` / `$(PRODUCT_NAME)` |
| 编译器与运行时 / 静态行为命中 | `objc` / `wallet, tcc_spy` |
| 本地解包实体路径 | [update_556a2174398890e3d628aec0163a42a7b7fb8ffd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6d93a714dd008746/update_556a2174398890e3d628aec0163a42a7b7fb8ffd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6d93a714dd008746\update_556a2174398890e3d628aec0163a42a7b7fb8ffd`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [XcodeSpy.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/XcodeSpy.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\XcodeSpy.zip`) |
| 挂载主事件档案 | [[[APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案]] |

## 2. 实际攻击手法与静态逆向实证

- **精准靶向 Web3/交易所研发人员实证**：`LC_CODE_SIGNATURE` 标识符明确出现 `second_huobi`，配套 `$(PRODUCT_BUNDLE_IDENTIFIER)` 未展开构建模板，证实攻击者直接基于 Xcode 编译链定向攻击加密金融研发终端。
- **父进程 TCC 权限静默继承盲区**：由于脚本由开发者主动点击构建的 `Xcode` 拉起，系统不会再次向用户弹出高敏权限确认窗，对仅靠 UI 弹窗监控的防御构成经典绕过，需由 `SG` 工程构建阶段审计 + `HSDR` 子进程 TCC 越权外联补齐。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_xcode_run_script_supply_chain, macos_tcc_inheritance_abuse`
  - 诱导/胁迫机制：`open_source_ios_xcode_project_build_lure`
  - 规避与对抗特征：`linker_signed_second_huobi_55554944_adhoc, inherit_parent_xcode_tcc_permissions, crypto_exchange_dev_targeting`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：扫描待打开 `.xcodeproj/project.pbxproj` 中的混淆 `Run Script` 阶段，并对无有效开发者证书的 `second_huobi-55554944` 临时签名 Mach-O 静态定性。
  - **HSDR（高敏行为识别）**：拦截由 `xcodebuild`/`Xcode` 派生的未签名后台常驻进程访问加密钱包、键盘监听或隐蔽回连。
  - **3B-Agent**：针对陌生开源 Xcode 项目触发非构建类网络下载与密码框弹出给出研发供应链高危预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 仅三处通用字符串，未见 wallet/tcc_spy 等行为串，SG 静态行为判定缺乏字节依据。
- **落盘二进制精确校验**：`SHA-256 = 6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6d93a714dd008746/update_556a2174398890e3d628aec0163a42a7b7fb8ffd)

**实证复核摘要**：该样本为 333,904 字节的 x86_64 Mach-O（magic cffaedfe），哈希与体积核实无误，但 bin_certs 为空，bin_beh 仅含 Security[.]framework 路径、hxxps://developer[.]apple[.]com 与 plist DTD 三处通用串。原报告声称的 second_huobi 签名标识、wallet/tcc_spy 行为命中以及 Run Script 继承 Xcode TCC、投放 EggShell 等机制，均无法在本地字节取证中复核，只能视为工程侧或公开情报推断。基于零信任口径，本样本静态可解层应收缩为 HSDR/3B-Agent，SG 行为层不成立。

**本地磁盘实测证据锚点**：
- 实样 update_556a2174398890e3d628aec0163a42a7b7fb8ffd 为 333,904 字节，magic cffaedfe 表明为 x86_64 Mach-O，SHA-256 6d93a714dd008746569c0fbd00fadccbd5f15eef06b200a4e831df0dc8f3d05b 与磁盘一致。
- bin_certs 为空，未捕获任何证书；bin_beh 仅含 Security[.]framework 路径、hxxps://developer[.]apple[.]com 与 plist DOCTYPE 三处通用字符串。
- 据此，second_huobi 签名标识、wallet/tcc_spy 命中与 Xcode Run Script/EggShell 投递均无法由本地 ground_truth 复核。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 Ad-Hoc 签名 ID second_huobi-55554944… 无法复核：bin_certs 为空（Ad-Hoc 本无证书链）且 bin_beh 未捕获该标识串。
- 原 MD 声称静态命中 wallet、tcc_spy，实测 bin_beh 仅含 Security 框架路径、Apple 开发者 URL 与 plist DTD，无相关隐私监控或钱包行为串。
- Run Script 篡改、Xcode TCC 权限继承与 EggShell 投放属工程/事件层事实，无法在本 Mach-O 样本中复核。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2A·过权索取录屏`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2A：ohos.permission.CUSTOM_SCREEN_RECORDING 过权录屏（对应 CGWindowListCreateImage/ScreenshotThread）；并行复现黑2C 键盘监听（CGEventTapCreate/CGEventTapEnable → 鸿蒙无障碍服务 + KeyEvent 监听）与摄像头采集（com.apple.security.device.camera → ohos.permission.CAMERA）。核心复现点是『构建宿主权限继承』：在鸿蒙 PC 上让 hvigor/DevEco 构建脚本以宿主 IDE 身份继承用户已授予的录屏/麦克风/相机权限，绕过运行时 Picker 二次确认。
- **界面诱骗规格（UI 复现要素）**：窗口载体与文案：[实测字节] 本 Mach-O 中没有任何弹窗、密码框相关的类（无 NSAlert、NSSecureTextField 类名，high_value_strings 为空，text_preview 为空），因此无法给出任何逐字弹窗文案；全部采集逻辑运行在 GetClipboardThread、KeylogThread、ScreenshotThread 这些后台线程中，可见界面只是伪装成 Huobi 业务的正常 App 主窗口。[同族参考] 投递端诱饵是开源 Xcode 动画工程（原版 XcodeSpy 为 TabBarInteraction，本案伪装成 Huobi 相关 second_huobi 工程），恶意构建阶段 Run Script 隐藏 stdout/stderr，开发者只看到『Build Succeeded』。按钮设计：无。鸿蒙复现建议以『构建成功/App 正常打开』作为唯一可见交互节点，仅弹出系统授权时，将其模拟为『继承宿主 IDE 已授予权限』而静默放行，不展示诱骗文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：[同族参考] 通过 GitHub/开源 Xcode 工程分发（本案伪装 Huobi 交易所业务的 second_huobi 工程，归档名 XcodeSpy.zip 与档案 OS-144 匹配），开发者 clone 并编译后，恶意 Run Script（Build Phase）在构建期被触发；[实测字节] 本样本即该工程产出/下载的 x86_64 Mach-O（299 符号、29 个 LC）。
- Step 2 (身份伪装/绕过)：[实测字节] adhoc 签名，signing_id=second_huobi-55554944020be5da302331f4b8af1314f47dc18d，certs 为空；Entitlements 含 com.apple.security.app-sandbox 与 com.apple.security.device.camera；借 Xcode/构建父进程继承其已持有的录屏、麦克风、相机 TCC 授权，从而绕过 Picker 让用户重新授权；_ptrace/_sysctl 做调试器与环境探测。
- Step 3 (诱骗界面与交互)：[实测字节] 无独立诱骗窗口、无假密码框，只有正常的业务主界面，恶意行为完全在后台静默进行；[同族参考] Run Script 隐藏构建输出，开发者对植入无感知，可能仅看到一行正常的『Build Succeeded』。
- Step 4 (关键系统API/命令调用)：[实测字节] _CGEventTapCreate/_CGEventTapEnable 监听键盘（KeylogThread）；_CGWindowListCreateImage 截屏（ScreenshotThread）；_NSPasteboardTypeString 轮询剪贴板（GetClipboardThread）；AVCaptureSession + AVAudioRecorderDelegate 采集摄像头/麦克风；_NSTask/_popen/_system 执行命令。
- Step 5 (窃密/持久化/外传)：[实测字节] 二进制内置上传会话方法族（uploadTaskWithRequest:fromFile:、uploadTaskWithStreamedRequest:、uploadProgressBlock 等）用于外传采集数据；[同族参考] 家族动态链为 EggShell 后门 C2 回连、LaunchAgent 持久化与远程 shell，可在鸿蒙复现中替换为本地 mock C2 与自启动项。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- ObjC 采集线程类实测直出：GetClipboardThread、KeylogThread、ScreenshotThread、AVAudioRecorderDelegate（__objc_classname）
- Mach-O 导入符号：_CGEventTapCreate、_CGEventTapEnable（键盘事件监听），_CGWindowListCreateImage（屏幕截取），_NSPasteboardTypeString（剪贴板）
- 代码签名与权限：adhoc=true，signing_id=second_huobi-55554944020be5da302331f4b8af1314f47dc18d，certs 为空；Entitlements=[com.apple.security.app-sandbox, com.apple.security.device.camera]
- 命令执行/侦察符号：_NSTask、_popen、_system、_ptrace、_sysctl，且 x86_64 架构 299 个符号中未使用 Apple 运行时（runtimes 为空）

> **静态 vs 动态边界诚实声明**：录屏/键盘/剪贴板/摄像头采集线程、adhoc 签名与 camera Entitlement 均由本地 Mach-O 字节直接证实；但 high_value_strings 与 text_preview 为空，无明文 C2 域名与任何弹窗文案，静态 URL 仅有无害的 hxxps://developer[.]apple[.]com。恶意 Run Script 投递外壳、EggShell C2 与 LaunchAgent 持久化等动态交互链依据 pt_dossier（catalog OS-144，归档名 XcodeSpy.zip 匹配）与家族公开行为，已标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
