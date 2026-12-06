---
title: "[sample] ERMAC/Hook（2024-11 变体）盗用微信包名全开 10 巨头桌面图标与 16 项全栈窃密 API 实测逆向（com.tencent.mm / 14b00535）"
type: sample-analysis
category: 密码框诱导
family: ERMAC / Hook
platform: Android
sha256: 14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5
package: com.tencent.mm
app_name: "Canlı Show İfşa"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "../[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
attack_surface: Android_Overlay_PasswordBox_And_FullRAT
coercion_mechanisms: [adult_live_bait, ten_brand_active_aliases, single_space_device_admin_label]
evasion_techniques: [wechat_package_hijack, sixteen_dex_api_full_stack, av_killer_targeting, self_signed_beijing_cert]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, ERMAC, Hook, Android, 密码框诱导, 盗用微信包名, 10品牌同时启用, 16项全栈窃密API, 加密钱包窃取, 呼叫转移USSD, 2024样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\14b005352c07490b\\14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：ERMAC / Hook 2024-11 变体（`com.tencent.mm` / `Canlı Show İfşa` / `14b00535`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/14b005352c07490b/14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\14b005352c07490b\14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.apk`)
> - 加密归档包：[14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2024 年 11 月捕获的 ERMAC/Hook 融合全栈高危明文变体（单包检出高达 16 项 DEX 高危行为 API，创当前在野 APK 能力密度新高！）**。样本呈现出极端的「跨地域黑产组装特征」：包名盗用国民级应用微信 **`com.tencent.mm`**，证书签发自虚构北京主体（`CN=Hao Wang, O=Rhythm, L=beijing, C=china`），外壳却面向土耳其色情诱饵 **`Canlı Show İfşa`**（直播隐私泄露视频）；更反常的是，与此前 `7a4238fc` 把 10 个大厂图标设为休眠不同，本样本在 Manifest 中把 **`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram` 全部 10 个巨头 `launcher_activity` 同时设为 `enabled="true"`**，且将设备管理器 `label` 设为单空格 `' '` 隐身；功能层集齐 **手势注入、无障碍覆盖层、`MediaProjection` 录屏、`VirtualDisplay`、`VpnService`、USSD 呼叫转移、默认短信劫持、锁屏 PIN 探测、剪贴板读写（`READ_CLIPS`/`WRITE_CLIPS`）**，目标直指 **Google 账号密码库（`passwords.google.com` / `accounts.google.com/_/signin/challenge`）、Trust Wallet、Bitcoin/Mycelium/Samourai 加密钱包、Telegram**，甚至包含对抗杀毒软件 `com.k7computing.android.security` 的模块。

---

## 一、样本元数据与 16 项全栈能力核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `14b005352c07490b3689ac4eb187eb68d2b50cd135e57e1bca2f3469b10e2dd5` |
| **家族 / 捕获时间** | ERMAC / Hook（MalwareBazaar `2024-11-02 20:28:47`，2,922,654 字节） |
| **包名 / 显示名** | **`com.tencent.mm`**（盗用微信官方包名）/ `Canlı Show İfşa`（主入口 `com.tencent.mm.retovasewenepo`） |
| **签名证书（非官方北京自签）** | `CN=Hao Wang, OU=Rhythm, O=Rhythm, L=beijing, ST=beijing, C=china`（SHA-256: `FC:21:1B:D2:36:38:D4:C8...`，有效期 `2024-10-22` 至 `2049-10-16`） |
| **全开启 10 品牌桌面入口** | `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`（**全部 `enabled="true"`**） |
| **三大特权服务** | `AccessibilityService`（`label="Canlı Show İfşa"`）、`DeviceAdminReceiver`（`com.kapotewovefokuge...lure`，**单空格 `label=" "`**）、`NotificationListenerService` |
| **16 项 DEX 高危行为 API（全命中）** | `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`mediaprojection_capture`、`virtual_display`、`vpn_service_prepare`、`call_forwarding_ussd`、`default_sms_change`、`role_sms_default`、`device_admin_lock`、`keyguard_pin_check`、`notif_listener_jump`、`webview_js_interface` |
| **明确加密钱包/账号靶点与 C2（已去活）** | C2 `hxxp://154[.]216[.]20[.]57:3434`；目标包：`com.wallet.crypto.trustapp`、`com.bitcoin.mwallet`、`com.mycelium.wallet`、`com.samourai.wallet`、`org.telegram.messenger`、`com.k7computing.android.security`；目标账号端点：`accounts.google.com/_/signin/challenge`、`passwords.google.com`、`pay.google.com` |

---

## 二、色情诱饵 → 全栈三权自授 → 账号/加密钱包/剪贴板收割链路

1. **直播桃色视频社工侧载 + 微信包名掩护**：以 `Canlı Show İfşa` 诱导土耳其用户下载 APK，盗用 `com.tencent.mm` 包名规避粗糙包名白名单。
2. **无障碍联锁设备管理（单空格隐身）与通知监听**：诱导开启无障碍后，由 `ActivityAdmin activateDeviceAdmin` 自动激活单空格无名设备管理器防卸载，并同步夺取默认短信角色（`role_sms_default`）、通知使用权（`notif_listener_jump`）与剪贴板读写权（`READ_CLIPS / WRITE_CLIPS`）。
3. **四重凭据收割手段并发**：
   - ① **`TYPE_ACCESSIBILITY_OVERLAY` + `WebView` 密码框覆盖**：劫持 Google 登录挑战页（`signin/challenge`）、`passwords.google.com` 与本地银行 App；
   - ② **加密钱包助记词直接节点刮取**：精准监控 Trust Wallet、Bitcoin Wallet、Mycelium、Samourai 前台活动提取 12/24 词助记词；
   - ③ **隐藏虚拟屏幕（`VirtualDisplay`）+ `MediaProjection` 实时 VNC** 实施后台资金转账；
   - ④ **USSD 呼叫转移（`call_forwarding_ussd`）+ 短信劫持** 拦截语音与短信双因子认证码。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（三条零误报直接秒杀规则）**：
   - `package == "com.tencent.mm"` 却由非腾讯自签证书签发；
   - Manifest 同时将 `≥ 5` 个互不相关的巨头品牌（Facebook/WhatsApp/TikTok/Telegram/Chrome/Google Play）声明为 **`enabled="true"`** 启动入口；
   - `DeviceAdminReceiver` 使用单空格 `label=" "` 视觉隐身且单包命中 `≥ 12` 项核心远控/覆盖层/USSD/录屏 API。
2. **HSDR 与 3B Agent**：针对 `passwords.google.com` 与加密钱包前台切换瞬间的 `TYPE_ACCESSIBILITY_OVERLAY` 覆盖与剪贴板高频读取实施强阻断。
