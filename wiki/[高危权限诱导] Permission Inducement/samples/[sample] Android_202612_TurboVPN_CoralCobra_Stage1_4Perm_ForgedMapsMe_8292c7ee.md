---
title: "Android 2026-12 TurboVPN CoralCobra 一阶段极简 4 权限投放器（零无障碍 + 冒用莫斯科 MAPS.ME 证书实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "TurboVPN-CoralCobra-Stage1"
sha256: 8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8292c7ee91ac5233\\8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案.md"
attack_surface: ["vpn-service-abuse", "package-install-dropper"]
coercion_mechanisms: ["fake-free-vpn-lure", "installer-session-deployment"]
evasion_techniques: ["minimal-zero-a11y-profile", "debug-cert-signing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-12 TurboVPN CoralCobra 一阶段极简 4 权限投放器（零无障碍 + 冒用莫斯科 MAPS.ME 证书实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59` |
| **归档 SHA-256（MalwareBazaar）** | `8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59` |
| **原始文件名 / 类型** | `TurboVPN_CoralCobra_Stage1_Dropper_8292c7ee91ac.apk` / `apk`（`672,596` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `TurboVPN-CoralCobra-Stage1` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `apk, BadPack, banker, CoralCobra, dropper, signed` |
| **本地解包实样路径** | [8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8292c7ee91ac5233/8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8292c7ee91ac5233\8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.apk`) |
| **本地原始加密归档路径** | [8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip`) |
| **挂载父页面** | [[[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 **`TurboVPN`（CoralCobra）两阶段攻击链一阶段投放器**（`pkg=com.lnyxhmys.service.v33850d4e`，`targetSdk=34`，**仅声明 4 项权限、`a11y=0`、`vpn=1`、`launchers=1`**），与第 42 波 Android 16 36 权限 `TurboVPN` 二阶段主体（`d0dd92b2`，同包名前缀 `com.lnyxhmys.*`！）构成完整两阶段原样物证闭环。样本 ARSC 中几乎不含任何诱导文案以逃避静态文本扫描，DEX 仅保留 `package_installer_session` 与 `webview_js_interface`，并伪造俄罗斯莫斯科 **`CN=MAPS.ME, O=MapsMe, L=Moscow, C=RU`（2015–2043）** 签名。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.lnyxhmys.service.v33850d4e` / `TurboVPN`（`targetSdk=34`, `minSdk=21`）
- **权限与关键组件**：总计 **4 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`package_installer_session, webview_js_interface`
- **签名证书主体**：`Common Name: MAPS.ME, Organizational Unit: MapsMe, Organization: MapsMe, Locality: Moscow, State/Province: RU, Country: RU`（SHA-256: `96 D6 28 81 78 B0 1B 86 9B D3 FF BF 95 B3 3B EE DE 23 01 68 DF 88 2A 1D 7A 4B B2 8B 85 34 59 F4`）
- 与第 42 波二阶段实样同包名族闭环：本样本包名 `com.lnyxhmys.service.v33850d4e`（仅 4 权限、`a11y=0`）直接对应第 42 波 Android 16 36 权限二阶段 `com.lnyxhmys.mrndmdj`（`d0dd92b2`）。
- 极致零特征权限伪装：仅申请 4 项基础权限且 `arsc_lures=[]`，专攻以权限阈值与文案关键词为核心的传统静态审查。
- 冒用俄系老牌导航证书字段：`CN=MAPS.ME, OU=MapsMe, O=MapsMe, L=Moscow, C=RU`（签发日期 2015-09-10）。

## 4. 真实诱导与攻击链还原

以极简 4 权限假 `TurboVPN` 绕过应用审查与受限设置拦截 -> 启动后借 WebView 提示组件更新 -> 调用 `PackageInstaller$Session` 释放 36 权限零图标二阶段 `TurboVPN`（`d0dd92b2`）。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 识别假 `TurboVPN` 却持 `MAPS.ME` 签名且内置 `package_installer_session` 的非商店应用；`HSDR` 阻断侧载应用通过 `Session` 二次安装高权隐身包。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 成立：39,300 字节可读 classes.dex，VpnService 绑定与安装会话权限明确，且零无障碍，可静态命中。
- **落盘二进制精确校验**：`SHA-256 = 8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8292c7ee91ac5233/8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.apk)

**实证复核摘要**：672 KB 极简投放器，39 KB 可读 DEX 仅声明 VpnService 与安装会话相关权限且零无障碍，符合两阶段投放链一阶段载体特征；行为深度受极小体积与明文串缺失限制（静态边界：DEX 串级，未见落地载荷）。

**本地磁盘实测证据锚点**：
- 13 个条目、单 classes.dex 仅 39,300 字节、无 SO 与 packer_hits；manifest_permissions 为 BIND_VPN_SERVICE、INTERNET、READ_EXTERNAL_STORAGE、WRITE_EXTERNAL_STORAGE、REQUEST_INSTALL_PACKAGES。
- a11y_and_perm_hits 仅含 REQUEST_INSTALL_PACKAGES，无 BIND_ACCESSIBILITY_SERVICE / AccessibilityService；签名条目为 META-INF/DEBUG.RSA，urls 为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 “极简 4 权限”，实测 manifest_permissions 为 5 项（另含 READ_EXTERNAL_STORAGE 与 WRITE_EXTERNAL_STORAGE）。
- MD 称冒用莫斯科 MAPS.ME 证书，ground_truth 仅见 META-INF/DEBUG.RSA，证书主体未解析，冒用之说不可直接核验。
<!-- CLAUDE_AUDIT_END -->
