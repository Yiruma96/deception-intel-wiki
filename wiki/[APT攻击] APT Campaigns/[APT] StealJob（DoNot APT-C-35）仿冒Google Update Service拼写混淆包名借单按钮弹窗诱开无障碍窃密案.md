---
title: "[APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案"
category: "[APT攻击] APT Campaigns"
date: "2026-12-06"
tags: ["APT攻击", "DoNot Team", "APT-C-35", "StealJob", "高危权限诱导", "无障碍服务", "包名拼写混淆", "隐藏桌面图标", "在野样本"]
family: "StealJob"
apt_group: "DoNot Team (APT-C-35)"
platform: "Android"
---

# [APT] StealJob（DoNot APT-C-35）仿冒 Google Update Service 拼写混淆包名借单按钮弹窗诱开无障碍窃密案

## 1. APT 行动背景与归因
**StealJob** 是 360 威胁情报中心披露归因于南亚高级持续性威胁组织 **DoNot Team（APT-C-35）** 的定向 Android 间谍软件武器库成员。与该组织惯用的安全聊天软件鱼叉钓鱼（如 `cf590127` 零界面隐身型与 `f9a6a5e8` 假卸载诱饵型）形成战术互补，StealJob 直接冒用系统级更新组件 `Google Update Service` 与拼写混淆包名 `com.update.gooqle`（字母 `q` 冒充 `g`），面向高价值定向目标快速攫取短信、通话记录、联系人、麦克风录音、定位及全屏无障碍文本采集能力。

## 2. 界面诱骗与反排查设计特征
1. **包名形近字 + 三位一体品牌伪装**：桌面显示名、无障碍服务 `android:label` 与系统设置说明 `android:description` 三者全部设为 `"Google Update Service"`，代码包名 `com.jgoogle.android.gservicekns` 与安装器包名 `com.update.gooqle` 双重仿冒 Google 官方更新服务。
2. **冷启动不可取消单按钮强阻断**：进入 `MainActivity.onCreate` 立即校验 `Settings.Secure.enabled_accessibility_services`，未授权则硬编码弹出 `setCancelable(false)` 且仅有单个 `Ok` 按钮的原生 `AlertDialog`，胁迫用户前往系统无障碍列表开启 `ninere` 全局读屏服务。
3. **拒权/退出即自毁桌面入口**：一旦用户按返回键或销毁 Activity，`onBackPressed` / `onDestroy` 立即调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED)` 并发送 `UNINSTALL_SHORTCUT` 广播抹除桌面图标，阻止受害者复查或撤权；真机 UTG 实测拒绝后界面直接陷入空白 `MainActivity` 滞留态（`TRAPPED_ON_LURE_SCREEN`）。

## 3. 公开参考来源
- 360 Threat Intelligence Center (2019): *StealJob: New Android Malware Used by DoNot APT Group* (`hxxps://ti[.]360[.]net/blog/articles/stealjob-new-android-malware-used-by-donot-apt-group-en/`)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Boogr_SikhNet_ForgedBrianActonWhatsAppCert_SamsungDecoy_9ef7031c|[sample] APT_Boogr_SikhNet_ForgedBrianActonWhatsAppCert_SamsungDecoy_9ef7031c（定向间谍实样Sikh Net：复用伪造WhatsApp联合创始人Brian Acton证书与Wave 27 DoNot APT同私钥+内嵌16类三星更新诱饵包+静默全局键录）]]（`sha256:9ef7031c2167` · 本地实样已落盘）
- [[samples/[sample] APT_DoNot_StealJobGoogieTyposquat_b59675f6|[sample] APT_DoNot_StealJobGoogieTyposquat_b59675f6（南亚DoNot APT-C-35 StealJob包名拼写混淆实样：googie.comhm.carier以i替l冒充Google Play Services全量窃密）]]（`sha256:b59675f67358` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_DoNot_BrianActonWhatsAppCert_920f18c5|[sample] APT_DoNot_BrianActonWhatsAppCert_920f18c5（南亚DoNot APT-C-35实样：证书竟盗用WhatsApp创始人Brian Acton名义签发Google Play Services静默键录木马）]]（`sha256:920f18c5ffb5` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_DoNot_InstantAppsSingleBtn_89209624|[sample] APT_DoNot_InstantAppsSingleBtn_89209624（南亚DoNot APT-C-35实样：冒用Google Play Services Instant Apps单按钮逼开跨应用键录无障碍）]]（`sha256:89209624cd35` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_DoNot_HaldiramGooglePlaySpoof_5e8f9569|[sample] APT_DoNot_HaldiramGooglePlaySpoof_5e8f9569（南亚DoNot APT-C-35实样：印度零食品牌Haldiram证书签发Google Play Service伪装体+获权自删快捷方式）]]（`sha256:5e8f956911ea` · 本地APK与审计目录已落盘）
- [StealJob / DoNot APT-C-35 (`com.update.gooqle` / `d86e5400`) — 包名形近字仿冒Google更新单按钮弹窗与拒权自隐身实测逆向](samples/[sample]%20StealJob_com.update.gooqle_d86e5400.md)
- [[[sample] APT_StealJob_FakeAutoUninstallTrap_745fdbf7]] — **DoNot APT-C-35 StealJob** 心理陷阱教科书样本（`com.update.android.v2.test3`，`Update Service`）：冷启动先演 3.5 秒 `Checking <机型> Compatibility` 假兼容检测，再原地变脸逼开无障碍，返回后一律弹出**“机型不支持、正在自动卸载”**假界面并在 2 秒后隐藏桌面图标，令受害者深信已卸载实则无障碍持续后台窃密。
