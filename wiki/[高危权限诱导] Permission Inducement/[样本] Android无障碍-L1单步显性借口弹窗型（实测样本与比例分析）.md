---
title: "[样本] Android无障碍-L1单步显性借口弹窗型（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "Android 418 实测 + 1,769 溯源库"
share_summary: "1,699 恶意中 1,072/1,699 (63.1%) 含显性诱导字符串；代表家族覆盖 Cerberus/Lucy/TOASTAMIGO"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "比例基线"
---

# [样本] Android无障碍-L1单步显性借口弹窗型（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：Android 418 实测 + 1,769 溯源库
- **核心占比摘要**：1,699 恶意中 1,072/1,699 (63.1%) 含显性诱导字符串；代表家族覆盖 Cerberus/Lucy/TOASTAMIGO

- **诱导文案静态检出比例**：在 1,699 个恶意溯源样本中，**`1,072/1,699`（63.1%）** 直接检出显性诱导字符串（`lure_strings_count > 0`），其中 2022–2026 年 MalwareBazaar 新样本池检出率升至 **`349/472`（73.9%）**。
- **高频家族占比**：仅 `Lucy`（81 样本，4.8%）、`TOASTAMIGO`（44 样本，2.6%）、`Cerberus`（29 样本，1.7%）三大 L1 代表家族即占恶意总库近 9.1%。
- **良性对照差异**：良性应用全部提供可拒绝的“稍后再说/取消”路径，拒权后不循环弹窗锁死界面。

## 2. 典型诱导机制与端侧交互特征
通过原生 `AlertDialog` 或极简单页弹窗，以“系统兼容/更新/播放视频/开启服务必需”为由施压用户点击确认跳转无障碍；通常不提供取消按钮，或点击取消/返回后立即循环重弹迫使用户就范。

## 3. 代表家族静态特征统计（源自 1,769 溯源表）
| 恶意家族 | 1,699 溯源库样本数 | 占恶意总库比例 | `retrieveWindow` | `performGestures` | `restricted_settings` 线索 | `anti_removal` 线索 | 代表 SHA-256（前16位） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Cerberus** | 29 | 1.7% | 96.6% | 0.0% | 17.2% | 3.4% | `3f2ed928789c200e...` |
| **Lucy** | 81 | 4.8% | 100.0% | 0.0% | 100.0% | 0.0% | `02cfbe349d6e9c57...` |
| **TOASTAMIGO** | 44 | 2.6% | 100.0% | 0.0% | 25.0% | 25.0% | `05b704341befef5c...` |
| **Exobot** | 3 | 0.2% | 100.0% | 0.0% | 100.0% | 0.0% | `21a682236b420a5c...` |
| **StealJob** | 4 | 0.2% | 100.0% | 0.0% | 100.0% | 25.0% | `745fdbf7c78d971e...` |
| **BrasDex** | 2 | 0.1% | 100.0% | 50.0% | 100.0% | 100.0% | `3b66805144a14cb0...` |

## 4. 3B Agent 端侧判定与防误报要点
识别“虚假系统更新/视频播放必需 + 无取消键或拒权后循环重弹 + 跳转无障碍设置”的组合状态机；结合弹窗文本长度与紧迫胁迫词打分。

## 5. 关联 `[事件]` / `[APT]` 与本地溯源
- [[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]]
- [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]]
- [[[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限]]
- [[[事件] Hydra极简权限商店下载器与Tor洋葱隐匿银行覆盖层木马]]
- 本地一手数据源：`无障碍权限诱导攻击/调研结果/诱导手法汇总.md`、`无障碍权限诱导攻击/样本库/1769样本公开来源溯源表.csv`

## 6. 本地实采脱敏诱骗原话与伴随高危权限分布

### 6.1 伴随高危权限对比（本类 163 恶意样本 vs 70 良性对照）
| 伴随高危权限（`co_permissions`） | 本类恶意样本命中率 | 70 款良性对照命中率 | 差值信号 |
| :--- | ---: | ---: | :--- |
| `SYSTEM_ALERT_WINDOW` | 145/163 (89.0%) | 26/70 (37.1%) | 恶意显著偏高 |
| `WRITE_SETTINGS` | 44/163 (27.0%) | 11/70 (15.7%) | 双边常见（需结合上下文） |
| `PACKAGE_USAGE_STATS` | 41/163 (25.2%) | 23/70 (32.9%) | 双边常见（需结合上下文） |
| `RECEIVE_SMS` | 37/163 (22.7%) | 2/70 (2.9%) | 恶意显著偏高 |
| `READ_SMS` | 37/163 (22.7%) | 2/70 (2.9%) | 恶意显著偏高 |
| `SEND_SMS` | 36/163 (22.1%) | 6/70 (8.6%) | 双边常见（需结合上下文） |
| `CALL_PHONE` | 35/163 (21.5%) | 10/70 (14.3%) | 双边常见（需结合上下文） |
| `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | 34/163 (20.9%) | 22/70 (31.4%) | 双边常见（需结合上下文） |

### 6.2 本地实采脱敏诱骗原话摘录（源自 `1769样本公开来源溯源表.csv`）
| 家族 | 包名 | SHA-256 | 实采脱敏诱骗原话预览（`sample_lure_preview`） |
| :--- | :--- | :--- | :--- |
| **Lucy** | `wcqrucdpzh.otstodvvsm.vrbnjqrsrr` | `02cfbe349d6e…` | Android Optimization must be enable, for play video in your phone. Video player offer some advantages over players developed with … |
| **StealJob** | `com.update.android.v2.test3` | `745fdbf7c78d…` | [DEFAULT] Update Service |
| **StealJob** | `com.update.gooqle` | `980e02eca1d0…` | Google Update Service |
| **StealJob** | `googie.comhm.carier` | `b59675f67358…` | Google Play Services |
| **TOASTAMIGO** | `com.luna.applocker.gp` | `05b704341bef…` | The service for the purpose of Android 4.0.3 and above to lock apps easily. |
| **TOASTAMIGO** | `net.ym.game.ww2.raiden` | `1663068ca94b…` | [DEFAULT] %1$s won't work unless you enable Google Play services. |
| **TOASTAMIGO** | `com.migo.booster` | `313dcf5a890e…` | The Service help to close idle background apps,reclaim RAM,and boost your phone by 58% and more. |
| **TOASTAMIGO** | `com.luna.applocker.gp` | `37f6f5f16642…` | The Service for thr purpose of Android 4.0.3 and above to lock apps easily. |
