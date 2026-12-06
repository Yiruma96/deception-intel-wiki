---
title: "macOS AmosStealer installer.dmg（2.66MB 滥用 gofile[.]io 外链加载伪装背景图实样）"
type: sample_analysis
track: "密码框诱导"
platform: "macOS"
family: "AmosStealer"
sha256: "5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7"
archive_sha256: "3c479f1612beed5ac8653926fb44bff76740bfd23f3726d9e7b1c5ba96469866"
first_seen: "2024-04-26"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5e4346270c59a09c\installer.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip"
attack_surface: ["macOS-DMG-Gatekeeper-Bypass", "macOS-Cloud-Storage-Abuse"]
coercion_mechanisms: ["fake-installer-visual-coaching", "cloud-hosted-lure-assets"]
evasion_techniques: ["gofile-io-asset-hosting", "2.6mb-dmg-packing", "hfs-zlib-compression"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS AmosStealer installer.dmg（2.66MB 滥用 gofile[.]io 外链加载伪装背景图实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7` |
| **原始交付文件名 / 归档** | `installer.dmg` |
| **归属家族 / 赛道** | `AmosStealer` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2024-04-26`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `2,727,934` 字节 |
| **本地落盘路径（永久留存）** | [installer.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5e4346270c59a09c/installer.dmg) |
| **本地归档路径** | [5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/5e4346270c59a09c95102d526099d20d7ee75f352c85d5511b0aec1c7d68abd7.zip) |
| **父级事件档案** | [[[事件] Google赞助商广告伪装Loom录屏工具官网投递AMOS变种弹窗窃取macOS钥匙串]] |

## 2. 核心发现摘要

2024-04-26 捕获的 `AmosStealer` 2.66 MB `installer.dmg`（`5e434627`），经块级解压（993 KB）在卷内提取出直接指向免费网盘的外部资产链接 **`hxxps://store15[.]gofile[.]io/download/af7e4757-06db-4dac-a1cf-48eeff30cb9f/backm[.]png`** 以及 `Chrome`、`.1.dylib`、`www.app` 痕迹，揭示 MaaS 打包流水线通过第三方网盘动态托管诱导背景图的工程化特征。

## 3. 逆向与静态结构实证

- 云存储诱饵托管：解压流显式包含 `hxxps://store15[.]gofile[.]io/.../backm[.]png`，反映出构建脚本在制作 DMG 窗口诱导指引图时直接从 `gofile[.]io` 拉取或引用背景素材，留下极高辨识度的黑产供应链指纹。
- 标准 AMOS 骨架：包含 `.1.dylib`、`com.apple.app`、`www.app` 与 `Chrome` 凭据目录目标，无 Apple 开发者证书。
- 2.66 MB 中等体量：位于迷你加载器（48–125 KB）与重型运行时包（15–68 MB）之间，主要包含双架构窃密体与高分引导图。

## 4. 完整诱导与攻击链还原

通过搜索广告诱导下载 `installer.dmg` -> 挂载卷展示定制安装指引图引导绕过 Gatekeeper -> 启动无签名窃密体采集 Chrome 凭据与系统钥匙串。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Cloud-Storage-Abuse`
- **诱导心理机制**：`fake-installer-visual-coaching`, `cloud-hosted-lure-assets`
- **对抗逃逸特征**：`gofile-io-asset-hosting`, `2.6mb-dmg-packing`, `hfs-zlib-compression`
- **分层落地判定**：`SG` 针对 DMG 解压内容中出现 `gofile.io` 等高风险匿名网盘下载链与 `.1.dylib`/`www.app` 模板组合直接预警；`HSDR` 与 `page-tagger` 在挂载执行阶段阻断伪系统密码弹窗与浏览器凭据库读取。
