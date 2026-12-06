---
title: "macOS MacSync Launcher.dmg（2026-07 极简 115KB GPT 镜像与 whale-complex-site 投递实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "MacSync"
sha256: "12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900"
archive_sha256: "9da4943ab7bdf1ec86a390bdd005d500d9d719f08f60d51b6b7bce3674c51307"
first_seen: "2026-07-26"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\12f1e8ea44fae73b\Launcher.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip"
attack_surface: ["macOS-DMG-Gatekeeper-Bypass", "macOS-Unsigned-App-Bundle"]
coercion_mechanisms: ["generic-launcher-lure", "gatekeeper-manual-override"]
evasion_techniques: ["compact-zlib-dmg-container", "unsigned-ad-hoc-bundle", "staged-web-lure-domain"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS MacSync Launcher.dmg（2026-07 极简 115KB GPT 镜像与 whale-complex-site 投递实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900` |
| **原始交付文件名 / 归档** | `Launcher.dmg` |
| **归属家族 / 赛道** | `MacSync` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-07-26`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `117,984` 字节 |
| **本地落盘路径（永久留存）** | [Launcher.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/12f1e8ea44fae73b/Launcher.dmg) |
| **本地归档路径** | [12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/12f1e8ea44fae73b7636824985c04866d44dce4c76c203fe4c547d781416b900.zip) |
| **父级事件档案** | [[[事件] Mac.c演进为MacSync原生二进制加载器虚构加密钱包Toria分发DMG借iCloud中转窃取钥匙串案]] |

## 2. 核心发现摘要

2026-07-26 捕获的 `MacSync` 家族极简安装包 `Launcher.dmg`（118 KB，MalwareBazaar 关联标签 `whale-complex-site`），采用超轻量级 GPT/MBR 分区 DMG 仅封装微型启动器 `www.app`，用于在受控钓鱼着陆页引导 macOS 用户绕过 Gatekeeper 触发二阶段 AppleScript/Mach-O 窃密链。

## 3. 逆向与静态结构实证

- 容器形态：标准 UDIF DMG（尾部 `koly` 签名，`zlib` `78 01` 低压缩流，仅 115 KB），内含 Protective MBR + Primary GPT 分区与 `www.app` 畸形占位命名。
- 家族演进印证：与 Wave 30（`40392d80` 单按钮 FDA 脚本）、Wave 32（`ed980f2f` 编译态 JXA `Wavel`）及 Wave 34（`8c5586bd` `Wavel.dmg`）构成 2026 年 7–9 月 `MacSync` 完整跨月样本时间线。
- 证书状态：未见有效 Apple Developer ID 商业签名，完全依赖挂载卷内图文引导或 ClickFix/右键打开绕过 Gatekeeper。

## 4. 完整诱导与攻击链还原

仿冒站点 `whale-complex-site` 诱导下载 `Launcher.dmg` -> 双击挂载极简磁盘镜像 -> 诱导右键打开/拖入终端执行无签名启动器 -> 在后台拉取并运行 `MacSync` 凭据与钥匙串窃取载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Unsigned-App-Bundle`
- **诱导心理机制**：`generic-launcher-lure`, `gatekeeper-manual-override`
- **对抗逃逸特征**：`compact-zlib-dmg-container`, `unsigned-ad-hoc-bundle`, `staged-web-lure-domain`
- **分层落地判定**：`SG` 标记 <200 KB 极简无签名 DMG 且内含单字母/通用名 `.app` 启动器（如 `www.app`）；`HSDR` 监控从 `/Volumes/*` 挂载卷启动的无公证进程拉起 `osascript`/`curl`；`page-tagger` 识别下载来源页与 DMG 挂载窗口中的右键绕过/拖入终端指引；`3B-Agent` 关联下载源域名、极简 DMG 体量与首启外联行为阻断。
