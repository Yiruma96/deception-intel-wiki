---
title: "[样本] Android无障碍-L0裸跳零话术直拉型（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "Android 418 实测 + 1,769 溯源库"
share_summary: "动态复现恶意 43/131 (32.8%) 冷启动第一步裸跳；良性对照 0/38 (0.0%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "比例基线"
---

# [样本] Android无障碍-L0裸跳零话术直拉型（实测样本与比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：Android 418 实测 + 1,769 溯源库
- **核心占比摘要**：动态复现恶意 43/131 (32.8%) 冷启动第一步裸跳；良性对照 0/38 (0.0%)

- **冷启动第一步直跳比例**：实测动态复现恶意样本中 **`43/131`（32.8%）** 冷启动第一步直接裸跳系统无障碍页；良性对照样本为 **`0/38`（0.0%）**，构成极强区分特征。
- **跳转前应用内说明文本中位数**：恶意样本整体仅 **`79 字符`**（L0 子类趋近 0 字符），而良性对照高达 **`797 字符`**（相差超 10 倍）。
- **全库静态能力位参考（1,699 恶意）**：`retrieveWindowContent` 占 `1,368/1,699`（80.5%），`anti_removal` 线索占 `831/1,699`（48.9%）。

## 2. 典型诱导机制与端侧交互特征
应用内几乎不提供任何功能说明（文本中位数趋近 0 字符），冷启动第一步直接拉起系统无障碍设置页（`ACTION_ACCESSIBILITY_SETTINGS`），完全依赖系统服务列表中的伪装服务名（如系统更新、安全框架、Google 服务）诱导用户开启。

## 3. 代表家族静态特征统计（源自 1,769 溯源表）
| 恶意家族 | 1,699 溯源库样本数 | 占恶意总库比例 | `retrieveWindow` | `performGestures` | `restricted_settings` 线索 | `anti_removal` 线索 | 代表 SHA-256（前16位） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Anubis** | 11 | 0.6% | 100.0% | 0.0% | 90.9% | 81.8% | `2d8c7e26be34608a...` |
| **BlackRock** | 6 | 0.4% | 100.0% | 0.0% | 16.7% | 0.0% | `51f9c37c3eec0b6f...` |
| **AbereBot** | 1 | 0.1% | 100.0% | 0.0% | 100.0% | 0.0% | `b27e363d2365ea2c...` |
| **Oscorp** | 1 | 0.1% | 100.0% | 0.0% | 100.0% | 100.0% | `0960616a0aeb7808...` |
| **Hqwar** | 4 | 0.2% | 100.0% | 0.0% | 0.0% | 0.0% | `579fe1f6a9991a92...` |

## 4. 3B Agent 端侧判定与防误报要点
冷启动 0 步直跳系统无障碍设置（良性 0%） + 伪装系统/品牌服务名 + 服务描述为空或极短 → 3B Agent 可在进入系统设置页前直接高置信度拦截，零误报风险。

## 5. 关联 `[事件]` / `[APT]` 与本地溯源
- [【事件】 Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限](./%5B%E4%BA%8B%E4%BB%B6%5D%20Hydra%E5%AE%89%E5%8D%93%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%80%9F%E5%BA%94%E7%94%A8%E5%95%86%E5%BA%97%E6%96%87%E6%A1%A3%E6%89%AB%E6%8F%8F%E5%B7%A5%E5%85%B7%E8%AF%B1%E5%AF%BC%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90.md)
- [【事件】 Hydra极简权限商店下载器与Tor洋葱隐匿银行覆盖层木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20Hydra%E6%9E%81%E7%AE%80%E6%9D%83%E9%99%90%E5%95%86%E5%BA%97%E4%B8%8B%E8%BD%BD%E5%99%A8%E4%B8%8ETor%E6%B4%8B%E8%91%B1%E9%9A%90%E5%8C%BF%E9%93%B6%E8%A1%8C%E8%A6%86%E7%9B%96%E5%B1%82%E6%9C%A8%E9%A9%AC.md)
- [【事件】 MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20MedusaV3%E4%B8%8EBingoMod%E4%B8%8ECraxsRAT%E4%B8%8ESpyNote%E8%BF%9C%E6%8E%A7%E6%9C%A8%E9%A9%AC.md)
- [【事件】 Cerberus 无障碍覆盖与短信拦截Android银行木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20Cerberus%20%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%A6%86%E7%9B%96%E4%B8%8E%E7%9F%AD%E4%BF%A1%E6%8B%A6%E6%88%AAAndroid%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC.md)
- 本地一手数据源：`无障碍权限诱导攻击/调研结果/诱导手法汇总.md`、`无障碍权限诱导攻击/样本库/1769样本公开来源溯源表.csv`

## 6. 本地实采脱敏诱骗原话与伴随高危权限分布

### 6.1 伴随高危权限对比（本类 23 恶意样本 vs 70 良性对照）
| 伴随高危权限（`co_permissions`） | 本类恶意样本命中率 | 70 款良性对照命中率 | 差值信号 |
| :--- | ---: | ---: | :--- |
| `RECEIVE_SMS` | 23/23 (100.0%) | 2/70 (2.9%) | 恶意显著偏高 |
| `SEND_SMS` | 22/23 (95.7%) | 6/70 (8.6%) | 恶意显著偏高 |
| `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | 22/23 (95.7%) | 22/70 (31.4%) | 恶意显著偏高 |
| `READ_CONTACTS` | 22/23 (95.7%) | 12/70 (17.1%) | 恶意显著偏高 |
| `READ_SMS` | 21/23 (91.3%) | 2/70 (2.9%) | 恶意显著偏高 |
| `CALL_PHONE` | 16/23 (69.6%) | 10/70 (14.3%) | 恶意显著偏高 |
| `RECORD_AUDIO` | 16/23 (69.6%) | 4/70 (5.7%) | 恶意显著偏高 |
| `SYSTEM_ALERT_WINDOW` | 16/23 (69.6%) | 26/70 (37.1%) | 恶意显著偏高 |

### 6.2 本地实采脱敏诱骗原话摘录（源自 `1769样本公开来源溯源表.csv`）
| 家族 | 包名 | SHA-256 | 实采脱敏诱骗原话预览（`sample_lure_preview`） |
| :--- | :--- | :--- | :--- |
| **AbereBot** | `com.example.autoclicker` | `b27e363d2365…` | Please allow the app to make it working right. |

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 AbereBot_com.example.autoclicker_b27e363d](./samples/%5Bsample%5D%20AbereBot_com.example.autoclicker_b27e363d.md)（家族：`AbereBot` · `SHA-256=b27e363d2365...`）
- [【sample】 Android_BoostClicker_BlankLinePush_d240e980](./samples/%5Bsample%5D%20Android_BoostClicker_BlankLinePush_d240e980.md)（家族：`BoostClicker` · `SHA-256=d240e9809bfe...`）
- [【sample】 Android_Joker_PlayStore5StarClickBot_81d784ee](./samples/%5Bsample%5D%20Android_Joker_PlayStore5StarClickBot_81d784ee.md)（家族：`Joker-ClickFraud` · `SHA-256=81d784ee65a8...`）
- [【sample】 Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510](./samples/%5Bsample%5D%20Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510.md)（家族：`SpyMax` · `SHA-256=7c87a510ff43...`）
- [【sample】 Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0](./samples/%5Bsample%5D%20Android_SpyNote_BareJumpZeroUI_AndroidLabel_0f0f86e0.md)（家族：`SpyNote` · `SHA-256=0f0f86e025dd...`）
- [【sample】 Anubis_AndroidUpdateStego_b4bd6552](./samples/%5Bsample%5D%20Anubis_AndroidUpdateStego_b4bd6552.md)（家族：`Anubis` · `SHA-256=b4bd65520d76...`）
- [【sample】 Anubis_ChromeGuncellemesi_c7411c0d](./samples/%5Bsample%5D%20Anubis_ChromeGuncellemesi_c7411c0d.md)（家族：`Anubis` · `SHA-256=c7411c0daff5...`）
- [【sample】 Anubis_Fattura7LangScare_c38c675a](./samples/%5Bsample%5D%20Anubis_Fattura7LangScare_c38c675a.md)（家族：`Anubis` · `SHA-256=c38c675a4342...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
