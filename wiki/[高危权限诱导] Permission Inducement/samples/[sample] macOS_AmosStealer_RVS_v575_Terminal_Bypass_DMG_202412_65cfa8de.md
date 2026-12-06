---
title: "macOS AmosStealer RVS_v.5.75.dmg（2024-12 同模板 Terminal.app 拖放 + Base64 窃密镜像实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "AmosStealer"
sha256: "65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc"
archive_sha256: "79f30d848bbb129cb39c86e24d466ba9b8d0a346e5c3815e91e85efc6295768a"
first_seen: "2024-12-21"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\65cfa8debb157a91\RVS_v.5.75.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip"
attack_surface: ["macOS-DMG-Terminal-Drag-Bypass", "macOS-Gatekeeper-Evasion"]
coercion_mechanisms: ["drag-to-terminal-visual-coaching", "fake-software-update-lure"]
evasion_techniques: ["hfs-zlib-compressed-dmg", "terminal-symlink-gatekeeper-bypass", "base64-staged-shell"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS AmosStealer RVS_v.5.75.dmg（2024-12 同模板 Terminal.app 拖放 + Base64 窃密镜像实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc` |
| **原始交付文件名 / 归档** | `RVS_v.5.75.dmg` |
| **归属家族 / 赛道** | `AmosStealer` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2024-12-21`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `454,598` 字节 |
| **本地落盘路径（永久留存）** | [RVS_v.5.75.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/65cfa8debb157a91/RVS_v.5.75.dmg) |
| **本地归档路径** | [65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/65cfa8debb157a91e0110fb7579f466e405d5b8aa9d53ff9339632bf4494b1cc.zip) |
| **父级事件档案** | [[[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案]] |

## 2. 核心发现摘要

2024-12-21 捕获的 `AmosStealer` `RVS_v.5.75.dmg`（443 KB，解压块 862 KB），与 5 周后的 `PollensSetup_v.5.41.dmg`（`db59612d`）共享同一套 `Terminal.app` + `base64` + `.1.dylib` 卷内构造，实证 AMOS 在 2024 年底至 2025 年初已将“拖入终端”模式标准化为 MaaS 批量生成选项。

## 3. 逆向与静态结构实证

- HFS+ 块级实测解压（862 KB）：检出 `Terminal.app`、`base64`、`Applications`、`.1.dylib` 与 `libSystem.B.dylib`，未含有效 Apple 商业签名。
- 跨月 MaaS 模板关联：文件命名范式 `<Brand>_v.<X>.<YY>.dmg` 与 `PollensSetup_v.5.41.dmg`、`Launcher_v.7.38.dmg`、`KakaoTalk_v.7.40.dmg` 完全一致，说明同一套 AMOS 后台生成器按诱饵词自动渲染背景图与卷名。
- 443 KB 体量较 125 KB 变种增大主要源自高分辨率诱饵引导背景图（引导“请拖拽至终端以修复损坏应用”）。

## 4. 完整诱导与攻击链还原

诱导下载 `RVS_v.5.75.dmg` -> 挂载卷以伪造安装背景引导拖拽可执行脚本至 `Terminal.app` -> 绕过 Gatekeeper 在用户上下文无感解码执行 AMOS 主窃密体。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Terminal-Drag-Bypass`, `macOS-Gatekeeper-Evasion`
- **诱导心理机制**：`drag-to-terminal-visual-coaching`, `fake-software-update-lure`
- **对抗逃逸特征**：`hfs-zlib-compressed-dmg`, `terminal-symlink-gatekeeper-bypass`, `base64-staged-shell`
- **分层落地判定**：`SG` 针对 DMG 卷内 `Terminal.app` 替身与 `.1.dylib`/Base64 启动脚本文本执行毫秒级静态拦截；`HSDR` 阻断 `Terminal` 从挂载镜像路径拉起未签名载荷或 `osascript`；`page-tagger` 结合 DMG 窗口引导语识别社工拖放；`3B-Agent` 关联批量 `*_v.X.XX.dmg` 投放特征快速封堵。
