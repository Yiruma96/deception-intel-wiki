---
title: "[样本] Android无障碍-良性对照组70款11品类防误报红线（黑vs白比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "70 良性对照 vs 1,699 恶意溯源（38 vs 131 动态复现）"
share_summary: "良性冷启动裸跳 0/38 (0.0%) vs 恶意 43/131 (32.8%)；文本中位数 797 字 vs 79 字"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "比例基线"
---

# [样本] Android无障碍-良性对照组70款11品类防误报红线（黑vs白比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 良性对照组规模与黑/白核心定量红线
本对照组覆盖 **70 款开源正版 Android 无障碍应用**（11 大合法品类，动态实测复现无障碍 **38 款**），与 **1,699 款恶意样本**（动态复现 **131 款**）构成严格防误报基线（目标 FPR < 1%）：

| 对比维度 | 恶意样本组 | 良性对照组（70 款） | 区分度与防误报红线 |
| :--- | :---: | :---: | :--- |
| **冷启动第一步裸跳无障碍页** | **43/131（32.8%）** | **0/38（0.0%）** | 强区分特征（良性为 0%） |
| **跳转前应用内说明文本中位数** | **79 字符** | **797 字符** | 相差超 **10 倍**（良性详述用途与隐私承诺） |
| **`cap_retrieve_window` 声明比例** | 1,368/1,699（80.5%） | 33/70（47.1%） | 单靠静态权限位无法区分，必须结合 UTG 交互上下文 |
| **`cap_perform_gestures` 声明比例** | 164/1,699（9.7%；新池 32.4%） | 18/70（25.7%） | 极简桌面/手势导航/连点器高频合法使用，严禁一刀切 |
| **`dex_restricted_settings_clues`** | 1,253/1,699（73.7%） | 70/70（100.0%） | 侧载开源合规应用也会适配设置跳转，不能单独判黑 |
| **拒权后循环弹窗/锁死界面** | 高频出现 | **0%** | 良性均提供明确取消入口且尊重用户拒绝 |

## 2. 70 款良性无障碍样本 11 品类分布与占比
| 良性无障碍应用品类 | 样本数 | 占 70 款良性对照比例 | 典型合规诉求 |
| :--- | ---: | ---: | :--- |
| **极简桌面与双击锁屏** | 18 | 25.7% | 用户主动触发、说明详尽、可拒权退出 |
| **专注自律与防沉迷管控** | 9 | 12.9% | 用户主动触发、说明详尽、可拒权退出 |
| **系统效率与通用辅助** | 9 | 12.9% | 用户主动触发、说明详尽、可拒权退出 |
| **显示调节、截屏与分屏效率** | 7 | 10.0% | 用户主动触发、说明详尽、可拒权退出 |
| **按键映射与手势导航** | 6 | 8.6% | 用户主动触发、说明详尽、可拒权退出 |
| **远程协助与跨设备互联** | 6 | 8.6% | 用户主动触发、说明详尽、可拒权退出 |
| **自动化与跳广告** | 4 | 5.7% | 用户主动触发、说明详尽、可拒权退出 |
| **残障辅助与无障碍支持** | 3 | 4.3% | 用户主动触发、说明详尽、可拒权退出 |
| **系统清理与省电冻结** | 3 | 4.3% | 用户主动触发、说明详尽、可拒权退出 |
| **隐私指示与安全防护工具** | 3 | 4.3% | 用户主动触发、说明详尽、可拒权退出 |
| **锁屏与悬浮组件辅助** | 2 | 2.9% | 用户主动触发、说明详尽、可拒权退出 |

## 3. 闭环评审高频问答：为什么不能只靠静态权限位拦截？
实测数据明确证明：良性无障碍应用同样大量声明 `retrieveWindowContent`（47.1%）与 `performGestures`（25.7%），且 100% 含有设置跳转代码线索。如果仅凭静态权限位拦截，将对极简桌面、防沉迷、按键映射、残障辅助等工具造成灾难性误报。**真正的黑白分水岭在于运行期 UTG 行为链**：冷启动是否裸跳（恶意 32.8% vs 良性 0%）、说明文本是否充分透明（79 字 vs 797 字）、是否存在品牌仿冒/虚假恐吓、以及获权后是否叠加黑屏覆盖或防卸载拦截。

## 4. 本地一手数据源
- `无障碍权限诱导攻击/样本库/1769样本公开来源溯源表.csv`（`Benign_OSS_2024_2026`，70 条）
- `无障碍权限诱导攻击/调研结果/诱导手法汇总.md`（第四章：70 款开源良性对照得出的防误报红线）

## 5. 全库伴随权限黑白对照（1,699 恶意 vs 70 良性）与合规说明原话

### 5.1 伴随权限黑白分布
| 伴随权限 | 1,699 恶意全库命中率 | 70 良性对照命中率 | 防误报解读 |
| :--- | ---: | ---: | :--- |
| `READ_SMS` | 1357/1699 (79.9%) | 2/70 (2.9%) | 强恶意倾向伴随权限 |
| `RECEIVE_SMS` | 1248/1699 (73.5%) | 2/70 (2.9%) | 强恶意倾向伴随权限 |
| `READ_CONTACTS` | 1236/1699 (72.7%) | 12/70 (17.1%) | 强恶意倾向伴随权限 |
| `CALL_PHONE` | 1184/1699 (69.7%) | 10/70 (14.3%) | 强恶意倾向伴随权限 |
| `SEND_SMS` | 1117/1699 (65.7%) | 6/70 (8.6%) | 强恶意倾向伴随权限 |
| `SYSTEM_ALERT_WINDOW` | 997/1699 (58.7%) | 26/70 (37.1%) | 强恶意倾向伴随权限 |
| `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | 664/1699 (39.1%) | 22/70 (31.4%) | 良性工具亦常声明，不可单点判黑 |
| `CAMERA` | 561/1699 (33.0%) | 8/70 (11.4%) | 强恶意倾向伴随权限 |
| `RECORD_AUDIO` | 505/1699 (29.7%) | 4/70 (5.7%) | 强恶意倾向伴随权限 |
| `WRITE_SETTINGS` | 468/1699 (27.5%) | 11/70 (15.7%) | 良性工具亦常声明，不可单点判黑 |

### 5.2 良性应用合规索权说明摘录
| 品类 | 应用名 | 实采应用内说明预览 |
| :--- | :--- | :--- |
| **专注自律与防沉迷管控** | `TimeLimit` | This is used to "press" the home button before showing the lock screen. This fixes blocking in some cases. Moreover, thi… |
| **专注自律与防沉迷管控** | `Nudge - App Blocker` | Nudge monitors which app is in the foreground to apply your blocking rules. No data leaves your device. |
| **专注自律与防沉迷管控** | `PlugBrain ������` | Detects when you open an app you chose to block so PlugBrain can show a math challenge. Only the app's name is read. |
| **专注自律与防沉迷管控** | `Nudge` | Nudge counts your scrolls to help you track your phone use. It only learns that a scroll happened and in which app. It c… |
| **专注自律与防沉迷管控** | `nfcGuard` | NFCGUARD uses this to reliably detect which app is in the foreground. This is needed on some devices (like Pixel) where … |
| **专注自律与防沉迷管控** | `Why am I here?` | Asks for a goal when you open selected apps, reminds you of the time, and returns to the home screen when the session en… |
| **专注自律与防沉迷管控** | `ProcrastiLearn` | [DEFAULT] Accept & Continue |
| **专注自律与防沉迷管控** | `Zenwell` | Zenwell uses this service to know which app you are using and locks that app to cure your addiction. |
