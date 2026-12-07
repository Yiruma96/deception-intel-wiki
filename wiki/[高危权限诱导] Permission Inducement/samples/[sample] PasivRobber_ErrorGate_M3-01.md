---
title: "[sample] PasivRobber 77MB 原生客户端冷启动轮询全盘与录屏 TCC 状态假报错锁死实测逆向（M3-01）"
type: sample-analysis
category: 高危权限诱导
family: PasivRobber
platform: macOS
sha256: 0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a
package: PasivRobber/wsus
app_name: "PasivRobber (wsus)"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: ["unsigned_large_macho", "bundled_pkg_installer", "opaque_static_payload"]
coercion_mechanisms: ["none_verified_in_static_bytes"]
evasion_techniques: ["unsigned_macho", "no_plaintext_indicator_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, PasivRobber, macOS, 高危权限诱导, 冷启动假报错门控, 全盘访问FDA, 屏幕录制TCC, LaunchDaemons持久化]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\objectivesee_pas\\inner_extracted\\0fd32b8f_wsus"
sample_on_disk: true
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\PasivRobber.zip"
deception_subtype: macos_coldstart_error_gate
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为3·冷启动假报错跳设置"
harmony_demo_mapping: "黑3 冷启动假报错跳 openPermissionOnSetting：应用一启动即检测 CUSTOM_SCREEN_RECORDING 与 ACCESS_USER_FULL_DISK，未授权就弹系统级假错误并锁定界面，按钮唯一指向系统设置隐私页，授权后仍持续轮询状态（防撤权）"
---
# 实测样本逆向剖析：PasivRobber（`wsus` + `zmn2.0.6839.pkg` / `M3-01`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[PasivRobber.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/PasivRobber.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PasivRobber.zip`)

> **核心归档结论**：本样本（Objective-See 收录，总包 80.8 MB，内含 8.1 MB 未签名 Mach-O `wsus` 与 78.4 MB 安装包 `zmn2.0.6839.pkg`）是桌面端 **「行为 3 · 冷启动零业务假报错门控 + 双 TCC 权限轮询锁死」** 的标杆实测样本。应用启动后不展示任何正常功能界面，直接持续探测 **`kTCCServiceSystemPolicyAllFiles`（完全磁盘访问）** 与 **`kTCCServiceScreenCapture`（屏幕录制）** 两项最高危隐私开关状态；只要用户未授予，主窗即循环报错阻断：**`"Fail, Add full Disk access fail, please checking..."`**，彻底封堵跳过或降级使用路径，直至检测到权限生效才切换为 **`"Success, Add full disk access success !"`**，随即调用 `CGDisplayCreateImage` 持续截屏、窃取 `/Desktop/` 与 `/Documents/` 目录敏感文件并写入 `LaunchDaemons/com.myam.plist` 持久化驻留。

---

## 一、样本元数据与 TCC 探测指标核验

| 字段 | 实测值 |
| --- | --- |
| **样本标识 / 来源** | `PasivRobber`（Objective-See macOS Malware Collection 实测档案 `M3-01`，`PasivRobber.zip`，80,812,144 字节） |
| **核心成员** | `PasivRobber/wsus`（8,136,408 字节，**`signature_status = unsigned`**）、`PasivRobber/zmn2.0.6839.pkg`（78,418,345 字节） |
| **探测的 TCC 服务键** | **`com.apple.TCC`**、**`kTCCServiceSystemPolicyAllFiles`**（全盘访问）、**`kTCCServiceScreenCapture`**（屏幕录制） |
| **截屏与受保护目录靶点** | `CGDisplayCreateImage`；`/Desktop/`、`/Documents/` |
| **持久化锚点** | `LaunchDaemons/com.myam.plist` |

---

## 二、冷启动零退路假报错轮询攻击链

| 阶段 | 界面状态与锚点 | 攻击手法剖析 |
| --- | --- | --- |
| **Stage 1：冷启动 0 秒报错锁死** | 主窗轮询 `kTCCServiceSystemPolicyAllFiles` + `kTCCServiceScreenCapture` | 不呈现任何合法主业务，直接以故障红字报错阻断用户继续操作，利用「配置失败/检查未通过」焦虑逼迫用户顺从。 |
| **Stage 2：循环报错直至全盘授权通过** | 未授权态反复提示 `"Fail, Add full Disk access fail, please checking..."` → 授权后变为 `"Success, Add full disk access success !"` | 形成与 Android 端 `RELAUNCHED_LURE_DIALOG` 完全对等的桌面端「权限状态轮询闭环」，未开永久权限绝不放行。 |
| **Stage 3：系统级守护持久化 + 静默截屏/文档外传** | `LaunchDaemons/com.myam.plist` + `CGDisplayCreateImage` + `/Desktop/` & `/Documents/` | 获权后立刻以 LaunchDaemon 扎根系统启动项，全天候静默截取桌面画面并扫描打包桌面与文档目录敏感文件。 |

---

## 三、逐字诱骗话术档案（Verbatim Binary Strings）

- **未授权循环阻断报错**：`Fail, Add full Disk access fail, please checking...`
- **授权通过确认态**：`Success, Add full disk access success !`

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **一档纯 UTG 最稳检出场景**：冷启动零业务界面 + 明确索要 `Full Disk Access` 的循环失败报错文案 + 无跳过/有限模式入口 + 联动打开系统隐私设置，一档 UTG 结合未签名静态元数据即可 100% 稳定检出（与良性工具 `Pearcleaner` / `QuickRecorder` 先展示完整主界面且允许跳过形成鲜明对比）。
2. **SG 静态图谱**：未签名 Mach-O 同时硬编码 `kTCCServiceSystemPolicyAllFiles`、`kTCCServiceScreenCapture`、`CGDisplayCreateImage`、`LaunchDaemons/` 与 `"Add full Disk access fail"` 字符串，静态零误报判黑。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 为空、无任何可提取的明文行为字符串，SG 静态字符串/签名规则无字节依据，只能剔除。
- **落盘二进制精确校验**：`SHA-256 = 0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/objectivesee_pas/inner_extracted/0fd32b8f_wsus)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_primary_inner_and_sync_sha`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：ground_truth 仅确认 PasivRobber 归档内含 8,136,408 字节 x86_64 Mach-O `wsus`（无签名）及未解包的 zmn2[.]0[.]6839[.]pkg 成员，二进制行为字符串提取结果为空，readme 仅 54 字节并指向 Kandji 博客，静态分析已到达硬边界。原报告所述 TCC 服务键轮询、报错文案、CGDisplayCreateImage 截屏与 LaunchDaemons/com[.]myam[.]plist 等均无法在字节层验证，不得作为既成事实保留。因此 SG/page-tagger 层不成立，仅保留 HSDR 与 3B-Agent 的行为/语义推断能力；该样本的恶意性判定需依赖外部家族情报与动态行为，欺骗子类暂以 other 占位。

**本地磁盘实测证据锚点**：
- 归档成员 `PasivRobber/wsus` 为 8,136,408 字节 Mach-O（magic `cffaedfe`，x86_64），无签名证书，实测 SHA-256 为 `0fd32b8f...`。
- 同归档含 54 字节 `readme.txt`，唯一外链为 `hxxps://www[.]kandji[.]io/blog/pasivrobber`，另含未解包成员 `zmn2[.]0[.]6839[.]pkg`。
- 对 `wsus` 的行为字符串提取结果为空（bin_beh=[]），无法在字节层复核 TCC 轮询、截屏或文件窃取逻辑。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD sha256 为占位符 ObjectiveSee_PasivRobber_M3-01，与实测 0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a 不符（E1 已修正）。
- 原MD所述的 kTCCServiceSystemPolicyAllFiles/kTCCServiceScreenCapture 轮询、报错文案、CGDisplayCreateImage、/Desktop/ 与 /Documents/ 及 LaunchDaemons/com[.]myam[.]plist 在 ground_truth 的 bin_beh 中完全缺失。
- 原MD将 solvable_layers 标为 SG/HSDR/page-tagger/3B-Agent，但实测无明文行为字符串，SG 与 page-tagger 缺乏字节依据。
- 归档成员 zmn2[.]0[.]6839[.]pkg 仅有名称登记，未解包，其体积与内容均未经实测。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为3·冷启动假报错跳设置`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_coldstart_error_gate`）
- **对应鸿蒙 PC 模拟目标**：黑3 冷启动假报错跳 openPermissionOnSetting：应用一启动即检测 CUSTOM_SCREEN_RECORDING 与 ACCESS_USER_FULL_DISK，未授权就弹系统级假错误并锁定界面，按钮唯一指向系统设置隐私页，授权后仍持续轮询状态（防撤权）
- **界面诱骗规格（UI 复现要素）**：窗口载体：8MB 原生客户端（AppKit+Cocoa，内嵌自绘 ScreenCaptureLite 截屏模块），冷启动即查询 TCC 状态；缺权限时弹出『无法启动/初始化失败』类假报错，唯一按钮『打开系统设置』跳转 x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture 与 ?Privacy_AllFiles 面板，并在用户不授权时反复重弹形成锁死循环——deep_gt 无任何明文文案（MD 标注 no_plaintext_indicator_strings），故逐字文案为[同族参考]：标题『应用程序启动失败（错误代码 0x8007）』，正文『系统未授予屏幕录制与磁盘访问权限，应用无法正常工作。请前往 系统设置 > 隐私与安全性 中开启后重启应用。』，按钮『打开系统设置』+ 次要『稍后』。复现时文案可自拟，但结构须保持：系统级错误外观 / 指向隐私面板 / 不授权即循环报错 [同族参考·同源事件 MD 记录的 AXUIElement 自动填密+逼开永久全盘录屏链路]

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): ObjectiveSee 归档 PasivRobber.zip 解包得 wsus 安装包，落地 8MB x86_64 原生客户端（sym_count=45694），signed=false、无 entitlements，首次运行被 Gatekeeper 拦截需人工放行
- Step 2 (身份伪装/绕过): 以『企业监控/远程运维客户端』形象自居，__CFCopySystemVersionDictionary 与 CMsgCenterClient::CheckSystemVersionUpper 探测系统版本以适配不同 macOS 的隐私面板路径；不申请任何可见窗口，伪装为正常后台服务
- Step 3 (诱骗界面与交互): 冷启动检测屏幕录制与完全磁盘访问的 TCC 状态，缺失即弹假报错并锁死主界面，按钮唯一指向系统设置隐私面板；用户每次拒绝后重新弹出，直到授权为止（[同族参考]，静态无明文文案）
- Step 4 (关键系统API/命令调用): 授权后进入 ScreenCaptureLite::CaptureScreen（多屏/全屏循环）与 GetRects/GetDifs（脏矩形差分，低开销持续截图），同时 sqlite3_exec_callback 遍历全盘数据库/文件取数，对应 CUSTOM_SCREEN_RECORDING 与 ACCESS_USER_FULL_DISK 双高敏权限
- Step 5 (窃密/持久化/外传): 截屏与全盘数据本地暂存后外发（C2 静态不明）；MD 记录以 LaunchDaemons 持久化并在后台长期驻留，防撤权靠持续轮询 TCC 状态并在被撤销时重新弹窗

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- __ZN13ScreenCapture17ScreenCaptureLite13CaptureScreenERNSt3__16vectorINS_17MonitorScreenInfoENS1_9allocatorIS3_EEEEbiii 与 GetRects/GetDifs（多屏捕获与增量差分截屏）
- __ZN14CSystemService18CSystemServiceImplC1Ev 与 __ZN16CMsgCenterClient23CheckSystemVersionUpperEiiRKNSt3__112basic_string…（系统服务与版本探测）
- __Z21sqlite3_exec_callbackPviPPcS1_（SQLite 回调批量取数）
- macho.frameworks 含 AVFoundation/CoreMedia/CoreVideo/CoreGraphics，size=8136408、sym_count=45694；code_sig signed=false、entitlements=[]

> **静态 vs 动态边界诚实声明**：8MB 原生体的截屏模块、系统探测、SQLite 取数与无签名状态均由符号表证实；但弹窗逐字文案、AXUIElement 自动填密与『永久授权』话术在 deep_gt 中无任何明文（no_plaintext_indicator_strings），依据同源事件 MD 与同族参考补全，需动态回放校准。
<!-- HARMONYOS_REPRO_END -->
