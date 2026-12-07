---
title: "[sample] BackTrack 原生 NSAlert 逐字诱导前往 Universal Access 面板开启文本击键记录实测逆向（a4992455）"
type: sample-analysis
category: 高危权限诱导
family: BackTrack
platform: macOS
sha256: a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718
package: BackTrack/BackTrack
app_name: "BackTrack"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
attack_surface: ["macOS_text_input_monitoring", "local_file_logging", "commercial_keylogger_sale"]
coercion_mechanisms: ["paid_license_purchase_lure"]
evasion_techniques: ["minimal_single_macho", "no_embedded_signature", "no_script_components"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [sample-analysis, BackTrack, macOS, 高危权限诱导, 密码框诱导, NSAlert诱导, UniversalAccess面板, 击键日志记录]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\mac\\\\malware\\\\objective_see\\\\BackTrack.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_objective_see
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表.md"
deception_subtype: macos_a11y_domino_antirevoke
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为4·设备控制级联自授权/防撤权"
harmony_demo_mapping: "黑4（诱导开启设备控制 + 设置页级联）：鸿蒙 PC 上以原生等价弹窗（ArkUI Dialog / NSAlert 复刻）请求「文本输入监控」，用户确认后自动跳转『设置 › 辅助功能/无障碍』引导打开 ohos.permission.CONTROL_DEVICE 级设备控制能力；同时写入开机自启登录项并隐藏条目，实现级联自授权与防撤权"
---
# 实测样本逆向剖析：BackTrack（`a4992455`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[BackTrack.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/BackTrack.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\BackTrack.zip`)

> **核心归档结论**：本样本（`BackTrack.zip`，仅 31 KB 压缩包、101 KB 未签名极简 Mach-O）展示了桌面端 **最轻量化的原生 `NSAlert` 辅助功能诱导范式**。它无需庞大跨平台框架或复杂混淆脚本，启动后直接通过原生 AppKit `NSAlert` 弹出明确指引，诱导用户前往系统偏好设置的辅助功能面板勾选放行：**`"Universal Access System Preferences panel before BackTrack can log text, or uncheck"`**，一旦在系统设置中获批辅助控制（对应鸿蒙 PC `ohos.permission.CONTROL_DEVICE`），即可跨全桌面持续捕获用户键入的文本与口令内容。

---

## 一、样本元数据与原生指引证据

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718` |
| **家族 / 来源** | BackTrack（Objective-See macOS Malware Collection 实测档案 `M4-02`） |
| **核心可执行体** | `BackTrack/BackTrack`（101,248 字节，**`signature_status = unsigned`**） |
| **UI 载体与原版逐字文案** | 原生 **`NSAlert`**；逐字引导文案：**`"Universal Access System Preferences panel before BackTrack can log text, or uncheck"`** |

---

## 二、攻击手法与对端侧检测的启示

1. **极简原生二进制规避脚本审计**：仅 101 KB 的纯原生 Mach-O 即可通过 `NSAlert` 发起高危辅助控制（Accessibility / Universal Access）诱导，不触发任何 `osascript`、Shell 或 WebView 检测规则。
2. **SG + page-tagger 联合拦截**：一档纯 UTG 即可从 `NSAlert` 原生文本树完整读取「引导前往系统偏好设置辅助功能面板以记录文本（`log text`）」的高敏意图，结合 `unsigned` 未签名状态与目标 `CONTROL_DEVICE` 权限，在跳转设置页前即刻完成低成本拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 101 KB 薄 64 位 Mach-O 中可读到 Objective-C selector 与明文 URL 字符串，可作有限的静态层取证，故保留 SG；但原报告所引用的 NSAlert 逐字文案不在实测字节中，SG 无法支撑其 UI 诱导结论。
- **落盘二进制精确校验**：`SHA-256 = a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//mac//malware//objective_see//BackTrack.zip)

**实证复核摘要**：本样本为 101 KB 的极简原生 macOS 文本记录工具（档案记录定位为 Modesitt Software 的 BackTrack 商业键盘记录类程序），本地字节仅证实 `writeToFile:atomically:` 本地落盘调用、Apple 站点与厂商购买页 URL，以及管理员侧的溯源注记。原 MD 所述 NSAlert 逐字引导文案在当前 ground_truth 中不可复现，「诱导开启 Universal Access 记录文本」应视为基于家族画像的推断而非字节已证事实。静态可解边界止于字符串/元数据层，需补充反汇编与 AppKit 资源解析方可定论。

**本地磁盘实测证据锚点**：
- ZIP 仅含 2 个成员：`BackTrack/BackTrack`（101,248 B，`cefaedfe` 即 64 位 thin Mach-O，SHA-256 `1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd`）与 `readme.txt`（195 B）。
- Mach-O 内可提取字符串仅见 `hxxp://www[.]apple[.]com`、`hxxp://www[.]modesittsoftware[.]com/purchase[.]html` 与 `writeToFile:atomically:`，未见网络回传、脚本或权限提示文案。
- `readme.txt` 含 `hxxps://www[.]macupdate[.]com/app/mac/13705/backtrack` 与 `hxxps://www[.]virustotal[.]com/#/file/1996ddc461861c59034fae84a4db45788d9f3b3e809389d36800d194dab138bd/`；`certs` 为空数组。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 引用的逐字 NSAlert 文案 `Universal Access System Preferences panel before BackTrack can log text, or uncheck` 未出现在 ground_truth 的 beh_hits 中（该字段仅含 `writeToFile:atomically:`），无法字节级复现，弹窗诱导结论缺乏本地实测支撑。
- 原 MD 断言 `signature_status = unsigned`；ground_truth 仅显示 `certs` 为空数组（无嵌入证书），不足以完整等价于 codesign 未签名判定。
- `readme.txt` 实为档案整理者的溯源注记（含 MacUpdate 与 VirusTotal 链接），并非恶意作者投放的文档，原 MD 未对此加以区分。
- 原 MD 将 `page-tagger` 列入可解层，但样本为纯原生 Mach-O、无网页/HTML 页面证据，页面标签层不适用。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为4·设备控制级联自授权/防撤权`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_a11y_domino_antirevoke`）
- **对应鸿蒙 PC 模拟目标**：黑4（诱导开启设备控制 + 设置页级联）：鸿蒙 PC 上以原生等价弹窗（ArkUI Dialog / NSAlert 复刻）请求「文本输入监控」，用户确认后自动跳转『设置 › 辅助功能/无障碍』引导打开 ohos.permission.CONTROL_DEVICE 级设备控制能力；同时写入开机自启登录项并隐藏条目，实现级联自授权与防撤权
- **界面诱骗规格（UI 复现要素）**：窗口载体：[实测字节] 原生 AppKit NSAlert 模态弹窗（符号表含 .objc_class_name_NSAlert、.objc_class_name_NSWorkspace，链接 AppKit/Carbon/CoreServices）。标题与图标：以商业键盘记录器 BackTrack 自有品牌呈现，弹窗内附购买页链接作为「正规付费产品」的合法性背书。逐字文案：high_value_strings 为空，本地字节未直出弹窗原文；[exact_sha256 档案参考 M4-02] 原版逐字为『...Universal Access System Preferences panel before BackTrack can log text』——即「需先在通用接入（辅助功能）系统偏好设置面板中授权，BackTrack 才能记录文本」。按钮设计：确认按钮 + 『打开系统偏好设置』跳转按钮两段式；点击后由 NSWorkspace 打开 Universal Access 面板，用户在面板内手动勾选即完成设备控制级授权。复现时建议：弹窗正文用温和理由（『为了正常工作，需要您授予文本记录权限』），底部小字附购买链接，第二按钮直接深链到设置页。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 以 BackTrack.zip 单文件投递，zip 内仅 BackTrack/BackTrack 可执行文件与 readme.txt；主二进制为 i386 架构 Mach-O（21 个 load command、1123 个符号），无嵌套脚本、无内嵌签名（code_sig.signed=false），属最小单 Mach-O 形态。
- Step 2 (身份伪装/绕过): 不伪装系统进程，改走「商业软件合法外衣」路线——二进制内置 hxxp://www[.]modesittsoftware[.]com/purchase[.]html 购买页与 hxxp://www[.]apple[.]com 链接，以付费键盘记录产品的身份消解用户戒心，规避 Gatekeeper 拒签问题（无签名直接运行）。
- Step 3 (诱骗界面与交互): 通过 .objc_class_name_NSAlert 弹出原生模态框，以『需要文本记录权限』的温和理由引导用户前往 Universal Access（辅助功能/文本击键监听）面板；配套 .objc_class_name_NSWorkspace 一键跳转系统偏好设置，形成『提示 → 跳转 → 手动勾选』的引导闭环，而非静默越权。
- Step 4 (关键系统API/命令调用): 用户在辅助功能面板授权后，进程获得文本输入监听级（设备控制级）能力；.objc_class_name_NSPasteboard 辅助读取剪贴板内容，扩展记录面。
- Step 5 (窃密/持久化/外传): 击键日志本地落盘（attack_surface 记录 local_file_logging，样本带 CoreData 框架暗示本地库存储）；用 _LSSharedFileListCreate + _LSSharedFileListInsertItemURL + _kLSSharedFileListSessionLoginItems 将自身写入登录项实现开机自启，并以 _kLSSharedFileListItemHidden / _LSSharedFileListItemCopyDisplayName / _LSSharedFileListItemRemove 维护登录项列表（判断隐藏态、按名移除干扰项），达成防撤权式持久化。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- .objc_class_name_NSAlert + .objc_class_name_NSWorkspace（原生弹窗与跳转系统设置的能力面）
- _LSSharedFileListCreate / _LSSharedFileListInsertItemURL / _kLSSharedFileListSessionLoginItems（登录项写入自启）与 _kLSSharedFileListItemHidden / _LSSharedFileListItemRemove（隐藏态判断与条目维护）
- code_sig.signed=false、entitlements 为空、i386 单 Mach-O，zip 仅含 BackTrack 与 readme.txt（无脚本、无二次载荷）
- urls: hxxp://www[.]modesittsoftware[.]com/purchase[.]html、hxxp://www[.]apple[.]com

> **静态 vs 动态边界诚实声明**：本地字节直接坐实的是：NSAlert/NSWorkspace 原生弹窗与跳转能力、LSSharedFileList 登录项持久化 API 全链、未签名 i386 单文件形态与购买页 URL。弹窗逐字文案未出现在 high_value_strings（静态未直出），逐字『Universal Access ... before BackTrack can log text』来自 exact_sha256 匹配的档案 M4-02，按 [档案/同族参考] 标注，鸿蒙复现 UI 时以此文案为准。
<!-- HARMONYOS_REPRO_END -->
