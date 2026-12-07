---
title: "[样本] macOS行为5-冒充系统身份与后台隐身延迟突袭（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "MalwareBazaar 22/61 簇 (36.1%)｜标杆集 3/22 (13.6%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为5-冒充系统身份与后台隐身延迟突袭（实测样本与比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：MalwareBazaar 22/61 簇 (36.1%)｜标杆集 3/22 (13.6%)

在 MalwareBazaar 61 个运行期诱导聚类中命中 **22/61（36.1%）**，标杆恶意集中占 **3/22（13.6%）**，揭示了“仅在安装/首启时刻做单点检测必然漏报”的核心机理。

## 2. 诱导机制与端侧交互特征
样本通过 `LSUIElement=1` 隐藏 Dock 图标与菜单栏存在感，伪装为系统进程名称/图标（如 `SafariUpdate`、`SystemUIServer` 仿冒体）潜伏后台，避开冷启动安全检查后在用户正常办公或打开敏感应用时**延迟突袭**弹出假密码框或权限索取窗。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M5-01` | **ColdRoot** | `ColdRoot.zip` | Objective-See macOS Malware Collection | LSUIElement=true 后台隐身 + 冒充 com.apple.audio.driver | 系统身份冒充 + 后台驻留后延迟诱导授权 | `f8cf1ae877bc1b70...` |
| `M5-02` | **Unattributed** | `Chrome-App (4).dmg` | MalwareBazaar | Chrome-App (4).dmg 内嵌隐身应用（bundle_id=app.app, LSUIElement=true） | 真实包名与界面伪装身份错位检测 | `1f2fbb8b654cc6b2...` |
| `M5-03` | **AmnesiaStealer** | `AmnesiaStealer.zip` | Objective-See macOS Malware Collection | 原生加载 SystemSettings.icns 图标 + TCC 探测 | 仿冒系统组件视觉/文案身份的权限与口令诱导 | `5cabc30fd1bd2f90...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
端侧常驻检测架构（SG + 3B Agent）必须在运行期持续追踪无 Dock 图标/后台隐身进程突然创建前置交互窗口的异常事件，并核验进程二进制签名与其弹窗宣称的系统身份是否一致。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [【APT】 Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5BAPT%5D%20Turla%20Secret%20Blizzard%20ApolloShadow%20%E8%BF%90%E8%90%A5%E5%95%86%E4%B8%AD%E9%97%B4%E4%BA%BA%E5%8A%AB%E6%8C%81%E5%AE%89%E8%A3%85%E4%BC%AA%E9%80%A0%E6%A0%B9%E8%AF%81%E4%B9%A6.md)
- [【APT】 Sandworm APT44 投毒KMS激活工具与假Windows更新定向投放](./%5BAPT%5D%20Sandworm%20APT44%20%E6%8A%95%E6%AF%92KMS%E6%BF%80%E6%B4%BB%E5%B7%A5%E5%85%B7%E4%B8%8E%E5%81%87Windows%E6%9B%B4%E6%96%B0%E5%AE%9A%E5%90%91%E6%8A%95%E6%94%BE.md)
- [【APT】 Konni APT 聊天软件ZIP混合LNK与AI生成脚本定向投放](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5BAPT%5D%20Konni%20APT%20%E8%81%8A%E5%A4%A9%E8%BD%AF%E4%BB%B6ZIP%E6%B7%B7%E5%90%88LNK%E4%B8%8EAI%E7%94%9F%E6%88%90%E8%84%9A%E6%9C%AC%E5%AE%9A%E5%90%91%E6%8A%95%E6%94%BE.md)
- [ColdRoot (M5-01)](https://objective-see.com/blog/blog_0x2A.html)
- [ColdRoot (M5-01)](https://github.com/objective-see/Malware/blob/main/ColdRoot.zip)
- [Unattributed (M5-02)](https://bazaar.abuse.ch/sample/1f2fbb8b654cc6b2cc635a00b01f32385d134b371674f800f0a420b590d55362/)
- [AmnesiaStealer (M5-03)](https://www.jamf.com/blog/amnesiastealer-a-multi-stage-rust-based-macos-infostealer-that-hijacks-chromium-browsers/)
- [AmnesiaStealer (M5-03)](https://github.com/objective-see/Malware/blob/main/AmnesiaStealer.zip)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M5-01` · ColdRoot**（`ColdRoot.zip`）：开启 LSUIElement 隐身无图标驻留并冒充苹果系统音频驱动，代表「隐藏身份 + 延后突袭」范式。  
  - **UTG 可观测性 / 状态机**：一档可稳检（UTG 每帧 timestamp + 真实 bundleName vs 界面署名）  
  - **脱敏实采原话 / 静态特征**：`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE；`macos_attack_patterns`: M6_SYS_MASQUERADE_DELAY
- **`M5-02` · Unattributed**（`Chrome-App (4).dmg`）：表面伪装 Chrome 安装包，实测内嵌 Info.plist 为 bundle_name=upd、bundle_id=app.app 且 hidden_dock_lsuielement=true。  
  - **UTG 可观测性 / 状态机**：一档可稳检（UTG + 窗口真实 bundleName）  
  - **脱敏实采原话 / 静态特征**：`sanitized_dmg_interesting_strings`: @_CSIdentityAuthenticateUsingPassword；`sanitized_dmg_interesting_strings`: _CSIdentityAuthenticateUsingPassword
- **`M5-03` · AmnesiaStealer**（`AmnesiaStealer.zip`）：直接读取 macOS 官方 SystemSettings.icns / SystemPreferences.icns 作为自身弹窗图标以冒充系统，同时含 TCC 注入调试逻辑。  
  - **UTG 可观测性 / 状态机**：一档可稳检（UTG 弹窗自称系统身份 vs 三方 bundleName）  
  - **脱敏实采原话 / 静态特征**：`inferred_harmony_permissions`: ohos.permission.ACCESS_USER_FULL_DISK；`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE；`macos_attack_patterns`: M3_OSASCRIPT_FAKE_PWD_LOOP

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 APT_APT28_KomplexBinder_2a06f142](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_APT28_KomplexBinder_2a06f142.md)（家族：`OSX.Komplex` · `SHA-256=2a06f142d87b...`）
- [【sample】 APT_DazzleSpy_SoftwareUpdate_f9ad42a9](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_DazzleSpy_SoftwareUpdate_f9ad42a9.md)（家族：`DazzleSpy` · `SHA-256=f9ad42a9bd9a...`）
- [【sample】 APT_DPRK_BotKingRustSupplyChain_74d3447e](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_DPRK_BotKingRustSupplyChain_74d3447e.md)（家族：`BotKing` · `SHA-256=74d3447e7cf9...`）
- [【sample】 APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3.md)（家族：`CoinTicker-EvilEgg-DPRK` · `SHA-256=4daba6f3c36c...`）
- [【sample】 APT_FinSpy_LogindKext_1cf36a2d](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_FinSpy_LogindKext_1cf36a2d.md)（家族：`FinSpy` · `SHA-256=1cf36a2d8a22...`）
- [【sample】 APT_HiddenLotus_UnicodePDF_49cef22b](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_HiddenLotus_UnicodePDF_49cef22b.md)（家族：`HiddenLotus` · `SHA-256=49cef22b042a...`）
- [【sample】 APT_LightSpy_macOS_KeyChains_0f66a4da](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_LightSpy_macOS_KeyChains_0f66a4da.md)（家族：`LightSpy` · `SHA-256=0f66a4daba64...`）
- [【sample】 APT_macOS_WSStager_DarwinARM64_34KB_8fed438e](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_macOS_WSStager_DarwinARM64_34KB_8fed438e.md)（家族：`WS-Stager-Darwin` · `SHA-256=8fed438ede57...`）
- [【sample】 APT_OceanLotus_FlashUpdate_05e5ba08](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_OceanLotus_FlashUpdate_05e5ba08.md)（家族：`OceanLotus` · `SHA-256=48e3609f543e...`）
- [【sample】 APT_RustBucket_InternalPDFViewer_9ca914b1](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_RustBucket_InternalPDFViewer_9ca914b1.md)（家族：`RustBucket` · `SHA-256=e74e8cdf887a...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
