---
title: "[事件] FluBot 全球假快递与语音信箱短信蠕虫木马及11国联合捣毁案"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2020-12 – 2022-05（Europol 11 国捣毁）"
region: "西班牙、芬兰、欧洲多国、澳大利亚与美国"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] FluBot 全球假快递与语音信箱短信蠕虫木马及11国联合捣毁案

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2020-12 – 2022-05（Europol 11 国捣毁） ｜ **主要波及地区**：西班牙、芬兰、欧洲多国、澳大利亚与美国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：FluBot 跨境短信蠕虫团伙

## 一、事件核心摘要

欧洲刑警组织（Europol）联合荷兰等 11 国警方捣毁的史诗级 Android 短信蠕虫 FluBot，借假快递包裹追踪与假语音信箱短信诱导侧载安装，滥用无障碍权限窃取网银与加密凭据，并读取全量通讯录自动群发钓鱼短信形成跨国指数级裂变。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假快递/语音信箱短信引流：向手机群发“追踪包裹/收听语音留言”链接，诱导侧载恶意 APK。
- 2. 无障碍提权与禁用防护：安装后索取无障碍权限，自动禁用系统安全防护并阻断用户卸载。
- 3. 窃取金融与加密凭据：监听银行与加密应用输入，收割网银登录信息与动态验证码。
- 4. 通讯录蠕虫病毒扩散：窃取全量通讯录并由受害者手机自动向所有联系人继续群发恶意链接。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 端侧典型症状：点击桌面图标无响应、尝试卸载报错、手机异常群发海量国际/本地快递短信。

## 四、一手权威报告逐字原话

> The malware was installed via text messages which asked Android users to click a link and install an application to track to a package delivery or listen to a fake voice mail message.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截非默认短信应用在后台高频调用 `SmsManager.sendTextMessage` 向通讯录群发含短链短信。

## 六、一手权威信源

- [Takedown of SMS-based FluBot spyware infecting Android phones - Europol](https://www.europol.europa.eu/media-press/newsroom/news/takedown-of-sms-based-flubot-spyware-infecting-android-phones)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_FluBot_Voicemail86_HijacksWiFiMasterKeyPkg_df5944f9|[sample] Android_FluBot_Voicemail86_HijacksWiFiMasterKeyPkg_df5944f9（FluBot语音信箱木马Voicemail86.apk：跨界盗用国产WiFi万能钥匙包名com.snda.wifilocating+16权限+改密与WebView覆盖）]]（`sha256:df5944f91906` · 本地实样已落盘）

- [`[sample] FluBot_com.sina.weibo_a778818c.md`](./samples/%5Bsample%5D%20FluBot_com.sina.weibo_a778818c.md) — 静态拆包 + 真机 UTG 双证（盗用新浪微博包名 + 34 个 Weex 噪声资源 + AOSP 测试密钥 + 878 KB `Zw6IGlco.ppt` 加密二阶段 + 真机解密 `Action Required` 弹窗与 `RELAUNCHED_LURE_DIALOG` 拒权死循环）
