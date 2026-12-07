---
type: sample-analysis
title: "Android 2025-04 Anubis 土耳其汇率工具 Currency Converter（仅 10 权限零无障碍清单 + DEX 暗藏锁屏 PIN/设备管理重置 + 伪 Google 证书实样）"
track: 高危权限诱导
platform: Android
family: "Anubis-ZeroA11y-Dropper-APK"
sha256: 7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516
sample_date: "2025-04-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ce3d3aa76710a4d/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
attack_surface: ["staged payload download", "financial API registration"]
coercion_mechanisms: ["currency-converter utility lure"]
evasion_techniques: ["minimal 8-permission surface", "brand-named self-signed cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 弱含 SG：以汇率工具幌子＋仅 8 项权限的精简面掩盖投放行为，无 UI 级诱骗证据，SG 依赖清单与金融 API URL。
- **落盘二进制精确校验**：`SHA-256 = 7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ce3d3aa76710a4d/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk)

**实证复核摘要**：该样本以土耳其汇率工具为幌子，清单零无障碍、仅 8 权限，但 DEX 内存在 AccessibilityService 类引用，提示后续动态启用能力；锁屏 PIN/设备管理原语未被静态字段证实，宜改判零无障碍投放器子轨。

**本地磁盘实测证据锚点**：
- 3,900,256 字节、529 条目、单 dex、无 .so、无 packer；清单仅 8 项权限（INTERNET、REQUEST_INSTALL_PACKAGES、RECEIVE_BOOT_COMPLETED 等），无 BIND_ACCESSIBILITY_SERVICE。
- URL 集含 hxxp://api[.]finanscepte[.]com/json/api/index/registerPhone?android=1&app= 与 hxxp://goo[.]gl/naFqQk，证书为 META-INF/GOOGPLAY.RSA。

**自查纠偏记录（较旧版报告修正项）**：
- a11y_and_perm_hits 含 AccessibilityService/AccessibilityNodeInfo 字符串，但清单无 BIND_ACCESSIBILITY_SERVICE，零无障碍仅成立于清单层
- MD 所称锁屏 PIN 与设备管理重置原语未在 ground_truth 字段中出现，无法证实
- GOOGPLAY.RSA 仅为证书文件名暗示伪 Google，证书主体未获验证
<!-- CLAUDE_AUDIT_END -->
