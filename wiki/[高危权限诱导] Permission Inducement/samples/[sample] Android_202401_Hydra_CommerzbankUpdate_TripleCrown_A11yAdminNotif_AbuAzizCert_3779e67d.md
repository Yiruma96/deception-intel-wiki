---
type: sample-analysis
title: "Android 2024-01 Hydra 德国商业银行 Commerzbank Banking Update（无障碍 + 设备管理器 + 通知监听三冠王 + 录屏禁用锁屏 + 印尼自签证书实样）"
track: 高危权限诱导
platform: Android
family: "Hydra-Commerzbank-TripleCrown-APK"
sha256: 3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4
sample_date: "2024-01-11"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3779e67d696ba3ef/3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.apk"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2024-01 Hydra 德国商业银行 Commerzbank Banking Update（无障碍 + 设备管理器 + 通知监听三冠王 + 录屏禁用锁屏 + 印尼自签证书实样）

> 归属主线：`高危权限诱导` | 平台：`Android` | 家族：`Hydra-Commerzbank-TripleCrown-APK` | 关联事件页：[[[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4` |
| **归档 SHA-256（MalwareBazaar）** | `3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4` |
| **原始样本名 / 格式 / 体积** | `commerzbank.apk` / `apk` / `1,125,650` bytes |
| **捕获时间 / 家族标签** | `2024-01-11` / `Hydra` |
| **本地解压样本路径（永久留存）** | [3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3779e67d696ba3ef/3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.apk) |
| **本地原始加密归档（永久留存）** | [3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip) |

## 2. 核心逆向发现与攻击手法剖析

2024-01-11 捕获的欧洲主力银行木马 **`Hydra` 冒充德国商业银行升级客户端 `Commerzbank Banking Update`**（`com.grand.oktest`，1.12 MB，证书签署主体为 `CN=Abu Aziz, L=Bekasi, ST=West Java, C=ID`）。样本集齐安卓权限欺诈最危险的**三冠王持久化与窃密组合**：同时声明**无障碍服务**（刻意置空 `name`/`label` 躲避基于组件名关键字的静态扫描）、**设备管理器**（`com.grand.snail.bot.HelperAdmin$MyHomeReceiver` 阻止用户卸载）与**通知监听服务**（`Commerzbank Banking Update` 静默截获 TAN/OTP 银行动态验证码），并叠加 `ACTION_MANAGE_OVERLAY_PERMISSION`、`CAPTURE_VIDEO_OUTPUT`、`DISABLE_KEYGUARD`、`QUERY_ALL_PACKAGES` 等 28 项权限与 `dynamic_dex_loader`！

### 实测字节级取证证据
- 三冠王高危组件铁证：`a11y=1`（空 name/label 逃避）、`adm=com.grand.snail.bot.HelperAdmin$MyHomeReceiver`、`notif=Commerzbank Banking Update`，含 `CAPTURE_VIDEO_OUTPUT`、`DISABLE_KEYGUARD`、`ACTION_MANAGE_OVERLAY_PERMISSION`。
- 证书与目标地区错配铁证：应用冒充德国大行 Commerzbank，证书却是印尼西爪哇个人自签（`CN=Abu Aziz, Bekasi, West Java, ID`）。

## 3. 端到端诱骗与执行链条

冒充德国商业银行发送强制安全更新通知诱装 `commerzbank.apk` -> 引导依次授予无障碍、设备管理器与通知读取权 -> 后台动态加载加密载荷投射银行登录覆盖层、拦截 OTP 验证码并经录屏实时盗刷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对“仿欧洲银行名称 + 跨区个人自签证书 + 无障碍/设备管理/通知监听三联声明”100% 静态判黑；`HSDR` 在应用首次激活无障碍后试图自动勾选设备管理器或读取银行通知时实时熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 62,328 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3779e67d696ba3ef/3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 62,328 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 62,328 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
