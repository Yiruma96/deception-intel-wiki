---
title: "[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "土耳其、拉美（阿根廷等）及全球"
date: "2025-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒iNat TV流媒体平台、虚假挖矿或税务政务应用的钓鱼网页下载恶意APK，并在应用引导界面被话术诱导开启无障碍权限，导致攻击者借WebSocket实时控屏、解锁设备并注入覆盖层窃取网银与加密钱包凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：土耳其、拉美（阿根廷等）及全球 ｜ **时间**：`2025-02`
- **核心摘要**：2025年2月Cyble披露恶意软件即服务安卓远控BTMOB RAT，借假流媒体、挖矿及政务钓鱼页诱装，滥用无障碍服务实现设备解锁、键盘记录与覆盖层注入，经WebSocket实时控屏窃取网银与加密资产。

## 2. 端侧用户诱导行为链（四步法）

1. 仿冒流媒体或税务政务钓鱼页诱导下载恶意APK → 2. 应用内界面话术诱骗用户开启Android无障碍服务 → 3. 建立WebSocket远控通道实现实时屏幕共享与键盘记录 → 4. 借无障碍解锁设备并注入网页覆盖层窃取网银与钱包凭据

## 3. 一手通报与诱骗话术原话

> The malware abuses Android's Accessibility Service to unlock devices, log keystrokes, and automate credential theft through injections.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应在钓鱼网站下载的未知APK请求无障碍与屏幕共享权限时自动拦截，并阻断异常WebSocket后台控屏行为。

## 5. 一手核验信源

1. [Cyble: BTMOB RAT: Newly Discovered Android Malware Spreading via Phishing Sites](https://cyble.com/blog/btmob-rat-newly-discovered-android-malware/)
2. [ESET: BTMOB: A stealthy RAT burrowing deep into Android devices](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/btmob-stealthy-rat-burrowing-deep-android-devices/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] BTMob_CineTV_bbc1809a]] — 2026-12-02 最新 BTMob 样本（SDK 34，9.6 MB），伪装免费影视应用 `Cine TV` 并夹带大量音视频开源许可证文件膨胀伪装，同时声明无障碍服务、`DomainBlockerVpnService`、`FOREGROUND_SERVICE_MEDIA_PROJECTION` 并通过 `InMemoryDexClassLoader` 内存解密加载真实远控核心。
- [[[sample] BTMobRat_HomoglyphDropper_65889230]] — 2026-12-02 捕获的 SDK 35 极简一阶段释放器（17.5 MB），劫持知名清理软件包名 `com.cleanmaster.mguard`，用西里尔+科普特同形字母拼出 `'сіⲛе тѵ'`（视觉同 `Cine TV`），清单零无障碍、仅 6 项权限，专借 `REQUEST_INSTALL_PACKAGES` + `InMemoryDexClassLoader` 绕过 Android 15 受限设置静默投放二阶段无障碍木马。
- [[[sample] BTMob_217ZeroWidth_c7944bda]] — 14.5 MB 葡语“航班提醒” BTMob 样本（`com.iit.nonfinding`），在仅 14 个可见字母的应用名 `alerta de voos` 字符缝隙中暴力插入 **217 个零宽字符（`U+200B`/`U+200C`）**，全清单仅 11 权限且无无障碍声明，却在 DEX 中残留 `type_accessibility_overlay` 与 `a11y_find_by_id`。
- [[[sample] BTMobRat_NotificacoesSDK34_2320b50f]] — SDK 34 葡语全栈远控 BTMobRat 样本（`com.infoworks.notificationhub`），桌面直接冒充系统 `Notificações`（通知中心），采用调试证书签名、申请 40 项权限，DEX 一次性明文命中零亮度黑屏、录屏、虚拟显示、手势派发与锁屏检测全部 10 项控屏 API。
