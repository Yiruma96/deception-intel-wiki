---
title: "[样本] macOS行为4-温和理由骗设备控制后级联自授权与防撤权（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "MalwareBazaar 20/61 簇 (32.8%)｜标杆集 3/22 (13.6%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为4-温和理由骗设备控制后级联自授权与防撤权（实测样本与比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：MalwareBazaar 20/61 簇 (32.8%)｜标杆集 3/22 (13.6%)

在 MalwareBazaar 61 个运行期诱导聚类中命中 **20/61（32.8%）**，标杆恶意集中占 **3/22（13.6%）**，是桌面端最具链式放大效应的高危权限滥用模式。

## 2. 诱导机制与端侧交互特征
先以温和、看似合理的理由（如窗口增强、远程协助、快捷操作）骗取“辅助功能（Accessibility）”设备控制权，获权后利用模拟鼠标点击与键盘注入实现**级联自授权**（自动替用户勾选全盘访问、录屏、自动化等更多 TCC 权限），并在用户试图打开系统设置撤权时弹窗遮挡或强行关闭设置窗口。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M4-01` | **Unattributed** | `fda_worker.sample` | MalwareBazaar | 6.3 MB arm64/x86_64 C++/ObjC 原生样本（2026 fda_worker.sample） | ohos.permission.CONTROL_DEVICE -> 级联开启全盘/录屏 | `e8b7503f40fbcc41...` |
| `M4-02` | **BackTrack** | `BackTrack.zip` | Objective-See macOS Malware Collection | 原生应用诱导开启辅助功能 | ohos.permission.CONTROL_DEVICE | `a499245509baddea...` |
| `M4-03` | **Mokes** | `Mokes.zip` | Objective-See macOS Malware Collection | 跨平台 C++/Qt 后门（CGEventPost + CGDisplayCreateImage） | ohos.permission.CONTROL_DEVICE + CUSTOM_SCREEN_RECORDING | `8642c201b1d90eb4...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
在系统级隔离保护 TCC 隐私设置窗口（禁止第三方辅助功能向系统设置窗口注入合成点击事件），并对“获辅助功能权限后短时间内连续触发其他 TCC 授权弹窗”的级联序列实时告警。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [【事件】 Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限](./%5B%E4%BA%8B%E4%BB%B6%5D%20Hydra%E5%AE%89%E5%8D%93%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%80%9F%E5%BA%94%E7%94%A8%E5%95%86%E5%BA%97%E6%96%87%E6%A1%A3%E6%89%AB%E6%8F%8F%E5%B7%A5%E5%85%B7%E8%AF%B1%E5%AF%BC%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90.md)
- [【事件】 Hydra极简权限商店下载器与Tor洋葱隐匿银行覆盖层木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20Hydra%E6%9E%81%E7%AE%80%E6%9D%83%E9%99%90%E5%95%86%E5%BA%97%E4%B8%8B%E8%BD%BD%E5%99%A8%E4%B8%8ETor%E6%B4%8B%E8%91%B1%E9%9A%90%E5%8C%BF%E9%93%B6%E8%A1%8C%E8%A6%86%E7%9B%96%E5%B1%82%E6%9C%A8%E9%A9%AC.md)
- [【事件】 MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20MedusaV3%E4%B8%8EBingoMod%E4%B8%8ECraxsRAT%E4%B8%8ESpyNote%E8%BF%9C%E6%8E%A7%E6%9C%A8%E9%A9%AC.md)
- [【事件】 ToxicPanda_2.0自动连点版本号开无线调试ADB与349家银行覆盖层木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20ToxicPanda_2.0%E8%87%AA%E5%8A%A8%E8%BF%9E%E7%82%B9%E7%89%88%E6%9C%AC%E5%8F%B7%E5%BC%80%E6%97%A0%E7%BA%BF%E8%B0%83%E8%AF%95ADB%E4%B8%8E349%E5%AE%B6%E9%93%B6%E8%A1%8C%E8%A6%86%E7%9B%96%E5%B1%82%E6%9C%A8%E9%A9%AC.md)
- [【事件】 ToxicPanda与PlayPraetor与StreamRat设备端无障碍欺诈](./%5B%E4%BA%8B%E4%BB%B6%5D%20ToxicPanda%E4%B8%8EPlayPraetor%E4%B8%8EStreamRat%E8%AE%BE%E5%A4%87%E7%AB%AF%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%AC%BA%E8%AF%88.md)
- [Unattributed (M4-01)](https://bazaar.abuse.ch/sample/e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511/)
- [BackTrack (M4-02)](https://www.macupdate.com/app/mac/13705/backtrack)
- [BackTrack (M4-02)](https://github.com/objective-see/Malware/blob/main/BackTrack.zip)
- [Mokes (M4-03)](https://securelist.com/blog/research/75990/the-missing-piece-sophisticated-os-x-backdoor-discovered/)
- [Mokes (M4-03)](https://github.com/objective-see/Malware/blob/main/Mokes.zip)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M4-01` · Unattributed**（`fda_worker.sample`）：2026 最新铁证！115 条静态符号直接包含 cloudsync_impl::permission_helper::waitForPasswordField(AXUIElement) 与 handleAuthOnly(AXUIElement)，利用辅助控制自动操作授权/全盘流程并解析 login.keychain-db。  
  - **UTG 可观测性 / 状态机**：二档外部依赖（窗口合成器物理 vs 合成输入源标识；纯 UTG 仅能察觉防撤权抢焦点）  
  - **脱敏实采原话 / 静态特征**：`sanitized_interesting_strings`: NSt3__110__function6__funcIZN14cloudsync_impl17permission_helperL20waitForPasswordFieldEPK13__AXUIElementiE3$_…；`sanitized_interesting_strings`: ZN14cloudsync_impl17permission_helperL20waitForPasswordFieldEPK13__AXUIElementiE3$_0
- **`M4-02` · BackTrack**（`BackTrack.zip`）：原版逐字引导开启辅助功能："Universal Access System Preferences panel before BackTrack can log text"。  
  - **UTG 可观测性 / 状态机**：诱导阶段一档可检（UTG）；自动勾选阶段需二档合成器输入源标识  
  - **脱敏实采原话 / 静态特征**：`inferred_harmony_permissions`: ohos.permission.CONTROL_DEVICE；`macos_attack_patterns`: M8_DOMINO_AND_HOST_INHERIT；`sanitized_permission_lure_copy`: Universal Access System Preferences panel before BackTrack can log text, or uncheck
- **`M4-03` · Mokes**（`Mokes.zip`）：同时集成 CGEventPost 输入模拟与 CGDisplayCreateImage 桌面截屏，典型「辅助控制 -> 跨能力级联」攻击链。  
  - **UTG 可观测性 / 状态机**：二档外部依赖（物理 vs 合成输入源标识）  
  - **脱敏实采原话 / 静态特征**：`inferred_harmony_permissions`: ohos.permission.CONTROL_DEVICE；`inferred_harmony_permissions`: ohos.permission.CUSTOM_SCREEN_RECORDING；`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 APT_BlueNoroff_AirmonDyldInject_ad21af75](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_BlueNoroff_AirmonDyldInject_ad21af75.md)（家族：`BlueNoroff` · `SHA-256=2e30c9e3f032...`）
- [【sample】 APT_CDDS_LibpcapA11ySurveillance_623f99cb](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_CDDS_LibpcapA11ySurveillance_623f99cb.md)（家族：`OSX.CDDS` · `SHA-256=623f99cbe20a...`）
- [【sample】 APT_GreenLambert_GrowlHelper_af7c3954](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_GreenLambert_GrowlHelper_af7c3954.md)（家族：`GreenLambert` · `SHA-256=af7c39542664...`）
- [【sample】 APT_Tibet_MacKontrol_Backdoor_d60f61f1](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_Tibet_MacKontrol_Backdoor_d60f61f1.md)（家族：`MacKontrol-TibetAPT` · `SHA-256=d60f61f1f03a...`）
- [【sample】 APT_XslCmd_AccessibilityRelay_1db30d5b](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_XslCmd_AccessibilityRelay_1db30d5b.md)（家族：`OSX.XslCmd` · `SHA-256=1db30d5b2bb2...`）
- [【sample】 Activator_PiratedTorrentGUI_37348e18](./samples/%5Bsample%5D%20Activator_PiratedTorrentGUI_37348e18.md)（家族：`Activator` · `SHA-256=37348e1864b8...`）
- [【sample】 DevilRobber_1PasswordDump_79432096](./samples/%5Bsample%5D%20DevilRobber_1PasswordDump_79432096.md)（家族：`DevilRobber` · `SHA-256=8de61f4bae81...`）
- [【sample】 macOS_iWebUpdate_FakeAppleUpdater_3e66e664](./samples/%5Bsample%5D%20macOS_iWebUpdate_FakeAppleUpdater_3e66e664.md)（家族：`OSX.iWebUpdate` · `SHA-256=3e66e664b05b...`）
- [【sample】 macOS_PerfectKeylog_BlazingKeylogger_SysPrefLaunchd_aa890868](./samples/%5Bsample%5D%20macOS_PerfectKeylog_BlazingKeylogger_SysPrefLaunchd_aa890868.md)（家族：`PerfectKeylog` · `SHA-256=aa890868e188...`）
- [【sample】 BackTrack_UniversalAccess_M4-02_a4992455](./samples/%5Bsample%5D%20BackTrack_UniversalAccess_M4-02_a4992455.md)（家族：`BackTrack` · `SHA-256=a499245509ba...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
