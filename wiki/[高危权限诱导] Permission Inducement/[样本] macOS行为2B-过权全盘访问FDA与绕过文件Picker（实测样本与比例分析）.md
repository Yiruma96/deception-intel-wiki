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

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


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
- [【事件】 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS](./%5B%E4%BA%8B%E4%BB%B6%5D%20%E4%BB%BF%E5%86%92DeepSeek%E5%AE%98%E7%BD%91%E8%B0%B7%E6%AD%8C%E5%B9%BF%E5%91%8A%E4%B8%8E%E6%81%B6%E6%84%8FAI%E6%8A%80%E8%83%BD%E5%88%86%E5%8F%91BrowserVenom%E5%8F%8AAMOS.md)
- [【事件】 Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密](../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/%5B%E4%BA%8B%E4%BB%B6%5D%20Atomic_macOS_Stealer_AMOS%E6%90%9C%E7%B4%A2%E5%B9%BF%E5%91%8A%E5%81%87Homebrew%E4%B8%8E%E6%AD%BB%E5%BE%AA%E7%8E%AF%E7%B3%BB%E7%BB%9F%E5%AF%86%E7%A0%81%E6%A1%86%E7%AA%83%E5%AF%86.md)
- [【事件】 Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20Atomic%20macOS%20Stealer%EF%BC%88AMOS%EF%BC%89%E5%81%87%E7%A0%B4%E8%A7%A3%E4%B8%8ETerminal%E7%B2%98%E8%B4%B4%E7%BB%95%E8%BF%87Gatekeeper%E7%AA%83%E5%AF%86.md)
- [【事件】 macOS ClickFix 假磁盘清理与系统工具指南终端命令投递AMOS](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20macOS%20ClickFix%20%E5%81%87%E7%A3%81%E7%9B%98%E6%B8%85%E7%90%86%E4%B8%8E%E7%B3%BB%E7%BB%9F%E5%B7%A5%E5%85%B7%E6%8C%87%E5%8D%97%E7%BB%88%E7%AB%AF%E5%91%BD%E4%BB%A4%E6%8A%95%E9%80%92AMOS.md)
- [【事件】 仿冒DeepSeek与红果短剧涉诈木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20%E4%BB%BF%E5%86%92DeepSeek%E4%B8%8E%E7%BA%A2%E6%9E%9C%E7%9F%AD%E5%89%A7%E6%B6%89%E8%AF%88%E6%9C%A8%E9%A9%AC.md)
- [Unattributed (M2B-01)](https://bazaar.abuse.ch/sample/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6/)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M2B-01` · Unattributed**（`InspectorCleaner.app`）：无脚本纯编译态界面（76 个应用包成员）！原版逐字诱导："Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."  
  - **UTG 可观测性 / 状态机**：一档可稳检（UTG 主界面文案 + BMS 静态权限）  
  - **脱敏实采原话 / 静态特征**：`storyboard_and_nib_resources`: InspectorCleaner.app!/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip!/InspectorCleaner.a…；`storyboard_and_nib_resources`: InspectorCleaner.app!/f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip!/InspectorCleaner.a…；`sanitized_interesting_strings`: Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk acc…

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 APT_GravityRAT_EnigmaMac_70454f17](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_GravityRAT_EnigmaMac_70454f17.md)（家族：`GravityRAT` · `SHA-256=6b2ff7ae79ca...`）
- [【sample】 CrashStealer_FakeCrashReporter_a1966a6d](./samples/%5Bsample%5D%20CrashStealer_FakeCrashReporter_a1966a6d.md)（家族：`CrashStealer` · `SHA-256=a1966a6d6f54...`）
- [【sample】 macOS_ChatZum_SignedBrowserPlugin_458a9ac0](./samples/%5Bsample%5D%20macOS_ChatZum_SignedBrowserPlugin_458a9ac0.md)（家族：`OSX.ChatZum` · `SHA-256=458a9ac08611...`）
- [【sample】 macOS_CoinThief_ExchangeExtStealer_7f32fdca](./samples/%5Bsample%5D%20macOS_CoinThief_ExchangeExtStealer_7f32fdca.md)（家族：`CoinThief` · `SHA-256=7f32fdcaefee...`）
- [【sample】 macOS_FileCoder_EarlyRansomKeyPHP_c9c7c7f1](./samples/%5Bsample%5D%20macOS_FileCoder_EarlyRansomKeyPHP_c9c7c7f1.md)（家族：`OSX.FileCoder` · `SHA-256=c9c7c7f1afa1...`）
- [【sample】 macOS_FullHouse_AdhocMacImplant_081804b4](./samples/%5Bsample%5D%20macOS_FullHouse_AdhocMacImplant_081804b4.md)（家族：`OSX.FullHouse` · `SHA-256=081804b491c7...`）
- [【sample】 macOS_MacSweeper_FakeCleanerPwd_8886e98b](./samples/%5Bsample%5D%20macOS_MacSweeper_FakeCleanerPwd_8886e98b.md)（家族：`MacSweeper` · `SHA-256=8886e98ba9d8...`）
- [【sample】 macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23](./samples/%5Bsample%5D%20macOS_OSAMiner_InstallLOL_RunOnlyApplet_ec3a3a23.md)（家族：`OSAMiner` · `SHA-256=ec3a3a23177e...`）
- [【sample】 macOS_ShadeStager_2026ARM64_7e8003be](./samples/%5Bsample%5D%20macOS_ShadeStager_2026ARM64_7e8003be.md)（家族：`ShadeStager-2026` · `SHA-256=7e8003bee928...`）
- [【sample】 XCSSET_shc_MachO_ba14cfe1](./samples/%5Bsample%5D%20XCSSET_shc_MachO_ba14cfe1.md)（家族：`XCSSET` · `SHA-256=ba14cfe19a51...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
