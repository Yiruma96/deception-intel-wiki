---
title: "Windows 2026-11 PureLogsStealer 3.79 MB secured_stub.ps1（跨家族复用 PS Secure Loader v2 加壳引擎铁证）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "PureLogsStealer-PSSecureLoaderV2"
sha256: "5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219"
first_seen: "2026-11-25"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5911fd63541c3032\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip"
parent_page: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
attack_surface: ["Windows-PowerShell-Encrypted-Loader", "Windows-Browser-Credential-Theft"]
coercion_mechanisms: ["script-loader-stub-execution"]
evasion_techniques: ["379mb-herestring-encrypted-payload", "cross-family-ps-secure-loader-v2-crypter", "invoke-expression-memory-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 PureLogsStealer 3.79 MB secured_stub.ps1（跨家族复用 PS Secure Loader v2 加壳引擎铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219` |
| **归档 SHA-256（MalwareBazaar）** | `5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219` |
| **原始文件名 / 类型** | `secured_stub.ps1` / `ps1`（`3,798,663` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-PSSecureLoaderV2` |
| **首次捕获日期 / 情报标签** | `2026-11-25` / `ps1, PureLogsStealer` |
| **本地解包实样路径** | [5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5911fd63541c3032/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5911fd63541c3032\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1`) |
| **本地原始加密归档路径** | [5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-11-25 实时捕获的 3.79 MB **`PureLogsStealer` PowerShell 加载器 `secured_stub.ps1`**。样本顶部横幅 **`# PS Secure Loader - Advanced Decryption Engine v2`** 与尾部的 `Invoke-Expression $decryptedScript` / `Verify the embedded key, IV, and payload integrity.` 与第 42 波 **`AveMariaRAT`（`3e1a9d84`）** 一字不差！继“塞尔维亚数学花体 JS CaaS（`Remcos`/`VIPKeylogger`/`XWorm` 三大家族复用）”之后，本样本再次提供了 **PowerShell 商业加壳引擎横跨 `AveMariaRAT` 与 `PureLogsStealer` 两大不同家族的铁证**。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `3,798,663` 字节
- **文件头魔数**：`0x0d0a233d`
- 跨家族 PowerShell Crypter 同源实证：`# PS Secure Loader - Advanced Decryption Engine v2` + `$encryptedPayload = @' ... '@`（3,798,663 字节）+ `Invoke-Expression $decryptedScript`。

## 4. 真实诱导与攻击链还原

由钓鱼脚本/LNK/ClickFix 拉起 3.79 MB `secured_stub.ps1` -> 解密巨型 AES Here-String 并在内存中 `Invoke-Expression` -> 部署 `PureLogsStealer` 席卷浏览器、钱包与邮件凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 一条规则覆盖 `# PS Secure Loader` / MB 级 Here-String 解密传入 `Invoke-Expression`，同步通杀 `AveMariaRAT` 与 `PureLogsStealer` 等多家族下游载荷；`HSDR` 阻断内存解密窃密。
