---
title: "[sample] Cerberus（2025-01 土耳其更新变体）借 AOSP 测试密钥与 65 份 PicsArt 动画诱饵资产伪装 Android Güncelleme 实测逆向（047e3ecd）"
type: sample-analysis
category: 密码框诱导
family: Cerberus
platform: Android
sha256: 047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb
package: com.cable.liar
app_name: "Android Güncelleme"
target_sdk: 30
date_analyzed: 2026-12-06
parent_event: "../[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
attack_surface: Android_Overlay_PasswordBox_And_A1_A2
coercion_mechanisms: [turkish_system_update_lure, blank_desc_accessibility, force_lock_wipe_device_admin]
evasion_techniques: [aosp_testkey_signing, picsart_65_decoy_asset_stuffing, dynamic_dex_loader, restricted_event_mask_0x820]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, Cerberus, Android, 密码框诱导, A1无障碍诱导, A2设备管理器, AOSP测试密钥, PicsArt资产填充噪声, wipe-data, 土耳其语伪装, 2025样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\047e3ecdb04d695b\\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Cerberus__047e3ecdb0"
sample_on_disk: true
---

# 实测样本逆向剖析：Cerberus 2025-01 变体（`com.cable.liar` / `Android Güncelleme` / `047e3ecd`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/047e3ecdb04d695b/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\047e3ecdb04d695b\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.apk`)
> - 加密归档包：[047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Cerberus__047e3ecdb0](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__047e3ecdb0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__047e3ecdb0`)

> **核心归档结论**：本样本是 **2025 年 1 月 16 日捕获的 Cerberus 土耳其语「系统更新（`Android Güncelleme`）」银行覆盖层新变体**（`Android-Update.apk`）。样本展示了商业化反静态检测的典型「**良性大厂资产灌水 + 精准收敛无障碍事件掩码**」组合：**① 签名使用 AOSP 公开测试密钥（`android@android.com`）**；**② 向 `assets/` 批量塞入 65 个盗自正规修图大厂 PicsArt 的 Lottie 动画与配置文件（`subscription_free_vs_paid_defaults.json` 甚至原封不动保留 `picsart.com/privacy-policy` URL！）及 Prebid/AATKit 广告脚本**，借大厂良性 JSON 噪声大幅拉低传统静态机器学习检测分；**③ `res/xml/uuujc.xml` 不再使用显眼的 `typeAllMask (0xFFFFFFFF)`，而是精准收缩为 `0x00000820`（仅监听 `TYPE_WINDOW_STATE_CHANGED | TYPE_WINDOW_CONTENT_CHANGED`，同时关闭手势声明仅开 `canRetrieveWindowContent="true"`）**，配合 `res/xml/lno.xml` 的 `force-lock` + `wipe-data` 设备管理策略与 `dynamic_dex_loader` 动态释放银行登录密码覆盖层。

---

## 一、样本元数据与反静态填充核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `047e3ecdb04d695b7e8a3c2789c29ec57da19f58bdcdb1d97fa926205ce718eb` |
| **家族 / 捕获时间** | Cerberus（MalwareBazaar `2025-01-16 11:13:31`，`Android-Update.apk`，1,914,989 字节） |
| **包名 / 显示名** | `com.cable.liar` / `Android Güncelleme`（土耳其语「Android 更新」，`minSdk=15 / targetSdk=30`） |
| **签名证书（AOSP 测试密钥）** | `Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`（SHA-256: `A4:0D:A8:0A...`） |
| **收敛型无障碍配置（`res/xml/uuujc.xml`）** | `com.ujirteg.qlowvkvdwx.bxqppotueb.kuofsogpbnjo`：**`accessibilityEventTypes="0x00000820"`**（精准聚焦窗口切换与内容更新）、`flags="0x13"`、`canRetrieveWindowContent="true"`、**无 `android:description`** |
| **设备管理策略（`res/xml/lno.xml`）** | `ecoiaazxjradrd`：`<force-lock/>` + `<wipe-data/>` |
| **良性资产噪声填充（65 文件）** | 批量拷贝自 PicsArt 的 Lottie/JSON（`lottie_scavenger_gift_screen.json`、`notification_permission_card_animation.json`、`subscription_free_vs_paid_defaults.json` 含 `picsart.com` 链接）及 `vpaid_html_template.html`、`aatkit.com` 广告 SDK 噪声 |
| **高危权限（30 项）** | `SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`DISABLE_KEYGUARD`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`READ_CONTACTS`、`CALL_PHONE`、`USE_FINGERPRINT` |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（修正「只查 `typeAllMask`」与「大厂资源降权」两大陷阱）**：
   - **事件掩码收敛告警**：本样本证明黑产已开始把 `accessibilityEventTypes` 从 `0xFFFFFFFF` 收缩到精准覆盖银行切换所需的 **`0x00000820`（`WINDOW_STATE_CHANGED | WINDOW_CONTENT_CHANGED`）**；检测规则必须以 `0x820` + `canRetrieveWindowContent=true` + `SYSTEM_ALERT_WINDOW` + `RECEIVE_SMS` 作为等效银行覆盖层强特征！
   - **异源大厂噪声识别**：系统更新伪装包（`Android Güncelleme`）却携带 65 份 PicsArt 修图资源 + AOSP 公开测试密钥 + `wipe-data` 设备管理器，反而构成极高置信的打包器投毒铁证。
2. **HSDR 与 3B Agent**：针对 `Android Güncelleme` 假系统更新引导进入无障碍或设备管理（要求允许清除全部数据 `wipe-data`）直接强阻断。
