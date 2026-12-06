---
title: "[事件] BlackRock 覆盖337款社交约会与金融应用Android木马"
category: "密码框诱导"
hop: "Hop 23A"
active_period: "2020–2024"
region: "欧美及全球多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 23A"
---

# [事件] BlackRock 覆盖337款社交约会与金融应用Android木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2020–2024 ｜ **主要波及地区**：欧美及全球多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：BlackRock（基于 Xerxes/LokiBot 源码）

## 一、事件核心摘要

ThreatFabric 披露的 BlackRock 打破传统银行木马仅盯金融 App 的局限，将钓鱼覆盖目标扩大至 337 款应用（含 111 款社交、通信与约会类 App 如 Tinder、Grindr、WhatsApp），借“绑定信用卡验证身份”大规模收割支付卡。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假 Google 更新分发：通过第三方站点以假 Google Update APK 形式传播。
- 2. 隐藏图标与自保：获取无障碍权限后隐藏桌面图标，并在用户打开杀软时强制返回主屏。
- 3. 337 应用泛化覆盖：在受害者使用社交、购物或约会 App 时弹出钓鱼层要求输入账密及信用卡信息。
- 4. 屏蔽通知与窃取 OTP：拦截短信验证码并外传所有捕获凭据至 C2。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 目标规模：337 款应用（其中 111 款为非金融类社交/约会/通信 App）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 将覆盖层防劫持保护清单从金融 App 扩展至高频社交与约会应用。

## 五、一手权威信源

- [BlackRock: The Trojan That Wanted to Get Them All - ThreatFabric](https://www.threatfabric.com/blogs/blackrock_the_trojan_that_wanted_to_get_them_all)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_BlackRock_Install_19Perms_AccesServiceResetPwd_cb3bc745|[sample] Android_BlackRock_Install_19Perms_AccesServiceResetPwd_cb3bc745（BlackRock 337应用覆盖木马实样Install：19权限+三英文词包名leg.tilt.rocket+无障碍AccesService+黑屏改密）]]（`sha256:cb3bc74583a9` · 本地实样已落盘）
- [[samples/[sample] Android_Cerberus_RawPkgLabelWhatsApp_e43ef02e|[sample] Android_Cerberus_RawPkgLabelWhatsApp_e43ef02e（Cerberus 18权限加壳样本：直接将包名字符串com.whatsapp设为可见桌面名与无障碍标签）]]（`sha256:e43ef02e91e3` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Cerberus_XiaomiRC4Loop_6291192d|[sample] Android_Cerberus_XiaomiRC4Loop_6291192d（Cerberus面向小米设备RC4加密WebView样本Google/Update：导出服务1秒死循环重拉+防撤权）]]（`sha256:6291192d0c2f` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Anubis_GoogleStartProtect700ms_88eb93c0|[sample] Android_Anubis_GoogleStartProtect700ms_88eb93c0（Anubis银行木马Uber外壳：一词之差伪造Google Start Protect+700ms不可逃逸重跳循环）]]（`sha256:88eb93c07cfb` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Cerberus_40LangFakeSettings_3ef8349d|[sample] Android_Cerberus_40LangFakeSettings_3ef8349d（Cerberus银行变种GTA V/Google update：40余国高仿系统无障碍HTML+1秒死循环重跳+仿Gmail钓鱼）]]（`sha256:3ef8349d4b71` · 本地APK与审计目录已落盘）

- [`[sample] BlackRock_onpekpikylb_81fda9ff.md`](./samples/%5Bsample%5D%20BlackRock_onpekpikylb_81fda9ff.md) — 静态拆包 + 真机 UTG 实测（自研 DEX 加密壳 + 空白描述 `Google Update` 1 步直跳无障碍 + `excludeFromRecents` 空标签 `Inject`/`InjectCC` 覆盖容器 + 本地明文 `assets/android/index.html` 与 `js/cards.i18n.js` 信用卡/Verified by Visa 3DS 密码采集表单）
- [[[sample] BlackRock_SberbankInject_a25bf4bd]] — 2024 年真机 UTG 实测 BlackRock 样本（外壳 `Flash Player`），经 DexGuard 运行期解密业务逻辑，包内明文携带俄罗斯联邦储蓄银行（ПАО Сбербанк）协议页与银行卡/CVC 窃取 HTML，并设空标签透明 `Inject`/`InjectCC` 覆盖 Activity。
