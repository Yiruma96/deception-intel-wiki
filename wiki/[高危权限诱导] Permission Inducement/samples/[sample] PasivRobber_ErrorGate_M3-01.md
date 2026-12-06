---
title: "[sample] PasivRobber 77MB 原生客户端冷启动轮询全盘与录屏 TCC 状态假报错锁死实测逆向（M3-01）"
type: sample-analysis
category: 高危权限诱导
family: PasivRobber
platform: macOS
sha256: ObjectiveSee_PasivRobber_M3-01
package: PasivRobber/wsus
app_name: "PasivRobber (wsus)"
date_analyzed: 2026-12-06
parent_event: "../[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: macOS_TCC_ColdStartErrorGate
coercion_mechanisms: [cold_start_error_gate, polling_lockout_loop, no_skip_degrade]
evasion_techniques: [unsigned_native_macho_pkg, tcc_dual_service_polling, launchdaemons_persistence]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, PasivRobber, macOS, 高危权限诱导, 冷启动假报错门控, 全盘访问FDA, 屏幕录制TCC, LaunchDaemons持久化]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\PasivRobber.zip"
sample_on_disk: true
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
