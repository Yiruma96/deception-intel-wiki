---
title: "[sample] Android_AetherC2_2026BlackoutVPN_7Perm_f1110340（2026-12-05 AetherC2 7权限零无障碍投放器Ricardo：BadPack+BlackoutVpnService流量黑洞+多语种假Play更新）"
category: 高危权限诱导
platform: Android
family: AetherC2
sha256: f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f1110340ebd515e0\\f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-05"
attack_surface: ["badpack-zip-tampering", "unparsed-dex-layers"]
coercion_mechanisms: ["none-verified-static"]
evasion_techniques: ["badpack-extra-field-tampering", "zip-structure-corruption"]
solvable_layers: ["3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_AetherC2_2026BlackoutVPN_7Perm_f1110340（2026-12-05 AetherC2 7权限零无障碍投放器Ricardo：BadPack+BlackoutVpnService流量黑洞+多语种假Play更新）

> **一句话画像**：与 `4e1e5af3` 同日（**2026-12-05**）捕获的 `AetherC2` 一阶段极简投放器 `Ricardo`（`com.nieicfs.eksuq`，仅 **7 项权限**、**零无障碍服务**、`BadPack=True`、NP 南京证书）：桌面伪装瑞士电商平台，启动后却以英/德/斯洛伐克多语种展示假 Google Play Services 更新进度条，并直接注册 **`BlackoutVpnService`** 建立本地 VPN 流量黑洞阻断安全软件与风控上报。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `AetherC2` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `ricardo.apk` / `2026-12-05` / `14,534,523` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.nieicfs.eksuq` / `Ricardo` / `SDK 33` / `7 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` / `badpack=True` / `keyguard_pin_check, webview_js_interface` |
| 本地解包实体路径 | [f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f1110340ebd515e0/f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f1110340ebd515e0\f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip`) |
| 挂载主事件档案 | [[[事件] ToxicPanda新变种借伪装安装界面诱导开启本地VpnService流量黑洞阻断谷歌安全防护]] |

## 2. 实际攻击手法与静态逆向实证

- **真实在野 `BlackoutVpnService` 类名实证**：与同日 `4e1e5af3` 构成 `AetherC2`“7 权限 VPN 黑洞投放器 -> 44 权限西里尔同形字无障碍远控”双阶段闭环，证实 2026 年底 `VpnService` 已被广泛武器化为安全防护断网黑洞。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_blackout_vpn_security_block, zero_accessibility_7perm_badpack_dropper`
  - 诱导/胁迫机制：`multilingual_fake_google_play_services_update_lure`
  - 规避与对抗特征：`only_7_manifest_permissions_zero_a11y, blackout_vpn_service_traffic_sinkhole, badpack_zip_tampering_plus_nanjing_np_cert`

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
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — Zip 结构损坏导致无权限/字符串/页面证据可提取，SG 静态门控在本样本上无法验证。
- **落盘二进制精确校验**：`SHA-256 = f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f1110340ebd515e0/f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.apk)

**实证复核摘要**：样本仅有元数据与 BadPack 解析异常可实证，属静态不可解析边界样本；零无障碍与黑屏 VPN 等叙事未经实测验证，结论限于元数据层，置信度受限。

**本地磁盘实测证据锚点**：
- SHA-256 实测匹配（f1110340…cd8fc279），文件 14,534,523 字节、PK 头 ZIP，但解析即报 Corrupt extra field 2e2e（size=14439），属 BadPack 式结构篡改
- 除此之外无任何权限、dex、字符串或 URL 实测数据，MD 中的具体行为与权限描述均不可证

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 仅返回 apk_parse_error（Corrupt extra field 2e2e），MD 所载 7 权限、blackout VPN、多语种假 Play 更新等均无实测字段支撑
- 零无障碍标签系基于缺失证据的推定，而非实测确认
<!-- CLAUDE_AUDIT_END -->
