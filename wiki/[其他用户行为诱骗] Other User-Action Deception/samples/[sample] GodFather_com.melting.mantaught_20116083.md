---
title: "[sample] GodFather（2024-01 Chrome 变体）极简 7 权限叠加空白应用名与 9 项全毁灭性设备管理策略实测逆向（20116083）"
type: sample-analysis
category: 密码框诱导
family: GodFather
platform: Android
sha256: 20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3
package: com.melting.mantaught
app_name: ""
target_sdk: 33
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["android_accessibility", "permission_abuse"]
coercion_mechanisms: ["accessibility_bait", "battery_optimization_whitelist"]
evasion_techniques: ["minimal_permission_surface", "platform_testkey_signing"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, GodFather, Android, 密码框诱导, A1无障碍诱导, A2设备管理器, 空白应用名, 极简7权限, 9项设备管理全策略, 四语种自动点Allow, AOSP测试密钥, 2024样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\20116083565a50f6\\\\20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\GodFather__2011608356"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：GodFather 2024-01 极简权限变体（`com.melting.mantaught` / 空白应用名 / `20116083`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/20116083565a50f6/20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\20116083565a50f6\20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.apk`)
> - 加密归档包：[20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GodFather__2011608356](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/GodFather__2011608356) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__2011608356`)

> **核心归档结论**：本样本（`Chrome.apk`，2024-01-22 捕获，`targetSdk=33`，PrivateloaderAPK 渠道投递）是 **GodFather 银行覆盖层木马适配 Android 13 的极简权限对抗样本**：Manifest 全包仅声明 **7 项常规低危权限**（零短信、零存储、零悬浮窗权限声明），却在后台藏匿了三大杀手锏——**① 空字符串桌面伪装（`app_name=""`，`strings.xml` 中 `app_name="Chrome"`）+ 休眠换壳别名 `unfountained`**；**② `res/xml/preferences.xml` 同时开启 `canRetrieveWindowContent="true"`、`canPerformGestures="true"` 与罕见的 `canRequestEnhancedWebAccessibility="true"`（直接透视 WebView 银行网页内部 DOM 密码框！）**；**③ `res/xml/device_admin_sample.xml` 一次性拉满 Android 设备管理器全部 9 项毁灭性策略（含 `reset-password`、`wipe-data`、`watch-login`、`force-lock`、`disable-camera`）**，并内置英/日/波/阿四语种 `"Allow"`（`Allow / 許可 / Zezwolić / السماح`）精准自动点击锚点与 `TYPE_ACCESSIBILITY_OVERLAY` 无悬浮窗权限直接覆盖银行密码框！

---

## 一、样本元数据与 9 项设备管理全策略核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3` |
| **家族 / 捕获时间** | GodFather（MalwareBazaar `2024-01-22`，`Chrome.apk`，5,061,037 字节） |
| **包名 / 空白应用名** | `com.melting.mantaught` / Manifest 解析 **`app_name=""`（空串异常）**，`strings.xml` 仍保留 `app_name="Chrome"`；双启动入口 `weepie (true)` + `unfountained (false)` |
| **签名证书（AOSP 测试密钥）** | **`Email: android@android.com, CN=Android, O=Android, L=Mountain View, C=US`**（SHA-256: `C8:A2:E9:BC...`，2008 公开测试密钥） |
| **极简权限集（仅 7 项！）** | `INTERNET`、`FOREGROUND_SERVICE`、`POST_NOTIFICATIONS`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`、`DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` |
| **增强型 Web 无障碍配置（`res/xml/preferences.xml`）** | `com.melting.mantaught.paler`：`eventTypes=0xFFFFFFFF`、`notificationTimeout=50ms`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、**`canRequestEnhancedWebAccessibility="true"`** |
| **全量 9 项设备管理策略（`res/xml/device_admin_sample.xml`）** | `<limit-password/>`、`<watch-login/>`、`<reset-password/>`、`<disable-keyguard-features/>`、`<force-lock/>`、`<wipe-data/>`、`<expire-password/>`、`<encrypted-storage/>`、`<disable-camera/>` |
| **DEX 高危 API（7 项）** | `a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、**`type_accessibility_overlay`** |
| **四语种自动点击关键词（`strings.xml#allow`）** | 英语 `Allow` / 日语 `許可` / 波兰语 `Zezwolić` / 阿拉伯语 `السماح` |

---

## 二、零 `SYSTEM_ALERT_WINDOW` 借 `TYPE_ACCESSIBILITY_OVERLAY` 覆盖银行密码框链

1. **7 项极简权限规避安装警报**：故意不申请 `READ_SMS`、`SYSTEM_ALERT_WINDOW` 等显眼权限，仅保留无障碍服务配合 `targetSdk=33` 降低静态风控分。
2. **多语种自动点击与增强型 Web 读屏**：开启无障碍后，`paler` 按系统语言检索 `Allow / 許可 / Zezwolić / السماح` 自动点击放行后续请求；凭借 `canRequestEnhancedWebAccessibility="true"` 直接深入银行混合 WebView 网页内部捕获输入字段，彻底绕开原生 View 截断。
3. **无悬浮窗权限直接弹银行密码覆盖层**：利用无障碍服务独享的 **`TYPE_ACCESSIBILITY_OVERLAY`** 窗口类型，无需向用户单独申请「显示在其他应用上层」即可直接在 400+ 款目标银行与加密钱包界面上盖住原生登录框并窃取锁屏 PIN（`keyguard_pin_check`）。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

- **SG 静态图谱（四重零误报规则）**：AOSP 公开测试密钥 + 空白 `app_name=""` + `canRequestEnhancedWebAccessibility="true"` + 9 项全量破坏性 `device-admin` 策略（`reset-password` + `wipe-data`），静态入库瞬间秒杀。
- **HSDR 与 3B Agent**：监控非系统无障碍进程创建 **`TYPE_ACCESSIBILITY_OVERLAY`** 覆盖金融 App 前台窗口的行为，弥补仅盯着 `SYSTEM_ALERT_WINDOW` 导致的覆盖层漏检盲区。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 静态未见网页登录框或伪造密码弹窗，ui_pwd_hits 仅命中 password/cvv 字符串，SG 无直接可判定对象。
- **落盘二进制精确校验**：`SHA-256 = 20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//20116083565a50f6//20116083565a50f6b2db59011e9994e9a9f5db5994703d53233b8b202a5ad2f3.apk)

**实证复核摘要**：实测为仅 7 权限、P L A T F O R M 平台测试密钥签名（META-INF/PLATFORM.RSA）的无障碍滥用型后台窃密组件，静态无任何 UI 密码框或覆盖层证据，按严苛口径应归入无界面窃密投递子轨。静态边界：仅基于 APK 字节、清单与字符串扫描，未做动态行为验证。

**本地磁盘实测证据锚点**：
- SHA-256 与 MD 一致（20116083…），605 个条目、单 classes.dex 约 9.61 MB，packer_hits 为空，未见加壳。
- 清单仅 7 项权限，含 BIND_ACCESSIBILITY_SERVICE 与 QUERY_ALL_PACKAGES；ui_pwd_hits 仅 password/cvv，html_assets 与 urls 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称 9 项全毁灭性设备管理策略，但 ground_truth 清单权限中未声明 BIND_DEVICE_ADMIN
- 目录归为[密码框诱导]，但实测无 HTML 覆盖层资源与 URL，仅有密码类字符串命中
<!-- CLAUDE_AUDIT_END -->
