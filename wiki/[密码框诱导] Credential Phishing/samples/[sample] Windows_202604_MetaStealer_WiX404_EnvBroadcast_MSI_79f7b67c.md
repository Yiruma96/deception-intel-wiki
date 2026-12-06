---
title: "Windows 2026-04 MetaStealer WiX 4.0.4 安装包 inst24.msi（WixBroadcastEnvironmentChange 环境篡改实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "MetaStealer-WiX4-MSI"
sha256: "79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b"
first_seen: "2026-04-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\79f7b67ce8b39070\79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-MSI-WiX4-Stealer", "Windows-Browser-Crypto-Stealer"]
coercion_mechanisms: ["generic-installer-inst24-msi-execution"]
evasion_techniques: ["wix-toolset-v404-standard-ca-blending", "environment-broadcast-persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-04 MetaStealer WiX 4.0.4 安装包 inst24.msi（WixBroadcastEnvironmentChange 环境篡改实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b` |
| **归档 SHA-256（MalwareBazaar）** | `79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b` |
| **原始文件名 / 类型** | `inst24.msi` / `msi`（`1,552,384` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MetaStealer-WiX4-MSI` |
| **首次捕获日期 / 情报标签** | `2026-04-24` / `metastealer, msi` |
| **本地解包实样路径** | [79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/79f7b67ce8b39070/79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\79f7b67ce8b39070\79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.msi`) |
| **本地原始加密归档路径** | [79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\79f7b67ce8b39070f3e1c2b90fce0ce84134782a7dedcccc1edac197ee9e089b.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-04-24 捕获的 **`MetaStealer` WiX Toolset 4.0.4.0 打包实样 `inst24.msi`**。连同本库已收录的 `MetaStealer` OneNote 内嵌假 Chrome MSI（第 41 波 `1ad3662b`）与 IT 面试指南双动作 LNK（第 43 波 `c0b2ad27`），完整勾勒出 `MetaStealer` 横跨 OneNote / LNK / WiX v4 MSI 的多载体窃密分发谱系，样本集成 `WixBroadcastSettingChange` 与 `WixBroadcastEnvironmentChange` 系统环境变更组件以混入正常商业软件行为特征。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `1,552,384` 字节
- **提取网络指标（已去活）**：`hxxps://wixtoolset[.]org/`
- 标准 WiX 4.0.4 构建指纹：`WiX Toolset (4.0.4.0)` + `WixBroadcastSettingChange` + `WixBroadcastEnvironmentChange` + `WixCheckRebootRequired`。

## 4. 真实诱导与攻击链还原

由假软件下载站或钓鱼邮件投递 `inst24.msi` -> 借标准 WiX 4 安装流程释放 `MetaStealer` -> 搜刮浏览器保存密码、Session Cookie 与加密钱包外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 校验未签名通用命名 `inst24.msi` 内部载荷；`HSDR` 在 `msiexec.exe` 落地未签名程序并遍历 Chromium/Firefox 凭据目录时实时阻断。
