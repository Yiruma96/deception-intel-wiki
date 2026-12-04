---
title: "[样本] Android无障碍-L2高仿系统与品牌分步引导型（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "Android 418 实测 + 1,769 溯源库"
share_summary: "1,699 恶意中 1,253/1,699 (73.7%) 含受限设置/引导线索；2022-2026 手势能力飙升至 32.4%"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "比例基线"
---

# [样本] Android无障碍-L2高仿系统与品牌分步引导型（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：Android 418 实测 + 1,769 溯源库
- **核心占比摘要**：1,699 恶意中 1,253/1,699 (73.7%) 含受限设置/引导线索；2022-2026 手势能力飙升至 32.4%

- **受限设置引导线索比例**：全库 1,699 恶意样本中 **`1,253/1,699`（73.7%）** 含受限设置/设置跳转静态线索；在 `T2_Dropper_or_SettingsTrigger`（51 样本，占恶意 3.0%）中高达 **`44/51`（86.3%）**。
- **2022–2026 演进趋势**：对比 MalRadar（2014–2021，1,227 样本）与 MalwareBazaar（2022–2026，472 样本），`cap_perform_gestures`（手势自动点击）从 **`0.9%`（11/1,227）飙升至 `32.4%`（153/472）**，`cap_is_accessibility_tool` 伪声明从 **`0.0%` 飙升至 `13.6%`（64/472）**。
- **代表家族体量**：`GoldDigger`（80，4.7%）、`Hydra`（62，3.6%）、`Coper`（42，2.5%）、`Ermac`（22，1.3%）、`Hook`（14，0.8%）。

## 2. 典型诱导机制与端侧交互特征
利用 WebView、高仿系统设置截图或动态 GIF 教程，假冒银行安全更新、Play Protect 或系统无障碍开关页，手把手教导受害者绕过 Android 13+/鸿蒙“受限设置”（应用信息 → 右上角菜单 → 允许受限设置 → 返回无障碍开启）。

## 3. 代表家族静态特征统计（源自 1,769 溯源表）
| 恶意家族 | 1,699 溯源库样本数 | 占恶意总库比例 | `retrieveWindow` | `performGestures` | `restricted_settings` 线索 | `anti_removal` 线索 | 代表 SHA-256（前16位） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Hydra** | 62 | 3.6% | 93.5% | 12.9% | 8.1% | 1.6% | `003d2fd8ef8fc9d4...` |
| **Coper** | 42 | 2.5% | 14.3% | 9.5% | 16.7% | 4.8% | `01edc46fab5a8478...` |
| **TeaBot** | 9 | 0.5% | 100.0% | 100.0% | 44.4% | 0.0% | `2211e5b751634ef3...` |
| **Ermac** | 22 | 1.3% | 81.8% | 68.2% | 31.8% | 13.6% | `0dc975df4f929ed0...` |
| **BingoMod** | 2 | 0.1% | 100.0% | 100.0% | 100.0% | 100.0% | `1faeeec49012ef73...` |
| **Brata** | 9 | 0.5% | 100.0% | 66.7% | 55.6% | 33.3% | `2846c9dda06a0520...` |
| **GoldDigger** | 80 | 4.7% | 56.2% | 56.2% | 1.2% | 1.2% | `02de84dbd8a29371...` |
| **Hook** | 14 | 0.8% | 92.9% | 92.9% | 92.9% | 85.7% | `0968f706d92da8fa...` |

## 4. 3B Agent 端侧判定与防误报要点
重点监测“非官方包仿冒银行/系统品牌 + 出现`已下载服务`/`受限设置`菜单引导词 + `应用信息 → 受限设置 → 无障碍`跨页跳转链”，在进入应用信息页解锁受限设置前提前弹出高危阻断。

## 5. 关联 `[事件]` / `[APT]` 与本地溯源
- [[[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限]]
- [[[事件] Hydra极简权限商店下载器与Tor洋葱隐匿银行覆盖层木马]]
- [[[事件] BingoMod假杀毒软件VNC盗转1.5万欧元后自动恢复出厂设置毁证木马]]
- [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]]
- [[[事件] Brokewell与Anatsa与RemControl与Hirudo假更新绕受限设置]]
- [[[事件] Brokewell同形异义字符假Chrome更新与WebView转储Cookie及假锁屏木马]]
- 本地一手数据源：`无障碍权限诱导攻击/调研结果/诱导手法汇总.md`、`无障碍权限诱导攻击/样本库/1769样本公开来源溯源表.csv`

## 6. 本地实采脱敏诱骗原话与伴随高危权限分布

### 6.1 伴随高危权限对比（本类 240 恶意样本 vs 70 良性对照）
| 伴随高危权限（`co_permissions`） | 本类恶意样本命中率 | 70 款良性对照命中率 | 差值信号 |
| :--- | ---: | ---: | :--- |
| `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | 235/240 (97.9%) | 22/70 (31.4%) | 恶意显著偏高 |
| `READ_SMS` | 232/240 (96.7%) | 2/70 (2.9%) | 恶意显著偏高 |
| `SEND_SMS` | 228/240 (95.0%) | 6/70 (8.6%) | 恶意显著偏高 |
| `RECEIVE_SMS` | 226/240 (94.2%) | 2/70 (2.9%) | 恶意显著偏高 |
| `CALL_PHONE` | 218/240 (90.8%) | 10/70 (14.3%) | 恶意显著偏高 |
| `SYSTEM_ALERT_WINDOW` | 209/240 (87.1%) | 26/70 (37.1%) | 恶意显著偏高 |
| `QUERY_ALL_PACKAGES` | 203/240 (84.6%) | 35/70 (50.0%) | 恶意显著偏高 |
| `READ_CONTACTS` | 188/240 (78.3%) | 12/70 (17.1%) | 恶意显著偏高 |

### 6.2 本地实采脱敏诱骗原话摘录（源自 `1769样本公开来源溯源表.csv`）
| 家族 | 包名 | SHA-256 | 实采脱敏诱骗原话预览（`sample_lure_preview`） |
| :--- | :--- | :--- | :--- |
| **Brata** | `com.defensescreen.application` | `2846c9dda06a…` | [DEFAULT:service_name] Serviço de Atualização |
| **Brata** | `com.outprotect.android` | `4cdbd105ab81…` | [DEFAULT] Out Protect |
| **Brata** | `com.waatt25` | `5395936963df…` | Para continuar o processo de atualização 2.5 você deve ATIVAR. |
| **Brata** | `com.vivointernetgratis` | `dcdcacafacb1…` | * Para melhorar a compatibilidade você deve ATIVAR. |
| **Brata** | `com.pw.secureshield` | `e00240f62ec6…` | [DEFAULT:service_name] Serviço de Segurança |
| **Brata** | `com.greatvault.mobile` | `f9dc40a7dd2a…` | [DEFAULT:service_name] Serviço de Assistência |
| **BRATA** | `com.xd.craft.school` | `27e0ec79dbb7…` | Our app use this service for make your device safety |
| **BingoMod** | `p50f9cd20.pe806e63b.pe1a3069b` | `1faeeec49012…` | [DEFAULT] Sicurezza Dispositivo |
