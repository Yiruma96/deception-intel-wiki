---
title: "[APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动"
category: APT攻击
tags:
  - APT
  - Telegram
  - Android
  - MediaProjection
  - Kodular
---

# [APT] 木马化Telegram官方包名与区域定向Kodular间谍应用的免无障碍静默窃密行动

## 事件概述

多起定向移动监控行动绕过传统“申请无障碍服务”路径，直接重打包完整 `org.telegram.messenger` 客户端（零 Manifest 无障碍声明，却植入 `MediaProjection` 录屏、设备管理员改密与动态 DEX 加载）或借助 `AppInventor/Kodular` 低代码平台封装仅 5 项权限的区域敏感社群诱饵应用，规避常规高权限模型检测。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Boogr_SystemUpdate_AndroidService_WhatsAppMessengerSpy_96de80ed|[sample] APT_Boogr_SystemUpdate_AndroidService_WhatsAppMessengerSpy_96de80ed（定向IM间谍实样System Update：泄露AOSP密钥+中性无描述Android Service+冷启动仅推电池白名单并隐标+专职窃取WhatsApp与Messenger聊天）]]（`sha256:96de80ed5ff6` · 本地实样已落盘）
- [[samples/[sample] APT_Targeted_ExMuslimsKerala_5Perm_3d1ef5f0|[sample] APT_Targeted_ExMuslimsKerala_5Perm_3d1ef5f0（南亚宗教社群定向5权限Kodular低代码间谍实样ExMuslims of Kerala：零无障碍+动态DEX+覆盖层+JS桥）]]（`sha256:3d1ef5f0be8b` · 本地实样已落盘）
- [[samples/[sample] APT_TrojanTelegram_89MB_MediaProj_4f2de912|[sample] APT_TrojanTelegram_89MB_MediaProj_4f2de912（89.9MB重打包官方包名org.telegram.messenger：零无障碍声明+MediaProjection录屏+设备管理改密+动态DEX）]]（`sha256:4f2de912db0b` · 本地实样已落盘）
