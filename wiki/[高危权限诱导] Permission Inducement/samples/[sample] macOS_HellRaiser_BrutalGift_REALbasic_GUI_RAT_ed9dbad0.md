---
title: "macOS HellRaiser / Brutal Gift 5.0b7（5.77MB REALbasic 多框架远控客户端实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "HellRaiser (Brutal Gift)"
sha256: "ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d"
archive_sha256: "699fe9a0afb3ce7ba2a3174a2ee403388f0b9ec4a8942b3717b2e4c3cba89c35"
first_seen: "2010-05-01"
source_pool: "local_objective_see"
parent_event: "[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ed9dbad0a9707b07\HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\HellRaiser (Brutal, HellRTS, PinHead).zip"
attack_surface: ["macOS-Trojanized-GUI-App", "macOS-Remote-Administration-Trojan"]
coercion_mechanisms: ["fake-entertainment-app-lure", "interactive-remote-control-abuse"]
evasion_techniques: ["realbasic-runtime-bundling", "multi-dylib-framework-packing", "93-member-bundle-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS HellRaiser / Brutal Gift 5.0b7（5.77MB REALbasic 多框架远控客户端实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `ed9dbad0a9707b070ca5b577448b585b9bbcd17ea2da907a077ecb7711dbd29d` |
| **原始交付文件名 / 归档** | `HellRaiser (Brutal, HellRTS, PinHead).zip` |
| **归属家族 / 赛道** | `HellRaiser (Brutal Gift)` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2010-05-01`（来源：`local_objective_see`） |
| **实测样本大小** | `5,907,418` 字节 |
| **本地落盘路径（永久留存）** | [HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ed9dbad0a9707b07/HellRaiser_Brutal_HellRTS_PinHead__HellRaiser.zip) |
| **本地归档路径** | [HellRaiser (Brutal, HellRTS, PinHead).zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/HellRaiser%20%28Brutal%2C%20HellRTS%2C%20PinHead%29.zip) |
| **父级事件档案** | [[[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案]] |

## 2. 核心发现摘要

Objective-See 收录的经典 macOS 远控套件 `HellRaiser`（实样包名 `Brutal Gift 5.0b7.app`，5.77 MB，含 93 个成员文件与多个 REALbasic 框架动态库 `RBAppearancePak.rbx_0.128.dylib`、`RBHTMLViewer.rbx_0.129.dylib` 及历史会话记录目录 `Aborted Attacks/17.08.08 - 16h46.bgaa`）。展示了非原生 C/Swift 的跨平台 GUI 框架（REALbasic）如何用于伪造完整图形化应用掩盖远控后门。

## 3. 逆向与静态结构实证

- 应用包结构：内含 93 个文件，完整伪装常规 macOS `.app` 目录树，附带 `RBAppearancePak`、`RBHTMLViewer` 等 REALbasic 动态库与 `NSURL` 网络组件。
- 运行痕迹留存：归档中仍保留攻击者测试/构建期残留的 `Brutal Gift/Aborted Attacks/17.08.08 - 16h46.bgaa` 日志文件，实证该家族为面向实战的交互式图形远控平台。
- 跨框架趋势对照：与现代 `OverLord`（Electron）、`PyStealer`（PyInstaller）、`RustyAttr`（Tauri）一脉相承，表明用重型 GUI 运行时伪装完整桌面软件是 macOS 长期持续的逃逸范式。

## 4. 完整诱导与攻击链还原

以图形应用或测试工具诱骗用户解压并运行无签名 `.app` -> 启动内置 REALbasic 图形运行时 -> 后台开放远控指令通道执行截屏、文件浏览、弹窗恐吓与命令执行。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Trojanized-GUI-App`, `macOS-Remote-Administration-Trojan`
- **诱导心理机制**：`fake-entertainment-app-lure`, `interactive-remote-control-abuse`
- **对抗逃逸特征**：`realbasic-runtime-bundling`, `multi-dylib-framework-packing`, `93-member-bundle-camouflage`
- **分层落地判定**：`SG` 针对无公证签名的重型第三方运行时（REALbasic/Electron/PyInstaller）且内含远控控制结构或敏感符号的 `.app` 建立包级特征；`HSDR` 监控此类应用对键盘事件、屏幕采集与异常端口的访问；`3B-Agent` 结合下载来源与运行后远控行为判定。
