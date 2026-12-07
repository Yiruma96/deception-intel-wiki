---
title: "Android 2026-12 Veltrix 仿印度交通政务 Mparivahan NextGen（SDK 35 + 零无障碍 VpnService + 内存 DEX 加载实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "Veltrix"
sha256: 6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Android_Spy.VpnHijacker伪装印度国家银行积分兑换应用弹全屏WebView钓鱼并拉起VpnService全局流量窃听案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6c7ef8fcfa14fbfc\\6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip"
attack_surface: ["android_vpn_service_abuse", "android_gov_traffic_lure"]
coercion_mechanisms: ["fake_gov_challan_lure", "fake_update_ready_prompt"]
evasion_techniques: ["zero_accessibility_manifest", "inmemory_dex_classloader"]
solvable_layers: ["SG", "HSDR"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Android_Spy.VpnHijacker伪装印度国家银行积分兑换应用弹全屏WebView钓鱼并拉起VpnService全局流量窃听案.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-12 Veltrix 仿印度交通政务 Mparivahan NextGen（SDK 35 + 零无障碍 VpnService + 内存 DEX 加载实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665` |
| **原始交付文件名 / 归档** | `mParivahan_apkstore67.apk` |
| **归属家族 / 赛道** | `Veltrix` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2026-12-03`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `9,771,521` 字节 |
| **本地落盘路径（永久留存）** | [6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6c7ef8fcfa14fbfc/6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.apk) |
| **本地归档路径** | [6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.zip) |
| **父级事件档案** | [[[事件] Android_Spy.VpnHijacker伪装印度国家银行积分兑换应用弹全屏WebView钓鱼并拉起VpnService全局流量窃听案]] |

## 2. 核心发现摘要

2026-12-03 捕获的印度交通政务仿冒木马 **`Veltrix`**（`Mparivahan NextGen`，随机四段包名 `gxq3.tzoaqf.yncic.oaybk`，适配 Android 15 `targetSdk=35`）。该样本彻底放弃高噪音的无障碍与设备管理员声明（`a11y=0`, `admin=0`），仅保留 14 项权限与 **`VpnService`**，并通过 **`InMemoryDexClassLoader`** 在运行时无文件动态解密核心载荷，签发证书为高频跨家族复用的南京 `CN=np` 工具链证书。

## 3. 逆向与静态结构实证

- 规避 Android 15 受限设置：面向 `SDK 35` 仅声明 14 项权限、`a11y=0`，避开 Android 13–15 对侧载应用开启无障碍的 Restricted Settings 拦截，转而诱导批准系统 **`VpnService`** 弹窗接管整机网络流量。
- 内存无文件二阶段加载：DEX 静态命中 `inmemory_dex_loader` 与 `dynamic_dex_loader`，外壳 ARSC 仅暴露极简伪装键（`Mparivahan NextGen`、`Your app is up to date`、`Settings`、`Retry`），隐藏真实恶意逻辑。
- 黑产工具链签名同源：签名证书为 `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（NP Manager 默认签名，与 Wave 30–38 中 `Coper`、`Hydra`、`BankBot`、`Wedding Invitation` 等跨国多家族共用），实证印度交管钓鱼团伙广泛采用 NP Manager 二次加壳。

## 4. 完整诱导与攻击链还原

以印度电子交通罚单（eChallan / mParivahan）短信诱骗侧载 `Mparivahan NextGen` -> 启动弹出“Your app is up to date”与 `Settings` 引导批准 `VpnService` -> 内存解密二阶段 DEX 建立代理隧道并窃取支付/短信凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-VpnService-MITM`, `Android-InMemory-DEX-Loader`, `Android-Gov-Traffic-Lure`
- **诱导心理机制**：`india-mparivahan-echallan-lure`, `fake-update-ready-prompt`
- **对抗逃逸特征**：`zero-a11y-sdk35-minimal-manifest`, `inmemory-dex-classloader`, `nanjing-cn-np-reused-cert`, `randomized-4segment-pkg`
- **分层落地判定**：`SG` 针对政务交通品牌词 + 随机无意义包名 + `CN=np` 加壳证书 + `VpnService` + `InMemoryDexClassLoader` 组合实现静态直判；`HSDR` 在侧载非 VPN 应用首次拉起 `VpnService` 授权且同时发生内存 DEX 加载时高危拦截；`page-tagger` 识别仿 mParivahan 交管界面；`3B-Agent` 弥补零无障碍样本的传统规则盲区。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 含 SG：15 项权限组合与两份 HTML 伪装安装页可被静态规则命中，但内存 DEX 加载载荷不可静态校验。
- **落盘二进制精确校验**：`SHA-256 = 6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6c7ef8fcfa14fbfc/6c7ef8fcfa14fbfc1c854b365445ea224b62bb383d7f025a8253c45eb012a665.apk)

**实证复核摘要**：字节级核验支持其为 Veltrix 模板零无障碍投放器：VPN 服务与侧载权限齐备、双 HTML 伪装安装页在位；dex 仅 14,900 字节，实质行为经内存 DEX 加载，静态边界止于清单与 UI 资产层。

**本地磁盘实测证据锚点**：
- manifest_permissions 实测 15 项，含 BIND_VPN_SERVICE、REQUEST_INSTALL_PACKAGES、PACKAGE_USAGE_STATS，a11y_and_perm_hits 无 AccessibilityService 项。
- APK 内含 assets/main_ui.html 与 assets/installer_ui.html，与 MD 所述仿 Mparivahan NextGen 安装界面一致；urls 为空，无静态可见 C2。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将本样 parent_event 挂到'国家银行积分兑换'事件，与 idx=0/1 的 ToxicPanda 安装界面事件不一致，事件归属需复核
<!-- CLAUDE_AUDIT_END -->
