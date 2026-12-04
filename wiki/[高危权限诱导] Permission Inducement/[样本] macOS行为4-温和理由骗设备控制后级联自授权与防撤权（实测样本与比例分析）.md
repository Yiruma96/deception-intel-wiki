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
- [[[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限]]
- [[[事件] Hydra极简权限商店下载器与Tor洋葱隐匿银行覆盖层木马]]
- [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]]
- [[[事件] ToxicPanda_2.0自动连点版本号开无线调试ADB与349家银行覆盖层木马]]
- [[[事件] ToxicPanda与PlayPraetor与StreamRat设备端无障碍欺诈]]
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
