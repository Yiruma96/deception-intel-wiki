---
title: "Windows 2025-10 Latrodectus 双扩展名武器化 MSI 16401_.txt.msi（SSL.com 时间戳签名 + 仿 SentinelAgentWorker 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "Latrodectus-TxtMSI-SentinelSpoof"
sha256: "328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff"
first_seen: "2025-10-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\328a8fb3ff41093c\328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Signed-MSI-Installer-Abuse", "Windows-EDR-Brand-Impersonation"]
coercion_mechanisms: ["double-extension-txt-msi-document-masquerade", "fake-sentinelone-edr-binary-spoofing"]
evasion_techniques: ["sslcom-rsa-timestamped-code-signing", "txt-msi-double-extension-disguise"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2025-10 Latrodectus 双扩展名武器化 MSI 16401_.txt.msi（SSL.com 时间戳签名 + 仿 SentinelAgentWorker 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff` |
| **归档 SHA-256（MalwareBazaar）** | `328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff` |
| **原始文件名 / 类型** | `16401_.txt.msi` / `msi`（`2,543,616` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `Latrodectus-TxtMSI-SentinelSpoof` |
| **首次捕获日期 / 情报标签** | `2025-10-06` / `Latrodectus, msi, signed` |
| **本地解包实样路径** | [328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/328a8fb3ff41093c/328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\328a8fb3ff41093c\328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.msi`) |
| **本地原始加密归档路径** | [328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\328a8fb3ff41093c3b3352a6b3771e1d3351a04861ee73c7260ecb0e84aa51ff.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2025-10-06 捕获的 2.54 MB **`Latrodectus` 双扩展名签名 MSI `16401_.txt.msi`**。样本将纯文本后缀 `.txt` 拼接在 `.msi` 前方诱导误点，并携带 **`SSL.com-timeStamping-I-RSA-R1`** 代码签名时间戳，内部同样伪装植入 **`SentinelAgentWorker.exe`** 与 **`SentinelAgentCore.dll`**，为该团伙 2025 年 10–11 月连续大规模冒充 SentinelOne 杀软的 EV/商业签名 MSI 行动再添最早起点的链条实证。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `2,543,616` 字节
- **文件头魔数**：`0xd0cf11e0`
- **提取网络指标（已去活）**：`hxxp://cert[.]ssl[.]com/SSL[.]com-timeStamping-I-RSA-R1[.]cer0QU, hxxp://cert[.]ssl[.]com/SSLcom-SubCA-EV-CodeSigning-RSA-4096-R3[.]cer0, hxxp://crls[.]ssl[.]com/SSL[.]com-timeStamping-I-RSA-R1[.]crl0, hxxp://crls[.]ssl[.]com/SSLcom-RootCA-EV-RSA-4096-R2[.]crl0`
- `.txt.msi` 双扩展名 + SSL.com 时间戳 + 假 SentinelOne 组件：`16401_.txt.msi` 内嵌 `SentinelAgentWorker.exe`、`SentinelAgentCore.dll` 与 `SSL.com-timeStamping-I-RSA-R1`。

## 4. 真实诱导与攻击链还原

借数字编号 `.txt.msi` 诱骗双击 -> 凭商业代码签名穿透 SmartScreen -> 释放冒充 SentinelOne 的 `Latrodectus` 驻留主机。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对 `*.txt.msi` 双扩展名且冒充 EDR 文件名静态 100% 判黑；`HSDR` 阻断非官方路径安装假杀软组件。
