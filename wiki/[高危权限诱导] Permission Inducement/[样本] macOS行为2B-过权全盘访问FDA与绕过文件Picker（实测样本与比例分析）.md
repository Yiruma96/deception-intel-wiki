---
title: "[样本] macOS行为2B-过权全盘访问FDA与绕过文件Picker（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "归属行为2总类：MB 32/61 簇 (52.5%)｜OS 110/156 家族 (70.5%)｜标杆集 1/22 (4.5%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为2B-过权全盘访问FDA与绕过文件Picker（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：归属行为2总类：MB 32/61 簇 (52.5%)｜OS 110/156 家族 (70.5%)｜标杆集 1/22 (4.5%)

全盘访问（FDA）是 macOS 最高危的数据读写权限之一。行为 2 总类在 MalwareBazaar 61 簇中占 **52.5%**、Objective-See 156 家族中占 **70.5%**；标杆集单列 M2B-01 与良性全盘卸载工具 Pearcleaner 构成 1:1 对照。

## 2. 诱导机制与端侧交互特征
代表样本如 `InspectorCleaner.app`（标杆集 M2B-01），伪装为系统清理、磁盘体检或工具应用，借口“扫描垃圾/优化系统”绕过系统最小权限文件选择器（NSOpenPanel / File Picker），诱导用户直接在“隐私与安全性 → 完全磁盘访问权限（Full Disk Access, FDA）”中勾选放行，进而一次性打包窃取 Safari 历史、邮件库、备忘录、iMessage 与浏览器凭证。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M2B-01` | **Unattributed** | `InspectorCleaner.app` | MalwareBazaar | Swift + Main.storyboardc/.nib 编译态主界面 + NSAlert + STPrivilegedTask | ohos.permission.ACCESS_USER_FULL_DISK（manual_settings） | `f2d2f7d133309fe0...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
端侧建立“全盘访问（FDA）强审计红线”：对未公证/低信誉清理工具在冷启动阶段直接深链跳转 FDA 设置页、且缺乏清晰逐项文件选择器的行为强制拦截；结合 35 款良性工具白名单区分合法卸载/备份软件。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [[[事件] 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS]]
- [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]]
- [[[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密]]
- [[[事件] macOS ClickFix 假磁盘清理与系统工具指南终端命令投递AMOS]]
- [[[事件] 仿冒DeepSeek与红果短剧涉诈木马]]
- [Unattributed (M2B-01)](https://bazaar.abuse.ch/sample/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6/)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M2B-01` · Unattributed**（`InspectorCleaner.app`）：无脚本纯编译态界面（76 个应用包成员）！原版逐字诱导："Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."  
  - **UTG 可观测性 / 状态机**：一档可稳检（UTG 主界面文案 + BMS 静态权限）  
  - **脱敏实采原话 / 静态特征**：`storyboard_and_nib_resources`: InspectorCleaner.app!/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip!/InspectorCleaner.a…；`storyboard_and_nib_resources`: InspectorCleaner.app!/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip!/InspectorCleaner.a…；`sanitized_interesting_strings`: Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk acc…
