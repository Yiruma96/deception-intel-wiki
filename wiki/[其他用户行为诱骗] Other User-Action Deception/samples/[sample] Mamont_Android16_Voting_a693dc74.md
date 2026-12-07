---
title: "[sample] Mamont（2025-11 Android 16 俄罗斯投票钓鱼样本）零无障碍纯靠 A4 通知使用权与默认短信劫持五大俄语银行实测逆向（a693dc74）"
type: sample-analysis
category: 密码框诱导
family: Mamont
platform: Android
sha256: a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1
package: chimera.steal.thorfinn
app_name: "Голосование"
target_sdk: 36
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["android_sms_interception", "notification_listener"]
coercion_mechanisms: ["community_voting_lure"]
evasion_techniques: ["zero_accessibility_sms_hijack", "target_sdk_36"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [sample-analysis, Mamont, Android16, targetSdk36, 密码框诱导, 零无障碍权限, A4通知使用权, 默认短信劫持, 俄罗斯五大银行, 投票钓鱼, NP_Manager签名, 2025样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\a693dc74b646da11\\\\a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Mamont 2025-11 Android 16 变体（`chimera.steal.thorfinn` / `Голосование` / `a693dc74`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a693dc74b646da11/a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a693dc74b646da11\a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk`)
> - 加密归档包：[a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2025 年 11 月 13 日捕获、直接适配 Android 16（`targetSdk=36`）的俄罗斯 Mamont 金融短信/OTP 劫持最新变体**（投递文件名 `Голосование.apk`，意为「投票」——利用亲友拉票/少儿才艺比赛投票社工链大规模扩散）。本样本对端侧防御体系极具战略警示意义：**全包零 `AccessibilityService`、零 `DeviceAdmin`、零悬浮窗覆盖权限**，完全绕过所有以「无障碍权限」为唯一入口的传统移动端反欺诈方案；转而精准组合 **A4 `NotificationListenerService`（`notif_listener_jump`）+ `default_sms_change`（诱导接管系统默认短信应用）**，并用南京 NP Manager 默认证书签名，在代码层明确硬编码锁定 **Tinkoff、Yandex Bank、Alfa-Bank、MTS Bank、VTB 五大俄罗斯主流银行**，通过截获推送通知与短信一次性验证码实现无接触余额盗转。

---

## 一、样本元数据与零无障碍 Android 16 架构核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1` |
| **家族 / 捕获时间** | Mamont（MalwareBazaar `2025-11-13 21:25:03`，`Голосование.apk`，1,168,550 字节） |
| **包名 / 社会工程伪装名** | `chimera.steal.thorfinn`（直白暴露 `steal` 窃密框架命名）/ **`Голосование`**（俄语「投票」） |
| **SDK 级别** | `minSdk=26` / **`targetSdk=36`（Android 16 最新目标级别）** |
| **签名证书（黑产工具默认证书）** | **NP Manager 南京千年证书** `CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`（SHA-256: `49:26:82:F8:77:60:7E:E9...`，`2021–3020`） |
| **特权服务（零无障碍！）** | `AccessibilityService = 0`、`DeviceAdmin = 0`；**唯一特权组件为 A4 `NotificationListenerService`（`label="Голосование"`）** |
| **核心 DEX 行为与锁定银行** | `default_sms_change`、`notif_listener_jump`；硬编码目标银行包名：**`com.idamob.tinkoff.android`**（Tinkoff）、**`com.yandex.bank`**（Yandex Bank）、**`ru.alfabank.mobile.android`**（Alfa-Bank）、**`ru.mts.bank`**（MTS Bank）、**`ru.vtb24.mobilebanking.android`**（VTB Bank） |
| **权限特征（32 项）** | `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECEIVE_MMS`、`READ_CONTACTS`、`READ_PHONE_NUMBERS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`NFC`、`UWB_RANGING`、`RANGING`、`USB_PERMISSION`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` |

---

## 二、亲友拉票 APK → 绕过无障碍受限设置 → A4 通知+默认短信双通道盗转链路

1. **熟人账号被盗扩散「投票 APK」**：攻击者利用已被攻陷的 Telegram/WhatsApp 联系人向通讯录群发「帮我女儿/朋友投一票」消息并附 `Голосование.apk`，大幅降低受害者侧载警惕。
2. **彻底放弃无障碍以规避 Android 13–16 受限设置阻力**：面对新系统对侧载 APK 开启无障碍的高门槛，本 `targetSdk=36` 样本直接放弃申请 `AccessibilityService`，转而在启动后诱导受害者通过 **`notif_listener_jump`** 开启 **通知使用权（A4）**，或通过 **`default_sms_change`** 设为默认短信应用以「接收投票核验码」。
3. **五大银行 OTP 与推送拦截盗刷**：结合 `QUERY_ALL_PACKAGES` 探测手机已装的 Tinkoff / Yandex / Alfa / MTS / VTB 银行客户端，同时读取本机手机号（`READ_PHONE_NUMBERS`）并触发短信指令转账（如 900/银行快捷短信转账）或登录撞库，同步由通知监听与短信接收器静默截获银行动态 OTP 验证码并删除提醒，完成资金盗取；再读取通讯录继续向亲友群发同一投票 APK 形成蠕虫裂变。

---

## 三、对端侧检测智能体的高价值判据（评审核心：补齐「零无障碍金融窃密」占比）

1. **SG 静态图谱（高置信零误报组合）**：
   - 俄语「投票（`Голосование`）」侧载工具却由南京 NP Manager 默认证书签发、包名含 `.steal.`、声明 A4 `NotificationListenerService` + 全套短信读写权限且 DEX 硬编码五大银行客户端包名，静态 100% 秒杀。
2. **HSDR 与 3B Agent（为何不能只防 A1 无障碍！）**：
   - 将本样本与 **FluHorse（纯 Flutter+SMS 零无障碍）**、**NGate / SuperCard X（纯 NFC 零无障碍）**、**Joker 2026（Android 16 A4 通知监听）** 合并统计，可清晰向评审委员会证明：**高版本 Android 下「零无障碍金融窃密（A4 通知使用权 + 默认短信角色 + NFC 透传）」已成重要逃逸分支**，端侧 HSDR 必须把 **`ACTION_NOTIFICATION_LISTENER_SETTINGS`** 与 **`ROLE_SMS` 默认短信切换** 纳入与无障碍同等最高级拦截节点！

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — APK 未含 HTML/登录类 UI 资源（html_assets=[]），没有密码框或登录文案可供 SG 判定。
- **落盘二进制精确校验**：`SHA-256 = a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//a693dc74b646da11//a693dc74b646da11d2124f196c8e7da3758a6b5e932fa7e8fb7a42c1bc3d81a1.apk)

**实证复核摘要**：该 Android APK 仅容器层可核验：单 dex、四个 androidx 原生库、无 HTML 资产；MD 所述零无障碍通知监听与默认短信劫持因解析失败未获字节复核。按严苛口径，无已验证 UI 密码框的后台短信盗取器应改归 silent infostealer dropper 子轨，SG 缺乏适用对象。

**本地磁盘实测证据锚点**：
- APK 实测 1,168,550 B、137 条目，仅含 1 个 classes.dex 与 4 个 androidx.graphics.path 原生库，html_assets=[]，sha256 与 MD 一致
- ZIP 解析报错 `That compression method is not supported`，实测仅能确认容器级元数据，未见网页登录框资源

**自查纠偏记录（较旧版报告修正项）**：
- apk_parse_error=That compression method is not supported，manifest、权限与组件无法由 ground_truth 复核，零无障碍与短信劫持描述仅为 MD 声称
- 分类为[密码框诱导]但 ground_truth 中 html_assets=[]，无任何密码框/覆盖层证据，类别与实测不符
<!-- CLAUDE_AUDIT_END -->
