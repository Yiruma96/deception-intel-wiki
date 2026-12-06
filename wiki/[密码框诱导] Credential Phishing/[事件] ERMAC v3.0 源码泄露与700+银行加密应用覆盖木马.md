---
title: "[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马"
category: "密码框诱导"
hop: "Hop 22A"
active_period: "2024–2025"
region: "全球多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 22A"
---

# [事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：ERMAC MaaS 团伙

## 一、事件核心摘要

Hunt.io 披露 ERMAC v3.0 源码包（`Ermac 3.0.zip`）泄露细节，该 MaaS 银行木马内置针对 700 余款全球银行与加密货币应用的 HTML 覆盖钓鱼模板，典型伪装包名如 `com.amazon.zzz`。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒知名应用侧载：打包为 `com.amazon.zzz` 等仿冒购物或系统更新 APK 诱导安装。
- 2. 无障碍与通知窃听：诱导开启无障碍服务并拦截短信 OTP、通知栏验证码及加密货币钱包助记词。
- 3. 700+ 应用动态覆盖：监测前台包名，在受害者打开目标银行/交易所 App 时覆盖高仿 WebView 登录页。
- 4. 自动化回传与盗转：将捕获的账密、卡号与二次验证码加密回传至管理面板实施快速盗刷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 源码包：`Ermac 3.0.zip`（SHA-256: `175d4adc5fc0b0d8eb4b7d93b6f9694e4a3089e4ed4c59a2828d0667a9992aaa`）；典型包名：`com.amazon.zzz`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控前台银行 App 被第三方非白名单进程的 `SYSTEM_ALERT_WINDOW` / WebView 覆盖；page-tagger: 识别内嵌银行登录表单的高仿 HTML 覆盖层。

## 五、一手权威信源

- [ERMAC v3 Banking Trojan Source Code Leak - Hunt.io](https://hunt.io/blog/ermac-v3-banking-trojan-source-code-leak)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Ermac_GoogleChrome_11Aliases_BlackScreen_38Perm_c5996e7a|Android Ermac 仿 Google Chrome 银行覆盖木马（38 权限 + 11 桌面入口别名 + 屏幕亮度归零黑屏掩护实样）]]（`c5996e7a701f`，`Android`，永久落盘验证）
- [[samples/[sample] Android_EventBot_12PermFlashUpdateTTF_07897d02|[sample] Android_EventBot_12PermFlashUpdateTTF_07897d02（EventBot 12权限Flash Update：15秒TYPE_SYSTEM_ALERT循环+RC4伪字体载荷+获权自动点击电池豁免）]]（`sha256:07897d02689c` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TeaBot_BookReader1_2MBPacked_4067054f|[sample] Android_TeaBot_BookReader1_2MBPacked_4067054f（TeaBot 18权限电子书马甲BookReader：1.2MB加密载荷+随机大小写组件FkaANaoAwiNapL0~L16）]]（`sha256:4067054f202c` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TeaBot_TinkerHotPatchQR_8856ac19|[sample] Android_TeaBot_TinkerHotPatchQR_8856ac19（TeaBot/Anatsa 17权限二维码插件：滥用微信Tinker热修复框架加载加密银行DEX+南京NP证书+空标签无障碍）]]（`sha256:8856ac19f179` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_TeaBot_PDFOCR_BiometricNotif_93880cd3|[sample] Android_TeaBot_PDFOCR_BiometricNotif_93880cd3（TeaBot/Anatsa假PDF文字识别插件：南京NP证书+生物识别+锁屏PIN+通知监听+无障碍五维窃密）]]（`sha256:93880cd38abf` · 本地实样已落盘）
- [[samples/[sample] Android_Ermac_6MBEncryptedQRScanner_fd7e7e23|[sample] Android_Ermac_6MBEncryptedQRScanner_fd7e7e23（ERMAC 6.2MB加密资产二维码马甲QR CreatorScanner：AOSP测试密钥+DexClassLoader反射藏诱导链）]]（`sha256:fd7e7e23db5f` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_EventBot_ItalianPEC2003Overlay_64b9f199|[sample] Android_EventBot_ItalianPEC2003Overlay_64b9f199（EventBot意大利法定邮箱PEC马甲：TYPE_SYSTEM_ALERT 2003悬浮HTML教程+获权即半透明全屏覆盖）]]（`sha256:64b9f19911c2` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_EventBot_FontTTFPayload12Perm_80854d5c|[sample] Android_EventBot_FontTTFPayload12Perm_80854d5c（EventBot 12权限金融窃密木马：RC4载荷伪装assets/fonts/default.ttf+15秒循环系统级弹窗）]]（`sha256:80854d5c3571` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Escobar_EmptyHTMLTrigger_a9d1561e|[sample] Android_Escobar_EmptyHTMLTrigger_a9d1561e（2022 Escobar/Aberebot伪装McAfee：字符串拼接绕静检+空HTML页面信号触发跳转无障碍）]]（`sha256:a9d1561ed0d2` · 本地APK与审计目录已落盘）

- [`[sample] Ermac_nusku.ermacv2.apk_7a4238fc.md`](./samples/%5Bsample%5D%20Ermac_nusku.ermacv2.apk_7a4238fc.md) — 2024 实测样本 + 真机 UTG 双证（10 大巨头品牌休眠 `activity-alias` 动态图标顶替 + Base64 30 语种假系统无障碍列表 HTML 借 `TYPE_APPLICATION_OVERLAY=2038` 压栈 + 锁死 `onBackPressed` 与拒权 `+2.0s` 反拽 `RELAUNCHED_A11Y_SETTINGS`）
- [`[sample] Ermac_com.tencent.mm_14b00535.md`](./samples/%5Bsample%5D%20Ermac_com.tencent.mm_14b00535.md) — 2024-11 全栈高危实测（盗用微信包名 + 10 大巨头品牌入口全部 `enabled="true"` + **16 项 DEX API** 全命中含 USSD 呼叫转移/MediaProjection/VirtualDisplay + 加密钱包与 Google 密码库靶点）
- [Ermac (`com.gejalevubakupa.sugi` / `32e4dee5`) — 伪造isAccessibilityTool=true绕过受限设置与36语种高仿Chrome更新悬浮窗实测逆向](samples/[sample]%20Ermac_com.gejalevubakupa.sugi_32e4dee5.md)
- [Ermac (`com.rekezapayojekubu.kebi` / `ae502f67`) — 2024-05 15项全栈DEX劫持API+伪造isAccessibilityTool与11入口HookAPP实测逆向](samples/[sample]%20Ermac_com.rekezapayojekubu.kebi_ae502f67.md)
- [[[sample] EventBot_MSWordType2003Loop_b57d2cef]] — 原始构建包名直白保留 `com.example.eventbot` 的 **EventBot** 实测样本（冒充 `Microsoft Word`），冷启动立即 `finish()` 转由后台 `while(true)` 线程每 15 秒弹起 `setCancelable(false)` 且 `setType(2003)` 的系统悬浮 WebView 强逼开启无障碍。
