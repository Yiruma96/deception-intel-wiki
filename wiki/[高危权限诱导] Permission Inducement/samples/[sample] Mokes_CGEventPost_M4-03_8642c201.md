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
parent_event: "../[事件] OSX.Mokes伪装Dropbox与Firefox后台辅助组件每三十秒自动截屏并录制麦克风与击键案.md"
attack_surface: macOS_TCC_Domino_And_ScreenSpy
coercion_mechanisms: [system_masquerade, dockless_lsuielement, multi_tcc_domino]
evasion_techniques: [cgeventpost_synthetic_input, cgdisplaycreateimage_spy, qt_crossplatform_backdoor, launchagents_persistence]
solvable_layers: [SG, HSDR, 3B-Agent]
tags: [sample-analysis, Mokes, macOS, 高危权限诱导, 密码框诱导, CGEventPost模拟输入, CGDisplayCreateImage截屏, LSUIElement隐身, 助记词窃取]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Mokes.zip"
sample_on_disk: true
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
