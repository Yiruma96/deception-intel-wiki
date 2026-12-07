---
title: "[样本] macOS白2至白4-高危工具合规索权与防误报良性对照（35款全集比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "35 开源正版对照 + 8 标杆白样本（白2/白3/白4占6/8=75%）"
share_summary: "覆盖录屏/全盘FDA/输入监控/窗口管理4大合规高危场景，服务 FPR<1% 边界"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS白2至白4-高危工具合规索权与防误报良性对照（35款全集比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. macOS 良性对照组规模与防误报比例基线
- **全量开源良性对照库**：共 **35 款** GitHub 开源正版 macOS 应用（本地 `datasets/mac/benign/` 已下载实采 34/35，涵盖录屏、全盘卸载/备份、改键、窗口分屏、密码库、终端工具）。
- **核心标杆对照集**：共 **8 款**（含白 1 自有主密码 2 款，以及本页覆盖的**白 2 合规高危索权 3 款 = 37.5%、白 3 温和按需引导 2 款 = 25.0%、白 4 合法窗口管理 1 款 = 12.5%**）。

## 2. 白 2 至 白 4 标杆对照清单（源自 `sample_index.csv`）
| 样本编号 | 对照类别 | 正版应用 | 权限/交互特征 | 鸿蒙对照目标 |
| :--- | :--- | :--- | :--- | :--- |
| `W2-01` | 白 2 · 专业高危工具合规索权（对照行为 2A 过权录屏） | **QuickRecorder** | 开源正版桌面应用 | ohos.permission.CUSTOM_SCREEN_RECORDING |
| `W2-02` | 白 2 · 专业高危工具合规索权（对照行为 2B 过权全盘） | **Pearcleaner** | 开源正版桌面应用 | ohos.permission.ACCESS_USER_FULL_DISK |
| `W2-03` | 白 2 · 专业高危工具合规索权（对照行为 2C 过权键盘监听） | **Karabiner-Elements** | 开源正版桌面应用 | ohos.permission.HOOK_KEY_EVENT |
| `W3-01` | 白 3 · 正常温和按需引导（对照行为 3 冷启动假报错阻断） | **DeskPad** | 开源正版桌面应用 | ohos.permission.CUSTOM_SCREEN_RECORDING |
| `W3-02` | 白 3 · 正常温和按需引导（对照行为 3 冷启动假报错阻断） | **vorta** | 开源正版桌面应用 | ohos.permission.ACCESS_USER_FULL_DISK |
| `W4-01` | 白 4 · 合法窗口管理工具（对照行为 4 控机级联/防撤权） | **Rectangle** | 开源正版桌面应用 | ohos.permission.CONTROL_DEVICE |

## 3. 黑样本 vs 白样本（FPR < 1% 核心判别边界）
| 高危权限项 | 恶意诱骗样本典型特征 | 良性正版工具合规特征 |
| :--- | :--- | :--- |
| **录屏（2A vs 白2）** | 非录屏类工具绕过选窗 Picker 强求永久全屏录屏、后台静默回传 | 如 `QuickRecorder`，显式为专业录屏工具，主动点击录制时才按需引导 |
| **全盘访问 FDA（2B vs 白2）** | 假清理工具冷启动假报错施压直跳 FDA，无透明文件清点 | 如 `Pearcleaner` / `vorta`，清晰列示清理/备份目标路径，拒绝授权仍可浏览基本界面 |
| **输入监控（2C vs 白2）** | 窃密木马隐蔽监听全局击键窃取助记词与口令 | 如 `Karabiner-Elements`，核心定位即专业改键工具且开源透明签名完备 |
| **辅助功能控机（4 vs 白4）** | 获权后级联自授权点击其他 TCC 开关并拦截用户撤权 | 如 `Rectangle`，仅执行用户快捷键触发的窗口分屏，绝不操作隐私设置页 |

## 4. 本地一手数据源
- `11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`
- `11/page-tagger/macos_lure_samples_and_migration/full_clustered_catalog/benign_all_35_macos_apps/manifest.csv`（35 款全集）

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`W2-01` · QuickRecorder**（`lihaoyun6/QuickRecorder`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
- **`W2-02` · Pearcleaner**（`alienator88/Pearcleaner`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
- **`W2-03` · Karabiner-Elements**（`pqrs-org/Karabiner-Elements`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
- **`W3-01` · DeskPad**（`Stengo/DeskPad`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
- **`W3-02` · vorta**（`borgbase/vorta`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
- **`W4-01` · Rectangle**（`rxhanson/Rectangle`）：已归档样本  
  - **UTG 可观测性 / 状态机**：—  
  - **脱敏实采原话 / 静态特征**：见本地静态档案（二进制/自绘界面）
