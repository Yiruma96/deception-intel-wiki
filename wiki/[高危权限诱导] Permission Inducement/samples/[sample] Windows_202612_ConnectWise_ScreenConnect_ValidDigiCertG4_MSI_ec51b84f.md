---
title: "Windows 2026-12 ConnectWise ScreenConnect 合法 DigiCert G4 签名商业 RMM 武器化 MSI（硬编码攻击者中继实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "ConnectWise-ScreenConnect-Abuse"
sha256: "ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec51b84f7c426e36\ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip"
parent_page: "[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-Valid-Vendor-Signed-MSI"]
coercion_mechanisms: ["it-helpdesk-remote-support-pretext", "legitimate-signed-installer-trust-exploitation"]
evasion_techniques: ["authentic-connectwise-digicert-g4-signature", "cloud-hosted-attacker-screenconnect-relay", "living-off-trusted-rmm-binary"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 ConnectWise ScreenConnect 合法 DigiCert G4 签名商业 RMM 武器化 MSI（硬编码攻击者中继实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9` |
| **归档 SHA-256（MalwareBazaar）** | `ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9` |
| **原始文件名 / 类型** | `ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi` / `msi`（`10,260,480` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `ConnectWise-ScreenConnect-Abuse` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `ConnectWise, msi, rmm-abuse, ScreenConnect, signed` |
| **本地解包实样路径** | [ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ec51b84f7c426e36/ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec51b84f7c426e36\ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.msi`) |
| **本地原始加密归档路径** | [ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ec51b84f7c426e3635252f3b936274eebd5e21914f0cea6a81800e9a5bc4c3a9.zip`) |
| **挂载父页面** | [[[APT] Scattered Spider (Octo Tempest UNC3944) IT服务台语音重置MFA与RMM勒索]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 10.26 MB **完全真实正版签名的 `ConnectWise ScreenConnect` 商业远控 MSI**（由 **`ConnectWise, LLC`** 经 **`DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`** 合法签发，签名链 100% 有效）。样本在 MSI 属性表中直接硬编码攻击者租用的云端控制中继 **`?e=Access&h=instance-izabov-relay[.]screenconnect[.]com`**（Client 实例 ID `b8d078cf2308a90e`），一经诱导安装即以系统服务持久回连攻击者，完全绕过所有传统签名白名单与杀软静态查杀。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `10,260,480` 字节
- 100% 合法商业签名免杀：完整内嵌 `ConnectWise, LLC` 与 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` 证书链，静态二进制特征与正常企业 IT 客户端完全一致。
- 硬编码攻击者受控中继：`ScreenConnect Client (b8d078cf2308a90e)` 属性直指 `instance-izabov-relay[.]screenconnect[.]com` 与 `?e=Access`（无人值守持久控制模式而非一次性协助）。

## 4. 真实诱导与攻击链还原

冒充 IT 支持/财务回执/税务专员诱导目标下载运行合法签名的 ScreenConnect MSI -> Windows SmartScreen 与签名白名单全部放行 -> 自动注册 `ScreenConnect Client` 后台服务并回连 `instance-izabov-relay[.]screenconnect[.]com` 接管整机。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：此样本强力向评审委员会证明仅靠签名白名单必然失效：必须在 `HSDR` 与 `3B-Agent` 层核验“当前安装 RMM 的来源上下文（邮件/浏览器陌生下载 vs 企业 MDM）+ 目标 `relay` 实例域名是否属于企业白名单 + 是否启用 `?e=Access` 无人值守模式”，在双击安装瞬间高危告警拦截。
