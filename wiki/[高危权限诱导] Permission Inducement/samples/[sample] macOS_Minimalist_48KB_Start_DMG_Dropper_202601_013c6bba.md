---
title: "macOS Start.dmg（2026-01 极限压缩 48KB 无签名微型 DMG 加载器实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "macOS-DMG-Dropper"
sha256: "013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9"
archive_sha256: "93d66f835da2e8dbd755fcdd439361194bb14556a7d938dc5804b65906921206"
first_seen: "2026-01-16"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\013c6bba039935c1\Start.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip"
attack_surface: ["macOS-DMG-Gatekeeper-Bypass", "macOS-Unsigned-Dropper"]
coercion_mechanisms: ["generic-start-installer-lure", "gatekeeper-manual-override"]
evasion_techniques: ["ultra-minimal-48kb-dmg", "zlib-level1-stream", "unsigned-dropper"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS Start.dmg（2026-01 极限压缩 48KB 无签名微型 DMG 加载器实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9` |
| **原始交付文件名 / 归档** | `Start.dmg` |
| **归属家族 / 赛道** | `macOS-DMG-Dropper` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-01-16`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `49,172` 字节 |
| **本地落盘路径（永久留存）** | [Start.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/013c6bba039935c1/Start.dmg) |
| **本地归档路径** | [013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/013c6bba039935c1fdcd36c00109717d63d0933f54ccd39d4cc4ceec84c7f8a9.zip) |
| **父级事件档案** | [[[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案]] |

## 2. 核心发现摘要

2026-01-16 捕获的极限微型 macOS 镜像 `Start.dmg`（仅 48 KB），与正常商用 macOS 应用动辄数十 MB 的体量形成尖锐反差，内部仅封装极小 `www.app` 外壳，典型用于 SEO 投毒与 ClickFix 后置引导用户在忽略 Gatekeeper 告警后拉取在线二阶段窃密体。

## 3. 逆向与静态结构实证

- 极限体量异常：完整 GPT/UDIF 磁盘镜像仅 49 KB（`magic=78016360` zlib 压缩流），显著低于常规 GUI 应用包体量下限。
- 结构特征：分区表含 Protective MBR 与 Primary GPT Header，卷内检出占位 `www.app` 引用，未包含任何有效 Apple Developer ID 签名。
- 与 Wave 37 `12f1e8ea`（`MacSync Launcher.dmg`，同为 `78016360` + `www.app` 模具）高度同源，证明地下 DMG 打包器在 2026 上半年呈现工业化模板复用。

## 4. 完整诱导与攻击链还原

搜索广告或社工下载 `Start.dmg` -> 挂载卷内视觉指引诱导用户绕过 Gatekeeper 手动允许运行 -> 微型脚本外壳落地或无文件拉取真正远控/窃密载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Unsigned-Dropper`
- **诱导心理机制**：`generic-start-installer-lure`, `gatekeeper-manual-override`
- **对抗逃逸特征**：`ultra-minimal-48kb-dmg`, `zlib-level1-stream`, `unsigned-dropper`
- **分层落地判定**：`SG` 针对 `<150 KB` 无签名 DMG + `www.app` 模板特征赋予高先验风险；`HSDR` 阻断自挂载镜像启动且无公证票据的进程外联拉取脚本；`page-tagger` 捕获挂载窗口指引与系统安全弹窗；`3B-Agent` 综合体量异常、签名缺失与下载来源实施强拦截。
