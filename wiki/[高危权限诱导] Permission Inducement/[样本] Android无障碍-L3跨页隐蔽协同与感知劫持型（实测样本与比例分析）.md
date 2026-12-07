---
title: "[样本] Android无障碍-L3跨页隐蔽协同与感知劫持型（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "Android"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "Android 418 实测 + 1,769 溯源库"
share_summary: "动态复现恶意 74/131 (56.5%) 伴随顶部通知横幅压栈；1,699 库中 249/1,699 (14.7%) 含覆盖层线索"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "Android"
  - "比例基线"
---

# [样本] Android无障碍-L3跨页隐蔽协同与感知劫持型（实测样本与比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：Android 418 实测 + 1,769 溯源库
- **核心占比摘要**：动态复现恶意 74/131 (56.5%) 伴随顶部通知横幅压栈；1,699 库中 249/1,699 (14.7%) 含覆盖层线索

- **系统页顶部通知压栈比例**：在 131 款动态复现无障碍的恶意样本中，高达 **`74/131`（56.5%）** 在跳转系统无障碍设置页时同步触发顶部通知横幅压栈引导点击。
- **静态覆盖层与防卸载比例**：全库 1,699 恶意样本中，防卸载线索（`dex_anti_removal_clues`）占 **`831/1,699`（48.9%）**，覆盖层线索（`dex_overlay_clues`）占 **`249/1,699`（14.7%）**（在 T2 释放器轨道中覆盖层线索高达 **`29/51` = 56.9%**）。
- **高频家族体量**：`SpyNote`（146，8.6%）、`EventBot`（124，7.3%）、`SpyMax`（27，1.6%）、`SharkBot`（16，0.9%）。

## 2. 典型诱导机制与端侧交互特征
不在单一弹窗暴露明显恶意，而是通过悬浮窗覆盖（Overlay）、系统设置页顶部持续推送通知横幅压栈、后台定时/广播重拉、伪装透明遮罩与防卸载（拦截点击卸载/停用）形成跨页面协同劫持。

## 3. 代表家族静态特征统计（源自 1,769 溯源表）
| 恶意家族 | 1,699 溯源库样本数 | 占恶意总库比例 | `retrieveWindow` | `performGestures` | `restricted_settings` 线索 | `anti_removal` 线索 | 代表 SHA-256（前16位） |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **SpyNote** | 146 | 8.6% | 28.8% | 0.7% | 41.1% | 3.4% | `0a399c83c1dcefe7...` |
| **SpyMax** | 27 | 1.6% | 3.7% | 0.0% | 37.0% | 3.7% | `0166ef39488005c7...` |
| **EventBot** | 124 | 7.3% | 100.0% | 0.0% | 100.0% | 4.0% | `02a71033563b951d...` |
| **SharkBot** | 16 | 0.9% | 93.8% | 0.0% | 68.8% | 68.8% | `187b9f5de09d82d2...` |
| **Octo** | 9 | 0.5% | 55.6% | 11.1% | 11.1% | 11.1% | `0a2f1bdec6df99d0...` |
| **Sova** | 8 | 0.5% | 100.0% | 100.0% | 50.0% | 12.5% | `15eae9134dac9268...` |
| **TrickMo** | 8 | 0.5% | 50.0% | 50.0% | 50.0% | 0.0% | `04cb1225b4a5a0c2...` |

## 4. 3B Agent 端侧判定与防误报要点
端侧 UTG 与系统事件协同监测：① 系统无障碍页处于前台期间伴随第三方应用高频率通知压栈/悬浮窗叠加；② 获权后立即拦截用户进入“应用管理/无障碍关闭页”的防撤权行为。

## 5. 关联 `[事件]` / `[APT]` 与本地溯源
- [【事件】 MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20MedusaV3%E4%B8%8EBingoMod%E4%B8%8ECraxsRAT%E4%B8%8ESpyNote%E8%BF%9C%E6%8E%A7%E6%9C%A8%E9%A9%AC.md)
- [【事件】 SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20SharkBot%20%E5%81%87%E6%9D%80%E8%BD%AF%E4%B8%8A%E6%9E%B6Play%E5%95%86%E5%BA%97%E4%B8%8E%E6%9C%AC%E6%9C%BAATS%E8%87%AA%E5%8A%A8%E5%A1%AB%E5%8D%95%E8%BD%AC%E8%B4%A6%E6%9C%A8%E9%A9%AC.md)
- [【事件】 SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20SharkBot%E5%AE%98%E6%96%B9%E5%95%86%E5%BA%97%E6%96%87%E4%BB%B6%E7%AE%A1%E7%90%86%E5%99%A8Dropper%E5%9C%B0%E7%90%86%E5%9B%B4%E6%A0%8FATS%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC.md)
- [【事件】 PixPirate内嵌YouTube教程无图标隐藏Dropper巴西PIX自动化木马](./%5B%E4%BA%8B%E4%BB%B6%5D%20PixPirate%E5%86%85%E5%B5%8CYouTube%E6%95%99%E7%A8%8B%E6%97%A0%E5%9B%BE%E6%A0%87%E9%9A%90%E8%97%8FDropper%E5%B7%B4%E8%A5%BFPIX%E8%87%AA%E5%8A%A8%E5%8C%96%E6%9C%A8%E9%A9%AC.md)
- [【事件】 PixPirate无图标安卓银行木马巴西即时支付自动转账窃密](./%5B%E4%BA%8B%E4%BB%B6%5D%20PixPirate%E6%97%A0%E5%9B%BE%E6%A0%87%E5%AE%89%E5%8D%93%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%B7%B4%E8%A5%BF%E5%8D%B3%E6%97%B6%E6%94%AF%E4%BB%98%E8%87%AA%E5%8A%A8%E8%BD%AC%E8%B4%A6%E7%AA%83%E5%AF%86.md)
- [【事件】 ERMACV3与PixPirate银行覆盖层与即时支付劫持](../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/%5B%E4%BA%8B%E4%BB%B6%5D%20ERMACV3%E4%B8%8EPixPirate%E9%93%B6%E8%A1%8C%E8%A6%86%E7%9B%96%E5%B1%82%E4%B8%8E%E5%8D%B3%E6%97%B6%E6%94%AF%E4%BB%98%E5%8A%AB%E6%8C%81.md)
- 本地一手数据源：`无障碍权限诱导攻击/调研结果/诱导手法汇总.md`、`无障碍权限诱导攻击/样本库/1769样本公开来源溯源表.csv`

## 6. 本地实采脱敏诱骗原话与伴随高危权限分布

### 6.1 伴随高危权限对比（本类 338 恶意样本 vs 70 良性对照）
| 伴随高危权限（`co_permissions`） | 本类恶意样本命中率 | 70 款良性对照命中率 | 差值信号 |
| :--- | ---: | ---: | :--- |
| `SYSTEM_ALERT_WINDOW` | 325/338 (96.2%) | 26/70 (37.1%) | 恶意显著偏高 |
| `READ_SMS` | 310/338 (91.7%) | 2/70 (2.9%) | 恶意显著偏高 |
| `RECEIVE_SMS` | 257/338 (76.0%) | 2/70 (2.9%) | 恶意显著偏高 |
| `REQUEST_INSTALL_PACKAGES` | 220/338 (65.1%) | 7/70 (10.0%) | 恶意显著偏高 |
| `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | 213/338 (63.0%) | 22/70 (31.4%) | 恶意显著偏高 |
| `CAMERA` | 189/338 (55.9%) | 8/70 (11.4%) | 恶意显著偏高 |
| `CALL_PHONE` | 188/338 (55.6%) | 10/70 (14.3%) | 恶意显著偏高 |
| `READ_CONTACTS` | 178/338 (52.7%) | 12/70 (17.1%) | 恶意显著偏高 |

### 6.2 本地实采脱敏诱骗原话摘录（源自 `1769样本公开来源溯源表.csv`）
| 家族 | 包名 | SHA-256 | 实采脱敏诱骗原话预览（`sample_lure_preview`） |
| :--- | :--- | :--- | :--- |
| **EventBot** | `com.e6a46807.cf8c723375bd96cb8c.bee0bf…` | `02a71033563b…` | You must enable Flash Player in order to get full functionality of the application. Flash Player will not work correctly. |
| **EventBot** | `com.example.eventbot` | `05782e267bd6…` | You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly. |
| **EventBot** | `com.e0eb62fe.b593a50f.a09cf785f4192500…` | `38e298d80e24…` | You must enable Microsoft Word in order to get full functionality of the application. Microsoft Word will not work correctly. |
| **EventBot** | `com.e818a4abb463e79260.d706212d9f19d42…` | `4fc2a411fd50…` | You must enable Internet FREE in order to get full functionality of the application. Internet FREE will not work correctly. |
| **EventBot** | `com.example.eventbot` | `64b9f19911c2…` | You must enable Posta Elettronica Certificata in order to get full functionality of the application. |
| **EventBot** | `com.example.eventbot` | `80854d5c3571…` | You must enable Antivirus in order to get full functionality of the application. Antivirus will not work correctly. |
| **SpyMax** | `cmf0.c3b5bm90zq.patch` | `0b16d4a64734…` | [DEFAULT] service player |
| **SpyNote** | `GOOD.BYE.GOOGLE` | `0a399c83c1dc…` | [DEFAULT] Android Telegram update |

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 Crocodilus_nuttiness.pamperer.cosmetics_6d55d90d](./samples/%5Bsample%5D%20Crocodilus_nuttiness.pamperer.cosmetics_6d55d90d.md)（家族：`Crocodilus` · `SHA-256=6d55d90d021b...`）
- [【sample】 Crocodilus_PlayPlus8Dex6So_c8dcf4ee](./samples/%5Bsample%5D%20Crocodilus_PlayPlus8Dex6So_c8dcf4ee.md)（家族：`Crocodilus` · `SHA-256=c8dcf4ee90bb...`）
- [【sample】 Crocodilus_PolishIKOLokata_801f9560](./samples/%5Bsample%5D%20Crocodilus_PolishIKOLokata_801f9560.md)（家族：`Crocodilus` · `SHA-256=801f956057aa...`）
- [【sample】 Android_202111_FluBot_Voicemail_WiFiMasterPkgSpoof_ResetPwd_36158735](./samples/%5Bsample%5D%20Android_202111_FluBot_Voicemail_WiFiMasterPkgSpoof_ResetPwd_36158735.md)（家族：`FluBot-SmsWorm` · `SHA-256=36158735c544...`）
- [【sample】 Android_202611_SpyNote_WeChatMasquerade_99Perm_ClassGen12A11y_PackedDEX_2138f6e7](./samples/%5Bsample%5D%20Android_202611_SpyNote_WeChatMasquerade_99Perm_ClassGen12A11y_PackedDEX_2138f6e7.md)（家族：`SpyNote-WeChat-PackedAPK` · `SHA-256=2138f6e7b164...`）
- [【sample】 Android_202611_SpyNote_WeChatPkgMasquerade_99Perm_A11y_ZeroLauncher_fb66eb76](./samples/%5Bsample%5D%20Android_202611_SpyNote_WeChatPkgMasquerade_99Perm_A11y_ZeroLauncher_fb66eb76.md)（家族：`SpyNote-WeChatMasq` · `SHA-256=fb66eb769214...`）
- [【sample】 Android_AntivirusSuperCleaner_NotifA11y_a56dacc0](./samples/%5Bsample%5D%20Android_AntivirusSuperCleaner_NotifA11y_a56dacc0.md)（家族：`SharkBot-Cleaner` · `SHA-256=a56dacc09382...`）
- [【sample】 Android_Click_Qibla100msArrowScopeExpand_1358c8a7](./samples/%5Bsample%5D%20Android_Click_Qibla100msArrowScopeExpand_1358c8a7.md)（家族：`Click-OverlayTrojan` · `SHA-256=1358c8a718d2...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
