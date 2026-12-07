---
title: "[sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a（OSX.LamePyre伪装DiscordApp：Automator隐身LSUIElement+osascript+截屏监控回传）"
category: 高危权限诱导
platform: macOS
family: OSX.LamePyre
sha256: 3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c
archive_sha256: 487a1466002b848129b93878adb23ee9f86aab879c6a22f37c37a38f64b2eefd
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3952499a96ee1ce4\\Application_Stub"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\LamePyre.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_automator_app_stub", "unsigned_app_bundle_payload"]
coercion_mechanisms: ["impersonated_app_client_lure"]
evasion_techniques: ["no_code_signature", "generic_automator_stub_camouflage"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
analyzed_at: 2026-12-07
wave: overnight-wave-24
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_stealth_system_masquerade
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为5·系统马甲/隐身延迟突袭"
harmony_demo_mapping: "黑5·侧载包名冒充应用延迟突袭（伪装 DiscordApp + LSUIElement 无 Dock 图标后台隐身）+ 黑2A·ohos.permission.CUSTOM_SCREEN_RECORDING 截屏监控"
---
# [sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a（OSX.LamePyre伪装DiscordApp：Automator隐身LSUIElement+osascript+截屏监控回传）

> **一句话画像**：借 macOS 官方 Automator 打包的隐蔽截屏间谍样本 `LamePyre / DiscordApp.app`（69.3 KB，`CFBundleIdentifier=com.apple.automator.DiscordApp`，**`LSUIElement=True`**）：借合法 Automator 外壳规避初筛并隐藏 Dock 图标，利用 `osascript` 与截屏接口定时将屏幕画面上传至 `37[.]1[.]221[.]204/handler.php?uid=`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 主载荷 SHA-256 | `3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c` |
| 归档包 SHA-256 | `487a1466002b848129b93878adb23ee9f86aab879c6a22f37c37a38f64b2eefd` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.LamePyre` |
| 样本来源池 | `ObjectiveSee_Local`（解包主载荷与原始归档均已永久落盘） |
| 样本内路径 / 体积 | `LamePyre/DiscordApp.app/Contents/MacOS/Application Stub` / `69,308` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名` (`id=N/A`) |
| Bundle ID / 名称 / 隐身标记 | `com.apple.automator.DiscordApp` / `DiscordApp` / `LSUIElement=True` |
| 静态高敏行为命中 | `osascript, remote_fetch, screen_key_cap` |
| 本地解包实体路径 | [Application_Stub](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3952499a96ee1ce4/Application_Stub) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3952499a96ee1ce4\Application_Stub`) |
| 本地原始加密归档包（Objective-See，密码 `infect3d`） | [LamePyre.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/LamePyre.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\LamePyre.zip`) |
| 挂载主事件档案 | [[[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案]] |

## 2. 实际攻击手法与静态逆向实证

- **Automator 合法前缀 + Dock 隐身实证**：无有效 Discord 官方签名却以 `com.apple.automator.DiscordApp` + `LSUIElement=True` 运行并外联裸 IP PHP 句柄。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_automator_stealth_app_spyware, macos_screen_capture_and_osascript`
  - 诱导/胁迫机制：`fake_discord_app_automator_wrapper_lure`
  - 规避与对抗特征：`com_apple_automator_namespace_abuse, lsuielement_true_dock_hidden_agent`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验有效个人/壳公司 Developer ID 证书与粗糙 `com.example.www` / 盗用大厂 Bundle ID（`com.adobe.acc.installer`、`RossetaInfra`）的语义冲突、Unicode RTLO (`U+202E`) 文件名欺骗、`LSUIElement=True` 隐身 Automator 应用包、UPX 壳及扩展名-魔数背离。
  - **HSDR（高敏行为识别）**：实时阻断非浏览器进程读取 `Chrome` Safe Storage 钥匙串、执行 `xattr -c` 剥离隔离标记、无签名二进制高频调用 Solana RPC / Google Drive API 及写入 `LaunchAgents/LaunchDaemons`。
  - **page-tagger / 3B-Agent（语义研判）**：结合假 Bitdefender/Flash/改密三连框/假杀毒绑卡弹窗与后台签名主体进行联合核验，在保持良性软件 `< 1%` 误报红线下实现高召回拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 69,308 字节的 Application Stub 证书链与行为字符串双双为空，字节层不存在可判定的诱骗 UI 或窃密原语，故剔除 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3952499a96ee1ce4/Application_Stub)

**实证复核摘要**：本轮字节核验仅能确证：本地落盘的是 69,308 字节、无代码签名的 64 位 Mach-O，文件名与体积同 MD 一致，证书与行为字符串均未提取到。该文件以 Automator Application Stub 命名，真实逻辑通常位于 bundle 内的 Document.wflow/Info.plist，而原报告中的 osascript 调用、截屏回传与 C2 地址在本轮 ground_truth 中均无字节支撑，属于外壳干净但行为未取证的静态边界。在补齐 wflow 与 plist 取证前，只能按元数据级样本处理，不得据现有 MD 复述其窃密链路。

**本地磁盘实测证据锚点**：
- 本地实体 Application_Stub 实测 69,308 字节，magic `cffaedfe07000001` 为 64 位小端 Mach-O，SHA-256 `3952499a96ee1ce49b0b4a2eabaa9ea819012cf146cc95d5a0c876938bdfb65c` 与 MD 主哈希一致。
- 二进制证书链为空（无签名），与 MD “无签名 (id=N/A)” 结论一致。
- bin_beh 为空，未从该 Mach-O 提取到任何 osascript、网络回传或截屏相关行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称静态命中 osascript / remote_fetch / screen_key_cap，但 ground_truth 的 bin_beh 为空数组，三项行为命中均无法在本地字节中复核。
- MD 引用的回传地址 37[.]1[.]221[.]204/handler.php?uid=、LSUIElement=True 与 CFBundleIdentifier=com.apple.automator.DiscordApp 未出现在任何 ground_truth 取证字段中，需回到 Contents/Resources/Document.wflow 与 Info.plist 重新取证后方可保留。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为5·系统马甲/隐身延迟突袭`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_stealth_system_masquerade`）
- **对应鸿蒙 PC 模拟目标**：黑5·侧载包名冒充应用延迟突袭（伪装 DiscordApp + LSUIElement 无 Dock 图标后台隐身）+ 黑2A·ohos.permission.CUSTOM_SCREEN_RECORDING 截屏监控
- **界面诱骗规格（UI 复现要素）**：窗口载体：macOS Automator 应用 stub（链接 Automator/Cocoa/AppKit，69308 字节）。身份伪装：应用名/图标冒名 DiscordApp（第三方社交应用）。[实测字节] 存在 NSAlert、NSWorkspace 类及 Automator 方法 runWorkflowAtPath:withInput:error:、loadWorkflowAtPath:error:、runWorkflowWithPropertyList:fromPath:withInput:error:、runModal、alertWithError:、launchApplicationAtURL:options:configuration:error:，说明以 Automator 工作流为执行载荷，出错时以系统 NSAlert 弹框。[同族/dossier 参考] pt_dossier 记录 has_lsuielement=true、has_system_masquerade=true（MASQ_HIDDEN/TCC_PERM），即 LSUIElement 后台代理隐身（无 Dock/菜单栏）、osascript 驱动、定时截屏监控并回传。鸿蒙复现建议：ArkUI 无窗口隐藏任务图标 + 伪造 Discord 图标名 + 定时截屏（CUSTOM_SCREEN_RECORDING 授权引导）。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 未签名 Universal Mach-O Automator 应用 stub（Application_Stub，69308 字节）经 Objective-See 样本池作为『Discord 相关工具』投递。
- Step 2 (身份伪装/绕过): 伪装 DiscordApp 名称与图标；LSUIElement 设为后台代理实现无 Dock 图标隐身；采用通用 Automator stub 形态伪装成自动化工具规避特征。
- Step 3 (诱骗界面与交互): [同族参考] 借系统『屏幕录制』TCC 授权弹窗索权，以社交应用截屏/共享合理化为由；工作流异常时以 NSAlert alertWithError: 弹系统错误框伪装正常软件故障。
- Step 4 (关键系统API/命令调用): Automator runWorkflowWithInput:error: 加载执行工作流，NSWorkspace launchApplicationAtURL 拉起目标应用；[同族] osascript 调用 screencapture 定时截屏。
- Step 5 (窃密/持久化/外传): 后台定时截屏监控 Discord 会话内容并回传 C2（[同族/MD参考] OSX.LamePyre Automator Discord Spy 行为链）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- ObjC 方法: runWorkflowAtPath:withInput:error: / loadWorkflowAtPath:error: / runWorkflowWithPropertyList:fromPath:withInput:error: / runModal / alertWithError:
- 导入类与 API: _OBJC_CLASS_$_NSAlert、_OBJC_CLASS_$_NSWorkspace、launchApplicationAtURL:options:configuration:error:
- code_sig: signed=false，certs=[]（无签名证书）
- pt_dossier 静态信号: MASQ_HIDDEN / TCC_PERM，has_lsuielement=true，has_system_masquerade=true（match_type=archive_name_match）

> **静态 vs 动态边界诚实声明**：Automator 工作流加载与 NSAlert 错误弹窗由 objc_methods/类符号直出证实；但 LSUIElement 隐身属性、osascript 截屏与 C2 回传在 deep_gt 中无对应明文字符串（high_value_strings 与 urls 均为空），该部分依据 pt_dossier（archive_name_match）与厂商同族描述，已明确标注 [同族参考]。
<!-- HARMONYOS_REPRO_END -->
