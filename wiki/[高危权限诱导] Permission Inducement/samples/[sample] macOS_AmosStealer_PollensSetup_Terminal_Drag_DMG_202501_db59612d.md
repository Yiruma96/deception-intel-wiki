---
title: "macOS AmosStealer PollensSetup_v.5.41.dmg（2025-01 卷内嵌 Terminal.app 拖放绕过 Gatekeeper 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "AmosStealer"
sha256: "db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9"
archive_sha256: "3477463413390d50ba912f02bd0140955524f8f2e36bf5d74757615e014dc3dd"
first_seen: "2025-01-28"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\db59612d5e4fc82a\PollensSetup_v.5.41.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip"
attack_surface: ["macOS-DMG-Terminal-Drag-Bypass", "macOS-Gatekeeper-Evasion"]
coercion_mechanisms: ["drag-to-terminal-visual-coaching", "fake-versioned-installer-lure"]
evasion_techniques: ["hfs-zlib-compressed-dmg", "terminal-symlink-gatekeeper-bypass", "base64-staged-shell"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS AmosStealer PollensSetup_v.5.41.dmg（2025-01 卷内嵌 Terminal.app 拖放绕过 Gatekeeper 实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9` |
| **原始交付文件名 / 归档** | `PollensSetup_v.5.41.dmg` |
| **归属家族 / 赛道** | `AmosStealer` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2025-01-28`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `128,186` 字节 |
| **本地落盘路径（永久留存）** | [PollensSetup_v.5.41.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/db59612d5e4fc82a/PollensSetup_v.5.41.dmg) |
| **本地归档路径** | [db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/db59612d5e4fc82a8ff1a87b7cf92e447bf7f0a37aec9b66ee5e2a84e8a98ce9.zip) |
| **父级事件档案** | [[[事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案]] |

## 2. 核心发现摘要

2025-01-28 捕获的 `AmosStealer` 变种 `PollensSetup_v.5.41.dmg`（125 KB，解压 HFS+ 块 986 KB）。对 DMG 内部 zlib 块实测解压直接提取出 `Terminal.app`、`Applications` 与 `base64` 关键引证，实证 2025 年 AMOS 全面转向**“拖入 Terminal.app 图标”**的新型交互式 Gatekeeper 绕过范式。

## 3. 逆向与静态结构实证

- HFS+ 块级实测解压（986 KB）：卷内显式包含 `Terminal.app`、`base64`、`Applications` 与 `libSystem.B.dylib` 引证，以及 `.1.dylib` / `www.app` 占位构件。
- 诱导绕过原理：传统 DMG 图标为“拖入 Applications”，本样本将右侧目标替换为 `Terminal.app` 替身；用户拖放后由系统原生终端直接解释执行脚本，彻底规避 Finder 双击触发的 Gatekeeper 拦截弹窗。
- 版本号拟真：`PollensSetup_v.5.41.dmg` 伪造具体小版本号降低受害者戒心，同时 125 KB 压缩镜像体量暴露其纯加载器本质。

## 4. 完整诱导与攻击链还原

受害者下载并挂载 `PollensSetup_v.5.41.dmg` -> 按卷背景图文将左侧安装图标拖入右侧 `Terminal.app` -> Terminal 自动执行卷内 Base64 编码脚本 -> 触发后续 `osascript` 假密码框与钥匙串/浏览器窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Terminal-Drag-Bypass`, `macOS-Gatekeeper-Evasion`
- **诱导心理机制**：`drag-to-terminal-visual-coaching`, `fake-versioned-installer-lure`
- **对抗逃逸特征**：`hfs-zlib-compressed-dmg`, `terminal-symlink-gatekeeper-bypass`, `base64-staged-shell`
- **分层落地判定**：`SG` 静态解析 DMG 解压卷目录，凡发现卷内嵌入指向 `/System/Applications/Utilities/Terminal.app` 的替身/符号链接直接判为高危（正常商用软件绝不要求拖入 Terminal 安装）；`HSDR` 监控 `Terminal` 以 `/Volumes/*` 为参数启动并解码 Base64；`page-tagger` 对挂载卷含“拖入终端”视觉指引打标；`3B-Agent` 实现零误报拦截。
