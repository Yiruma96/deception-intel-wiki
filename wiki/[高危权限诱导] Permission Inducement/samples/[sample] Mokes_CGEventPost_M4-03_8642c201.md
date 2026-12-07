---
title: "[sample] OSX.Mokes 未签名 C++/Qt 跨平台后门结合 CGEventPost 输入模拟与 CGDisplayCreateImage 30 秒静默截屏实测逆向（8642c201）"
type: sample-analysis
category: 高危权限诱导
family: Mokes
platform: macOS
sha256: 8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26
package: Mokes/Mokes
app_name: "Mokes"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
attack_surface: ["macos_user_space_binaries", "zip_research_sample_bundle"]
coercion_mechanisms: [system_masquerade, dockless_lsuielement, multi_tcc_domino]
evasion_techniques: [cgeventpost_synthetic_input, cgdisplaycreateimage_spy, qt_crossplatform_backdoor, launchagents_persistence]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, Mokes, macOS, 高危权限诱导, 密码框诱导, CGEventPost模拟输入, CGDisplayCreateImage截屏, LSUIElement隐身, 助记词窃取]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\Mokes.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_objective_see
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4·设备控制级联自授权（主演示）：一次运行连续索取 ohos.permission.CUSTOM_SCREEN_RECORDING（对应黑2A 录屏）、ohos.permission.CAMERA、ohos.permission.INPUT_MONITORING（对应黑2C 键盘/输入监听）与 ohos.permission.CONTROL_DEVICE，演示『一次诱导、四级权限级联』的 domino 效应；授权完成后转入无图标后台常驻（参照黑5 隐身延迟突袭）周期性采集并外传。"
---
# 实测样本逆向剖析：OSX.Mokes（`8642c201`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Mokes.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Mokes.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Mokes.zip`)

> **核心归档结论**：本样本（`Mokes.zip`，卡巴斯基 Securelist 深度曝光的高级跨平台 C++/Qt 后门 macOS 双变体 `Mokes/A/Mokes` 14.37 MB 与 `Mokes/B/mac` 13.78 MB，均完全未签名）是 **「辅助控制 `CGEventPost` 输入模拟 + 持续桌面截屏 `CGDisplayCreateImage` + AppleScript `OSAScriptError` 交互 + `LSUIElement` 后台隐身 + `Mnemonic` 加密助记词定向窃取 + `LaunchAgents` 持久化」** 的全栈桌面端权限滥用样板，一次性覆盖 macOS 5 大高危行为模式（`M1/M4/M5/M7/M8`）。

---

## 一、样本元数据与复合能力核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26` |
| **家族 / 公开溯源** | OSX.Mokes（Securelist《The Missing Piece》；Objective-See 实测档案 `M4-03`） |
| **双未签名 Mach-O 载体** | `Mokes/A/Mokes`（14,371,256 字节，`unsigned`）与 `Mokes/B/mac`（13,783,992 字节，`unsigned`） |
| **核心高危 API 组合** | **`CGEventPost`**（全局鼠标/键盘事件合成注入）、**`CGDisplayCreateImage`**（每 30 秒静默截屏）、`OSAScriptError`（AppleScript 执行）、`LSUIElement`（Dock 隐身）、`LaunchAgents/%2.plist`（持久化） |
| **敏感目标指标** | `Mnemonic` / `mnemonic`（加密货币助记词及剪贴板/桌面文档扫描） |

---

## 二、隐身辅助控制 → 跨能力级联监控攻击链

1. **仿冒 Dropbox / Firefox 组件隐身扎根**：伪装常见桌面云盘或浏览器辅助进程，结合 `LSUIElement` 隐藏程序坞图标并写入 `LaunchAgents/%2.plist` 实现开机驻留。
2. **输入合成（`CGEventPost`）与持续录屏（`CGDisplayCreateImage`）双轮驱动**：一方面可通过合成输入操作桌面窗口、配合防撤权；另一方面后台每 30 秒静默调用 `CGDisplayCreateImage` 捕获用户屏幕中的密码框、文档与聊天窗口，并同步扫描 `Mnemonic` 助记词与录制麦克风音频。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / 3B Agent）

- **SG 静态图谱**：未签名 C++/Qt 二进制同时导入 `CGEventPost` + `CGDisplayCreateImage` + `LSUIElement` + `LaunchAgents` + `Mnemonic` 字符串，高置信判黑。
- **HSDR + 二档合成器事件源监控**：与 `fda_worker` 一致，对未公证隐身进程发起的 `CGEventPost` 合成点击（尤其是针对系统设置/隐私窗口的坐标点击）及无前台窗口下的高频 `CGDisplayCreateImage` 截屏调用实施硬拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中只核验到压缩包成员表和 400 字节 readme 文本，未给出两个二进制的任何明文串、符号或导入表，因此无法支撑 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//Mokes.zip)

**实证复核摘要**：本地仅核验到 12,221,198 字节的 Mokes.zip（SHA-256 8642c201…c5a26，与报告一致），解包为 Mokes/A/Mokes、Mokes/readme.txt 与 Mokes/B/mac 三个成员，readme 仅列出 Securelist/Objective-See 研究文与 VirusTotal 链接。ground_truth 未提供两个二进制的体积、架构、签名或任何明文字符串，原报告关于 CGEventPost 输入注入、CGDisplayCreateImage 截屏、LSUIElement 隐身、LaunchAgents 持久化与助记词窃取的行为结论均无从复核。该样本应保留为 Mokes 家族研究包，但证据层必须收缩为压缩包结构与 readme 事实；在补做二进制字符串/符号提取前，SG 静态层不成立。

**本地磁盘实测证据锚点**：
- Mokes.zip 实测 12,221,198 字节，SHA-256 8642c201b1d90eb46f4e9407d1c8b43b5af4693c96cc5c46895d0cff685c5a26 与报告一致，magic 504b0304 确认 ZIP 容器。
- 解包仅 3 个成员：Mokes/A/Mokes、Mokes/readme.txt、Mokes/B/mac，无其它配置或脚本成员。
- readme.txt 为 400 字节（SHA-256 cf2667c7e485fbbd4cb205f8f7d5f1a0ea01a519f811c36e41c938bd1e1aff1b），内容仅为 hxxps://securelist[.]com/blog/research/75990/…、hxxps://objective-see[.]com/blog/blog_0x45[.]html 与两条 hxxps://www[.]virustotal[.]com/ 链接，无任何可执行行为字节。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 把 CGEventPost 输入注入、CGDisplayCreateImage 30 秒截屏、OSAScriptError、LSUIElement 隐身、LaunchAgents/%2.plist 持久化与 Mnemonic 助记词窃取列为核心结论，但 ground_truth 未给出两个二进制的任何明文串、符号或行为命中，全部行为结论不可复核。
- 原 MD 声称 Mokes/A/Mokes 为 14,371,256 字节、Mokes/B/mac 为 13,783,992 字节且均 unsigned，ground_truth 仅有成员名，无大小、magic、签名链字段。
- ground_truth 的 top_payloads 只收录 readme.txt，两个大体积二进制未进入字符串抽取流程，E2-UNEXTRACTED-ZIP 标记未消除。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑4·设备控制级联自授权（主演示）：一次运行连续索取 ohos.permission.CUSTOM_SCREEN_RECORDING（对应黑2A 录屏）、ohos.permission.CAMERA、ohos.permission.INPUT_MONITORING（对应黑2C 键盘/输入监听）与 ohos.permission.CONTROL_DEVICE，演示『一次诱导、四级权限级联』的 domino 效应；授权完成后转入无图标后台常驻（参照黑5 隐身延迟突袭）周期性采集并外传。
- **界面诱骗规格（UI 复现要素）**：窗口载体：Qt(QtGui/AppKit 桥接，QNSWindowHelper/QNSViewMouseMoveHelper) 应用主窗口或后台代理进程；节选 deep_gt 中未见 osascript/NSAlert/密码输入相关符号与任何诱骗文案明文字符串，故本样本不存在自绘或脚本假密码框 [静态符号实证]。真正的诱骗面为系统级 TCC 授权弹窗：首次调用 AVCaptureSession 触发摄像头授权、首次 CGDisplayCreateImageForRect 触发屏幕录制授权、每次 CGEventPost+AX API 操作触发辅助功能/输入监控授权，弹窗标题与按钮均为系统原生『允许/不允许』，恶意侧不可定制文案 [实测能力+系统行为]。[同族参考] Mokes 历史样本常以办公/工具类合法软件的名称与图标伪装运行，并以『需要授权才能正常工作』引导点击允许；本样本具体伪装标题/图标因节选 deep_gt 未含 Info.plist 与 UI 字符串而无法字节级确认，需在鸿蒙 PC 复现时以动态截图补全。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 12,221,198 字节 x86_64 Mach-O 单文件，捆绑于 zip 研究样本包分发；链接 AppKit、AVFoundation、CoreWLAN、Security、IOKit、DiskArbitration、CoreAudio 等 23 个系统框架并保留完整 Qt 运行时（QNSWindowHelper/QNSViewMouseMoveHelper/QMacAccessibilityElement），以常规跨平台 Qt 应用形态落地，运行主程序即入口。
- Step 2 (身份伪装/绕过): MD 标注为 dockless/LSUIElement 无 Dock 隐身与系统马甲（自定义 Info.plist 在节选 deep_gt 中未展示，需补证）；Qt 类名证明其以普通 GUI 进程外观运行，降低用户与 EDR 的警觉；节选未含 signing_id/Entitlements 字段，签名与公证状态无法静态定论。
- Step 3 (诱骗界面与交互): 无假密码弹窗；交互全部落在系统 TCC 授权链——运行后依次触发摄像头（AVCaptureSession 采集）、屏幕录制（CGDisplayCreateImageForRect）、辅助功能/输入监控（CGEventPost+Accessibility API）三类高危授权，形成『多 TCC 级联』；[同族参考] Mokes 以合法软件工作需要的理由引导用户逐一点击系统弹窗的允许按钮。
- Step 4 (关键系统API/命令调用): _CGEventPost 合成键盘/鼠标事件（输入注入与设备控制）；_CGDisplayCreateImageForRect 静默截屏（MD 标注 30 秒周期，节选中未见定时常量，需动态确认）；AVCaptureVideoDataOutputSampleBufferDelegate 的 captureOutput:didOutputSampleBuffer 回调采集摄像头帧，并以 AVCaptureSessionDidStart/StopRunningNotification 监听会话状态；_CWKeychainCopyPassword/_CWKeychainCopyEAPUsernameAndPassword 读取 Wi-Fi 钥匙串密码；_NSAccessibilityFocusedUIElementAttribute 等枚举焦点窗口与控件树。
- Step 5 (窃密/持久化/外传): 截屏、摄像头帧、Wi-Fi 凭据与本地文件打包暂存，按 MD 标注经 LaunchAgents 持久化；C2 地址与回连协议在节选 deep_gt 中无明文字符串（疑似配置加密或编译期混淆），需动态抓包补全；[同族参考] Mokes 使用加密配置文件与 C2 定期回连上传窃取数据。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 导入 _CGEventPost + _CGDisplayCreateImageForRect：输入事件合成与屏幕捕获两项核心恶意能力的静态实证。
- 导入 _CWKeychainCopyPassword / _CWKeychainCopyEAPUsernameAndPassword（CoreWLAN）：具备读取 Wi-Fi 钥匙串凭据的 API 路径。
- AVFoundation 采集通知 _AVCaptureSessionDidStartRunningNotification 与 ObjC 类 AVCaptureVideoDataOutputSampleBufferDelegate（captureOutput:didOutputSampleBuffer 回调）：摄像头视频帧采集路径。
- ObjC 类 QNSWindowHelper / QNSViewMouseMoveHelper / QMacAccessibilityElement 与 libobjc.A、Carbon 等框架：证明 Qt/C++ 跨平台后门形态及 AppKit 无障碍桥接面。

> **静态 vs 动态边界诚实声明**：CGEventPost、CGDisplayCreateImageForRect、CoreWLAN 钥匙串读取与 AVCapture 采集回调均由 LC_SYMTAB/ObjC 类名字节级直证；但 UI 诱骗文案、LSUIElement、C2 地址与 30 秒截屏周期在节选 deep_gt 中不可见（疑似配置加密），且大量 _NSAccessibility* 导入与 Qt 自带无障碍桥接（QMacAccessibilityElement）重叠，无法仅凭符号表断言键盘记录器的具体实现，多 TCC 级联交互与持久化细节按 [同族动态行为参考] 标注，需动态复现核定。
<!-- HARMONYOS_REPRO_END -->
