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
parent_event: "../[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: macOS_TCC_PickerBypass
coercion_mechanisms: [utility_cleaner_disguise, picker_bypass_overprivilege, single_path_settings_redirect]
evasion_techniques: [compiled_swift_storyboard_no_script, stprivilegedtask_elevation, swift_xor_obfuscation]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, InspectorCleaner, macOS, 高危权限诱导, 绕过Picker, 完全磁盘访问FDA, 纯编译Swift, STPrivilegedTask, 假清理工具]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f2d2f7d133309fe0\\f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip"
sample_on_disk: true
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
