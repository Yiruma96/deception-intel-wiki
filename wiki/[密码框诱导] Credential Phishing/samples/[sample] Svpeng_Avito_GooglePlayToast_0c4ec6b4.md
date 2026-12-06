---
title: "[sample] Svpeng (com.seoadvice.swentoday / 0c4ec6b4) 伪装俄语二手平台Авито+冒名Google Play无障碍安全承诺Toast死循环逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Svpeng"
platform: "Android"
sha256: "0c4ec6b4a8e9674bf7af120b767477fdc460753eda860a73b270d08ff9b0c841"
package: "com.seoadvice.swentoday"
parent_event: "../[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Svpeng__0c4ec6b4a8.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Svpeng__0c4ec6b4a8"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_sms_hijack", "android_banking_overlay"]
coercion_mechanisms: ["brand_impersonation_avito_and_google_play", "false_verified_safe_promise_toast", "startactivityforresult_refusal_infinite_loop", "refusal_relaunch_a11y_settings"]
evasion_techniques: ["blank_a11y_description", "random_obfuscated_class_names"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Svpeng (com.seoadvice.swentoday / 0c4ec6b4) 伪装俄语二手平台Авито+冒名Google Play无障碍安全承诺Toast死循环逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Svpeng** (2019) → [Svpeng 劫持金融界面窃卡与勒索锁屏案](../%5B%E4%BA%8B%E4%BB%B6%5D%20Svpeng%E5%8A%AB%E6%8C%81%E7%A7%BB%E5%8A%A8%E9%87%91%E8%9E%8D%E4%B8%8EGoogle%E7%95%8C%E9%9D%A2%E7%AA%83%E5%8D%A1%E5%B9%B6%E5%BC%B9%E5%87%BA%E5%81%87%E6%89%A7%E6%B3%95%E5%8B%92%E7%B4%A2%E9%94%81%E5%B1%8F.md) |
| 完整 SHA-256 | `0c4ec6b4a8e9674bf7af120b767477fdc460753eda860a73b270d08ff9b0c841` |
| 包名 / 年份 / 大小 | `com.seoadvice.swentoday` / 2019 / `277,927` 字节 |
| 桌面名 / 无障碍服务 | 桌面：Авито ｜ 无障碍：`com.idoing.linefirefree.cqnj67u8hc1` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`6` 节点 / `8` 边，拒权结果：`RELAUNCHED_A11Y_SETTINGS`） |
| 本地落盘样本路径 | [Svpeng__0c4ec6b4a8.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Svpeng__0c4ec6b4a8.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Svpeng__0c4ec6b4a8.apk`) |
| 真机 UTG 与静态审计目录 | [Svpeng__0c4ec6b4a8](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Svpeng__0c4ec6b4a8) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Svpeng__0c4ec6b4a8`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **“桌面仿二手平台 `Авито` + 无障碍列表冒名 `Google Play`”双品牌错配**：外层以俄罗斯高频生活平台 `Авито`（Avito）诱装，先借系统权限页收割短信、联系人与电话权限，而在系统无障碍列表中将服务 `cqnj67u8hc1` 命名为 **`Google Play`** 且留空 `description`。
2. **俄语“已检查完全安全”虚假背书 + `startActivityForResult` 死循环（UTG 6 节点 / 8 边）**：入口权限向导弹俄语 Toast 谎称应用运行必须开启 `"Google Play"`（`"Для работы приложения требуется включенный: Google Play — найдите его в этом меню и включите!"`）并配 `"Приложение проверено и является полностью безопасным!"`（应用已通过检查、完全安全！）；用户点 `Deny` 返回即刻重弹重跳（真机实测 `RELAUNCHED_A11Y_SETTINGS`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`bubbleshooter.orig.jlncg46bksq.gizjsbfmvx / esanfvgp / oadkzhln`；`com.seoadvice.swentoday.n0m2ouh1fnl.hgyetujraz`；`res/values/strings.xml`（`yvndrmuf=Google Play`, `zscgtqby=Авито`）。
- **逐字原文**：`"Для работы приложения требуется включенный: Google Play / найдите его в этом меню и включите!"` ｜ `"Приложение проверено и является полностью безопасным! Выполнить запуск?"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层高置信全覆盖（✅）**：SG 秒级检出非官方签名冒名 `Авито` 却把无障碍服务命名为 `Google Play` + 短信/悬浮窗 5 项核心窃密权限；HSDR + `page-tagger` + `3B-Agent` 捕获“安全背书话术 + 拒权死循环重拉无障碍设置”。
