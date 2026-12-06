---
title: "macOS 2025-10 OdysseyStealer 完整磁盘镜像 Launcher.dmg（276 KB UDIF koly 镜像配对全加密 C++ Launcher 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "macOS"
family: "OdysseyStealer-DMG"
sha256: "4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe"
first_seen: "2025-10-13"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4670b878a89813d2\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip"
parent_page: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md"
attack_surface: ["macOS-DMG-Gatekeeper-Bypass", "macOS-Keychain-Credential-Theft"]
coercion_mechanisms: ["fake-macos-launcher-dmg-drag-or-rightclick-lure"]
evasion_techniques: ["compact-276kb-udif-koly-compressed-dmg", "zero-plaintext-inner-macho-payload"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# macOS 2025-10 OdysseyStealer 完整磁盘镜像 Launcher.dmg（276 KB UDIF koly 镜像配对全加密 C++ Launcher 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe` |
| **归档 SHA-256（MalwareBazaar）** | `4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe` |
| **原始文件名 / 类型** | `Launcher.dmg` / `dmg`（`276,703` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `OdysseyStealer-DMG` |
| **首次捕获日期 / 情报标签** | `2025-10-13` / `dmg, macOS, OdysseyStealer, traff1` |
| **本地解包实样路径** | [4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4670b878a89813d2/4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4670b878a89813d2\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.dmg`) |
| **本地原始加密归档路径** | [4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4670b878a89813d21a235ff5ecf77b65a515efeeac0ce091aab52efc953f4ebe.zip`) |
| **挂载父页面** | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实样深度逆向摘要

2025-10-13 同日配对捕获的 **`OdysseyStealer` 原始投递容器 `Launcher.dmg`**（276,703 字节，标准 UDIF 尾部魔数 `koly`），与第 44 波全加密 184 KB C++ Fat Mach-O `Launcher`（`eb901e83`）构成 **完整“DMG 镜像载体 → 内部全加密 Mach-O 窃密体”双层原样闭环**。整份压缩 DMG 镜像内完全无明文 AppleScript/URL 字符串，证明 2025–2026 新一代 macOS 窃密器已在容器层与二进制层实现双重静默化。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`dmg` / `276,703` 字节
- **文件头魔数**：`0x78da6360`
- 完整 DMG → Mach-O 同日配对实证：276 KB 压缩 UDIF（`koly`）精准对应同日 184 KB `OdysseyStealer Launcher`（`eb901e83`），静态字符串扫描全为空。

## 4. 真实诱导与攻击链还原

借假软件下载页或搜索广告投放 `Launcher.dmg` -> 引导受害者挂载镜像并右键打开或拖入终端绕过 Gatekeeper -> 运行内部全加密 `OdysseyStealer` 弹假密码框窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未公证紧凑 `.dmg` 内嵌无签名通用胖二进制触发预警；`HSDR` 在由 `/Volumes/` 挂载点执行的二进制尝试弹出系统密码框或遍历钥匙串/浏览器时立即拦截。
