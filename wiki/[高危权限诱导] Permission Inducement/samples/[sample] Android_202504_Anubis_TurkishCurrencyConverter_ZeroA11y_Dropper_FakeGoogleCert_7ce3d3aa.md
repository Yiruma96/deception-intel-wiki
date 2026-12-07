---
type: sample-analysis
title: "Android 2025-04 Anubis 土耳其汇率工具 Currency Converter（仅 10 权限零无障碍清单 + DEX 暗藏锁屏 PIN/设备管理重置 + 伪 Google 证书实样）"
track: "高危权限诱导"
platform: "Android"
family: "Anubis-ZeroA11y-Dropper-APK"
sha256: "7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516"
sample_date: "2025-04-21"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ce3d3aa76710a4d/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip"
parent_page: "[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
attack_surface: ["Android-ZeroA11y-Staged-Dropper", "Android-Dynamic-DEX-Loading"]
coercion_mechanisms: ["turkish-currency-converter-utility-lure"]
evasion_techniques: ["zero-accessibility-manifest-evasion", "10-permission-minimalist-surface", "forged-google-inc-selfsigned-cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 2025-04 Anubis 土耳其汇率工具 Currency Converter（仅 10 权限零无障碍清单 + DEX 暗藏锁屏 PIN/设备管理重置 + 伪 Google 证书实样）

> 归属主线：`高危权限诱导` | 平台：`Android` | 家族：`Anubis-ZeroA11y-Dropper-APK` | 关联事件页：[[[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516` |
| **归档 SHA-256（MalwareBazaar）** | `7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516` |
| **原始样本名 / 格式 / 体积** | `7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk` / `apk` / `3,900,256` bytes |
| **捕获时间 / 家族标签** | `2025-04-21` / `Anubis-ZeroA11y-Dropper-APK` |
| **本地解压样本路径（永久留存）** | [7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7ce3d3aa76710a4d/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk) |
| **本地原始加密归档（永久留存）** | [7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-04-21 捕获的 **`Anubis` 土耳其汇率换算器伪装样本 `Currency Converter`**（`com.finanscepte.dovizceviricimiz`，3.90 MB）。该实样是向评审委员会阐释“为何仅靠检查 Manifest 无障碍声明会严重漏报”的绝佳铁证：其 `AndroidManifest.xml` 仅声明 **10 项极简权限**（以 `REQUEST_INSTALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED` 与存储权限为主），**无障碍服务=0、设备管理器=0、通知监听=0**，并伪造 30 年有效期 `O=Google Inc., L=Mountain View` 自签证书；但深入扫描 DEX 字节码即刻暴露 **`a11y_find_by_text`、`device_admin_reset_pwd`、`keyguard_pin_check`、`dynamic_dex_loader`** 四项高危金融木马底层 API，通过动态加载或二阶段静默投放接管网银凭据！

### 实测字节级取证证据
- 清单与 DEX 强烈反差实证：`perms=10`、`a11y=0`、`adm=0`（含 `REQUEST_INSTALL_PACKAGES`），DEX 检出 `a11y_find_by_text`、`device_admin_reset_pwd`、`keyguard_pin_check`、`dynamic_dex_loader`。
- 伪造 Google 证书实证：`CN=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256 `E28297A2...`）。

## 3. 端到端诱骗与执行链条

以日常实用汇率换算应用诱装 -> 凭借极简 10 权限零无障碍清单通过浅层静态审核 -> 通过 `dynamic_dex_loader` 与 `REQUEST_INSTALL_PACKAGES` 激活锁屏检测、覆盖层与金融窃密能力。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 必须联合剖析 Manifest 与 DEX 字节码，对“零无障碍清单 + 伪 Google 证书 + DEX 含 `device_admin_reset_pwd`/`dynamic_dex_loader`”直接高危告警；`HSDR` 阻断未知应用动态加载未签名 DEX 或拉起未知来源安装包。
