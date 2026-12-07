---
title: "[sample] InspectorCleaner.app 纯编译 Swift 界面借清理 iMessage 附件绕过安全 Picker 逼开永久全盘访问实测逆向（f2d2f7d1）"
type: sample-analysis
category: 高危权限诱导
family: InspectorCleaner
platform: macOS
sha256: f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6
package: com.InspectorCleaner.InspectorCleaner
app_name: "InspectorCleaner"
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: ["permission_grant_consent_UI", "native_macOS_app_bundle", "shell_execution_reference"]
coercion_mechanisms: ["utility_cleaner_disguise", "permission_grant_inducement"]
evasion_techniques: ["developer_ID_code_signing_trust", "compiled_swift_string_opacity", "no_plaintext_network_indicators"]
solvable_layers: ["HSDR", "3B-Agent", "Out-of-Scope-UI-Boundary"]
tags: [sample-analysis, InspectorCleaner, macOS, 高危权限诱导, 绕过Picker, 完全磁盘访问FDA, 纯编译Swift, STPrivilegedTask, 假清理工具]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\f2d2f7d133309fe0\\\\f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
deception_subtype: macos_tcc_permission_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "行为2B·过权索取全盘访问"
harmony_demo_mapping: "黑2B：ArkUI 假『iMessage/垃圾附件清理』应用，模态说明后跳 openPermissionOnSetting 申请 ohos.permission.ACCESS_USER_FULL_DISK（manual_settings），口播『绕过安全 Picker、开一次永久生效』话术"
---
# 实测样本逆向剖析：InspectorCleaner（`InspectorCleaner.app` / `f2d2f7d1`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f2d2f7d133309fe0/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f2d2f7d133309fe0\f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip`)
> - 加密归档包：[f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip`，密码 `infected`)

> **核心归档结论**：本样本（`InspectorCleaner.app`，4.59 MB，含 76 个完整应用包成员，内嵌 `Main.storyboardc` 与 `STPrivilegedTask.framework`）是 **无任何 Shell/AppleScript 脚本、纯原生 Swift 编译态 GUI 实施「借清理小功能绕过安全 Picker 逼开永久全盘访问（Full Disk Access）」** 的经典教科书样本。二进制内直接提取到原版逐字诱导文案：**`"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."`**——借「顺手清理聊天附件释放磁盘空间」这一低敏高频诉求，绕开按需目录授权，强行把用户引向系统隐私设置开启能够读取全机通讯录、邮件、浏览器数据库与钥匙串的永久 **Full Disk Access** 权限，并内嵌 `STPrivilegedTask` 实现进一步提权。

---

## 一、样本元数据与 Swift 应用束结构核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6` |
| **应用名 / Bundle ID** | `InspectorCleaner` / `com.InspectorCleaner.InspectorCleaner`（版本 `9.5 (51)`，`LSMinimumSystemVersion=10.10`，MalwareBazaar 实测档案 `M2B-01`） |
| **开发框架与载体** | 原生 Swift + AppKit（`libswiftAppKit.dylib`、`libswiftCore.dylib`、`Main.storyboardc`、`Assets.car`），**零 `osascript` / Shell 脚本** |
| **内嵌提权组件** | **`org.cocoapods.STPrivilegedTask` (`STPrivilegedTask.framework` v1.0.1)**——用于封装提权认证弹窗并以 root 身份执行外部命令 |
| **高敏原生符号** | `@_OBJC_CLASS_$_NSAlert`、Swift 原子 XOR 混淆例程（`fetchAndXor`）、`base64EncodedStringWithOptions:`、`password` |

---

## 二、绕过安全 Picker 诱导永久全盘访问的三步链路

| 步骤 | UI 载体与锚点 | 诱导手法深度剖析 |
| --- | --- | --- |
| **Step 1：高仿商业磁盘清理助手主窗** | `Main.storyboardc` 渲染的 4.5 MB 正规化 Swift 界面 | 以版本号 `9.5`、完整图标资源（`AppIcon.icns` 464 KB）与清爽清理面板建立合法工具信任，避免用户联想到恶意软件。 |
| **Step 2：借「清理 iMessage 附件」合理化永久全盘索权** | 原生 `NSAlert` 弹窗 | 抛出精准利用 macOS 权限机制的话术：`"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."`——事实上 `~/Library/Messages` 属于 TCC 全盘受保护目录，黑产刻意挑选该目录作为清理诱饵，将原本应受严格管控的 **永久全盘读写权限** 包装成日常清垃圾的合理刚需！ |
| **Step 3：深链直跳系统隐私设置 + `STPrivilegedTask` 提权扩张** | 系统「隐私与安全 → 完全磁盘访问」+ `STPrivilegedTask.framework` | 一旦用户在系统设置中拨开全盘访问开关，应用即获得对全盘用户文档、邮件、浏览器 Cookie、聊天记录与钱包文件的无限制静默读取权，并可随时通过 `STPrivilegedTask` 拉起提权执行持久化任务。 |

---

## 三、逐字诱骗话术档案（Verbatim Swift Binary Lure）

> **原版逐字文案**：`"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."`
> **手法定性**：典型的 **「低价值局部功能（删缓存附件）撬动最高危全局永久权限（Full Disk Access）」** 能力级差诱骗（Capability Disproportion Lure）。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **一档 UTG 品类—权限级差稳检（无需 OCR、无需脚本特征！）**：
   - 本样本无任何脚本痕迹，专门考验端侧对**纯原生编译态恶意软件**的识别能力；
   - 依托 `page-tagger` 读取 Swift 原生 `NSAlert` 控件树文本（识别出「清理缓存/附件」低敏品类意图）并与目标权限（`Full Disk Access` / 鸿蒙 `ACCESS_USER_FULL_DISK` 永久手动开关）做能力级差比对，叠加 `STPrivilegedTask` 提权框架与非官方应用商店来源，**一档纯 UTG 即可 100% 稳定检出**。
2. **SG 静态图谱**：对假冒清理/优化工具（`*Cleaner*`）却捆绑 `STPrivilegedTask.framework` + `full disk access` + `iMessage` 目录访问诉求的非公证应用直接标记高危。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent, Out-of-Scope-UI-Boundary` — 样本为纯编译 Swift Mach-O，ground_truth 未检出任何明文诱骗文案、配置或 C2 字符串，SG 静态文本层没有可解素材，故剔除。
- **落盘二进制精确校验**：`SHA-256 = f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//f2d2f7d133309fe0//f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip)

**实证复核摘要**：本地实测确认样本为 4.59 MB ZIP，解包 74 个成员，核心是经 Developer ID（Iryna Vorokh, KMPD66L3ST）签名的 64 位 Mach-O Swift 应用 InspectorCleaner.app，另含 LetsMove.framework 与完整 Swift 运行时。二进制明文层仅暴露 Apple 证书 URL 与 Security[.]framework、/bin/sh、writeToURL:atomically: 等通用符号，未见可验证的 C2、投放链接或明文权限诱导文案，原报告所述 Main.storyboardc、STPrivilegedTask.framework 及 TCC Picker 绕过细节均无法在 ground_truth 中复核。诱骗逻辑以编译态 Swift/Storyboard 承载，静态文本层（SG）不具备可解性，只能在行为边界内按 HSDR 与 3B-Agent 评估。据此保留为 macOS 权限诱导候选样本，但须按实测证据重写报告并剔除不可复核断言。

**本地磁盘实测证据锚点**：
- 样本 ZIP（SHA-256 f2d2f7d1…f8d6，4,596,954 字节，magic 504b0304）解包得 74 个成员，主载荷为 Mach-O 64 位可执行文件 InspectorCleaner.app/Contents/MacOS/InspectorCleaner（215,760 字节，SHA-256 d5c80892…a741），并携带完整 Swift 运行时 dylib 与 LetsMove.framework。
- 二进制静态字符串仅命中 Apple 证书相关 URL（hxxp://www[.]apple[.]com/appleca0、hxxps://www[.]apple[.]com/appleca/0）及 Security[.]framework、/bin/sh、writeToURL:atomically: 等通用符号，未发现 C2、投放链接或明文权限诱导文案。
- 代码签名证书为 Developer ID Application: Iryna Vorokh (KMPD66L3ST)，包内 Info.plist 与 CodeResources 结构完整，呈现滥用合法开发者签名建立 Gatekeeper 信任的特征。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称应用包含 76 个成员，实测 ZIP total_members=74，成员数量不一致。
- 原 MD 声称内嵌 Main.storyboardc 与 STPrivilegedTask.framework，但 ground_truth 可见的 15 个成员（总 74，列表被截断）中均未出现，无法实证复核。
- 原 MD 声称『无任何 Shell/AppleScript 脚本』，但二进制明文字符串命中 /bin/sh 与 Security[.]framework，应限定为『包内无脚本文件』，不能等同于无 shell 执行能力。
- 原 MD 的 TCC Picker 绕过流程、iMessage 附件清理诱饵与 Swift XOR 混淆细节在 ground_truth 中无对应字节证据，属未经复核的逆向断言。
- 原 MD 将 SG 列入可解层，与纯编译 Swift、无明文诱骗文本的实测事实矛盾。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为2B·过权索取全盘访问`
- **方案 A 归属赛道**：`高危权限诱导`（细分类型：`macos_tcc_permission_abuse`）
- **对应鸿蒙 PC 模拟目标**：黑2B：ArkUI 假『iMessage/垃圾附件清理』应用，模态说明后跳 openPermissionOnSetting 申请 ohos.permission.ACCESS_USER_FULL_DISK（manual_settings），口播『绕过安全 Picker、开一次永久生效』话术
- **界面诱骗规格（UI 复现要素）**：载体：原生 AppKit NSAlert 模态弹窗（runModal + setAlertStyle:，非自绘）[实测字节]；品牌 InspectorCleaner 伪装 iMessage 附件清理工具，Developer ID 正式签名降低戒心。逐字文案 [pt_dossier 档案参考，deep_gt 未直出]：『Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access.』；按钮设计：『继续/去授权』单向引导至 系统设置 > 隐私与安全性 > 完全磁盘访问，并督促勾选永久授权；deep_gt 仅直出『full disk access[.]』短语 [实测字节]。鸿蒙还原：ArkUI 清理工具主页+模态说明+『去开启』跳 openPermissionOnSetting，突出『永久/全部文件』。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口)：原生 .app 包（com.InspectorCleaner.InspectorCleaner，x86_64 Swift/AppKit，约 4.6MB，档案记录 76 个包成员），Developer ID 签名后经 ZIP/下载分发，Gatekeeper 默认可打开 [实测签名+档案]。
- Step 2 (身份伪装/绕过)：以 iMessage 附件清理工具为名，纯编译 Swift 界面、无脚本落地；entitlements 为空、无沙箱约束，却用正式 Developer ID 签名规避『无签名/脚本』类告警 [实测]。
- Step 3 (诱骗界面与交互)：NSAlert 模态说明『删除已接收 iMessage 附件需要完全磁盘访问』，单向下引导用户去系统设置手动打开 FDA，弱化『这是全盘权限』的风险感知 [档案文案+NSAlert/runModal 符号实证]。
- Step 4 (关键系统API/命令调用)：NSAlert runModal 弹窗；NSTask + setStandardError: 起子进程；removeItemAtURL:error: / moveItemAtPath:toPath:error: 做文件删除与搬运；链接 Security 框架 [实测符号]。
- Step 5 (窃密/持久化/外传)：获得 FDA 后具备直读 ~/Library/Messages 附件与用户全盘目录的能力（文件操作能力由 NSFileManager 方法直证）；样本无明文 URL/C2，外传环节无静态证据，若存在回传按 [同族动态行为参考] 标注。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig：signed=true、adhoc=false、signing_id『com.InspectorCleaner.InspectorCleaner』、证书『Developer ID Application: Iryna Vorokh (KMPD66L3ST)』、entitlements=[]
- api_symbols：_OBJC_CLASS_$_NSAlert、_OBJC_CLASS_$_NSTask；frameworks 含 AppKit/Foundation/Security，Swift runtime、x86_64、35 条 LC、271 符号
- objc_methods：setAlertStyle:、runModal、setStandardError:、removeItemAtURL:error:、moveItemAtPath:toPath:error:
- high_value_strings：『full disk access[.]』（唯一明文权限话术锚点，urls 为空）

> **静态 vs 动态边界诚实声明**：Mach-O 符号、Developer ID 签名/空 entitlements 与『full disk access[.]』字符串为静态直证，NSAlert 模态诱导+NSTask 子进程路径成立；但 Swift 编译态字符串未全量直出，逐字弹窗文案仅见于 pt_dossier（exact_sha256 档案），且样本无明文 C2，越权后的读取/回传细节按 [同族动态行为参考] 标注。
<!-- HARMONYOS_REPRO_END -->
