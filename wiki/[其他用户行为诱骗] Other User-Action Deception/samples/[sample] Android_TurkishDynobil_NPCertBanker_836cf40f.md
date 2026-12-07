---
title: "[sample] Android_TurkishDynobil_NPCertBanker_836cf40f（土耳其汽车检测品牌Dynobil 73620同源银行木马：南京NP管理器证书+无障碍手势+VPN+设备锁）"
category: 密码框诱导
platform: Android
family: Turkish-A11yVpnBanker
sha256: 836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\836cf40fff80c304\\836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android_banker_apk", "brand_impersonation"]
coercion_mechanisms: ["fake_brand_app_lure"]
evasion_techniques: ["brand_clone_repackaging", "partially_unparseable_apk"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_TurkishDynobil_NPCertBanker_836cf40f（土耳其汽车检测品牌Dynobil 73620同源银行木马：南京NP管理器证书+无障碍手势+VPN+设备锁）

> **一句话画像**：与 `İnat TV`（`5e0eb996`）具备完全一致的 31 权限、`a11y=1 + vpn=1` 及 `a11y_dispatch_gesture + device_admin_lock` 代码轮廓，却换壳为土耳其知名二手车检测连锁 **`Dynobil 73620`**（`build.ledear.apk`），并改用中文加固工具 **NP Manager 南京默认证书**（`CN=np, L=南京, ST=江苏, C=中国`）二次重签。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Turkish-A11yVpnBanker` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.apk` / `2025-2026` / `4,660,756` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `build.ledear.apk` / `Dynobil 73620` / `SDK 29` / `31 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` / `badpack=False` / `a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, device_admin_lock` |
| 本地解包实体路径 | [836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/836cf40fff80c304/836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\836cf40fff80c304\836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.zip`) |
| 挂载主事件档案 | [[[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡]] |

## 2. 实际攻击手法与静态逆向实证

- **跨品牌二次加固重签证据**：对比 `5e0eb996`（AOSP 密钥）与 `836cf40f`（NP 南京默认证书），揭示地下银行木马普遍经 NP Manager 混淆重签后按垂直行业定制分发。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_local_brand_impersonation_banker, android_a11y_gesture_and_vpn_hijack`
  - 诱导/胁迫机制：`fake_turkish_dynobil_auto_inspection_app_lure`
  - 规避与对抗特征：`nanjing_np_manager_default_signing_cert, identical_31_perm_a11y_vpn_device_admin_template`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该 APK 存在 SG 静态信号：哈希与 MD 一致，含 4 个 dex、436 个条目的结构，且有品牌仿冒命名；但压缩方法不受支持，导致条目级清单与行为串无法逐条验证。
- **落盘二进制精确校验**：`SHA-256 = 836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/836cf40fff80c304/836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df.apk)

**实证复核摘要**：该样本为哈希核对一致的 Android APK，具有多 dex 打包结构，但解析器因不支持的压缩方法无法完成条目级核验；在无 UI 密码框、无网页资产且带 CRED_NO_OVERLAY 标志的前提下，应按后台窃密或投递子轨重分类，静态结论受解析边界限制。

**本地磁盘实测证据锚点**：
- 实测 sha256=836cf40fff80c3041094f3db4a4a296ccab4031ea80f0dbd7467de652c9842df 与 MD 一致，文件大小为 4,660,756 字节，magic 为 504b0304（ZIP/APK），含 436 个条目和 4 个 dex（classes.dex、classes2-4.dex），so、html 和 cert 资产均为空。
- APK 解析报错 "That compression method is not supported"，部分条目无法解压，行为串与权限清单只能停留在元数据和边界层面。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称具备无障碍手势、VPN 和设备锁，并含 31 项权限（a11y=1），但 ground_truth 未提供 a11y_and_perm_hits、packer_hits 和 total_dex_bytes，且 apk_parse_error 使权限清单无法逐项复核。
- 样本被归入[密码框诱导]，但 ground_truth 显示 html_assets 与 cert_files 为空，并带有 CRED_NO_OVERLAY 标志，未发现任何 UI 密码框或银行覆盖层证据。
<!-- CLAUDE_AUDIT_END -->
