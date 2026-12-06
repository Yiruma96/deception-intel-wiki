---
title: "[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马"
category: 密码框诱导
tags: [密码框诱导, Hook, Android银行木马, WebView覆盖层, 离线注入模板]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马

## 1. 事件与攻击范式概述
作为 ERMAC 家族的演进分支，Hook v3（及 2025 年变种）在获取 Android 无障碍与悬浮窗权限后，将多份本地混淆存储的 HTML/文本覆盖模板动态注入至目标银行与加密钱包应用前景之上，同步配合黑屏遮罩与远控操作窃取网银登录凭据、交易 PIN 与助记词。

## 2. 端侧检测切入点
- **SG 静态资产与权限图谱**：应用伪装为 `Chrome Update` 等系统更新器却内置多组随机命名 HTML/文本覆盖资源、无障碍服务、设备管理器与通知监听三重组件。
- **HSDR + page-tagger**：捕获目标金融应用切至前台时由非关联进程叠加的高敏 WebView/覆盖层窗口。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] Hook_ChromeUpdate_bba4e2c4]] — 2025-01-10 捕获的 Hook v3 银行木马（5.04 MB，伪装 `Chrome Update`），压低 `targetSdk=28` 并加壳隐藏全部 DEX 调用，但在 `assets/` 内保留 7 个随机命名的本地 HTML/文本覆盖注入模板，同时声明无障碍+设备管理器+通知监听三件套。
- [[[sample] Hook_GrabWeChatFakeSettings_aea84ebd]] — 2024 年真机 UTG 实测 Hook 样本，盗用微信包名 `com.tencent.mm` 且设 10 个大厂桌面变脸别名，主界面仅放单空格 `TextView(" ")`，以 `type=2006` 悬浮窗加载内嵌 Base64 高仿系统 `DOWNLOADED SERVICES`（含 Switch Access/TalkBack/OFF）假设置页死循环逼开 `GrabAssistService`。
