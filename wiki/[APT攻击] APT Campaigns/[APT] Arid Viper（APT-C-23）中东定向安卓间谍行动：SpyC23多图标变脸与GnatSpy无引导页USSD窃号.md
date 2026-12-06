---
title: "[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号"
category: APT攻击
tags: [APT攻击, APT-C-23, AridViper, SpyC23, GnatSpy, 私用区Unicode, 国产OEM自启, USSD窃号]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号

## 1. 威胁背景与活动脉络
中东活跃 APT 组织 **Arid Viper（APT-C-23）** 旗下 `SpyC23` 与 `GnatSpy` 长期通过伪造安全版 Telegram、Facebook 更新与交友应用定向渗透中东目标：`SpyC23` 集 7 个动态变脸图标、私用区字符 `U+FFF8` 隐名及小米/华为/荣耀自启深链于一体；`GnatSpy` 则在应用内不放任何引导页，把诱导语直接写入系统无障碍描述并静默截获 `com.android.phone` USSD 弹窗窃取本机号码。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_SpyC23_PUAInvisibleAliasPrivacyCenter_2ed77be5|[sample] APT_SpyC23_PUAInvisibleAliasPrivacyCenter_2ed77be5（APT-C-23中东间谍SpyC23：Settings/PureTalk三重错位+别名植入不可见字符U+FFF8+Privacy Center偷USSD）]]（`sha256:2ed77be505cd` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_SpyC23_PureTalk7AliasPrivacyCenter_54f2aa69|[sample] APT_SpyC23_PureTalk7AliasPrivacyCenter_54f2aa69（APT-C-23中东间谍SpyC23：PureTalk/Google Play for Atom 7别名变脸+Privacy Center偷USSD）]]（`sha256:54f2aa690954` · 本地APK与审计目录已落盘）
- [[samples/[sample] APT_SpyC23_GoogleViolatesPrivacy_540bbe4d|[sample] APT_SpyC23_GoogleViolatesPrivacy_540bbe4d（APT-C-23中东间谍SpyC23：以Google侵犯隐私反向话术诱导关Play Protect+自称Google应用逼开Enable Protection）]]（`sha256:540bbe4d507b` · 本地APK与审计目录已落盘）
- [[[sample] APT_SpyC23_PUA_UFFF8_OEMAutostart_7d3a00c9]] — 中东 **APT-C-23（Arid Viper）SpyC23** 实测样本（`com.telegram.safe`），伪装 `Telegram` / `Google Play services for Edge`，内置 7 个随机切换系统图标别名（Wi-Fi/Bixby/设置/透明等）、采用私用区字符 **`U+FFF8`** 制造隐名，并以 5 个不可取消弹窗配小米/华为/荣耀自启页强推开启名为 `Privacy Center` 的无障碍服务。
- [[[sample] APT_GnatSpy_FakebookUSSDA11y_5de5b948]] — **Arid Viper GnatSpy** 实测样本（包名直白命名 `com.fakebook`），应用、入口与无障碍描述呈现“App System Installer / Facebook / MeetMe App”三重割裂，应用内零无障碍教学页，把诱导语 `Turn on this service for free using MeetMe App` 埋入系统列表描述，获权后截获 USSD 弹窗窃取本机号码并自动按 BACK 隐藏。
- [[[sample] APT_GnatSpy_FacebookUpdatePhoneUSSD_91b3eeb8]] — 同期 **GnatSpy** 变体（`com.facebookupdate`，`Facebook Update`，伪造 `© 2017–2018 Facebook Inc.` 版权与 Messenger/Instagram/WhatsApp 假更新弹窗），拒权即弹不可取消 Snackbar 持续逼权，借系统无障碍说明宣称“为免费使用 Facebook 应开启”，实则专听 `com.android.phone` 窃取本机号码。
