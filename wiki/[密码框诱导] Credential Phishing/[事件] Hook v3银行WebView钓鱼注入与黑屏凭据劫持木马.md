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
- [[[sample] Hook_BBVA4BlockHomeBack_bc0b22a2]] — 2024 年真机 UTG 实测西班牙银行 Hook 样本（`BBVA`），刻意在无障碍服务名加数字后缀 `BBVA4` 规避“应用名=服务名”规则，屏蔽返回键与主页键强逼授权，并内置 11 个主流大厂变脸别名，获权后自动拉起真实银行 App 实施读屏代点与凭据覆盖。
- [[[sample] Hook_GooglecomContacts_c5c5a99f]] — 2024 年真机 UTG 实测 Hook 变体（桌面 `Googlecom`，11 个大厂动态别名），无障碍服务名冒充系统通讯录 `Contacts` 且描述诱导“若已开启请先关再开”，以 `type=2006` 悬浮窗加载远端 Base64 HTML 遮罩配合 `PendingIntent` 自启死循环逼权。
- [[[sample] Hook_TikTok18NonFocusable_9f17fc20]] — 2024 年真机 UTG 实测成人社工主题 Hook 样本（`tiktok+18`），纯空白界面直跳 `ACCESSIBILITY_SETTINGS` 并在系统设置页上方叠加不可聚焦（点击穿透）WebView 浮层配合 2 秒死循环逼权，内建 10 余款社交/Google 桌面图标别名。
- [[[sample] Hook_AccessibilityLabel13Alias_d37a1745]] — 2024 年真机 UTG 实测 Hook 样本（`HOOK`），直接把无障碍服务命名为系统通用词 **`Accessibility`** 混淆视听，内置多达 **13 个**默认禁用品牌图标别名，冷启动将主界面替换为单空格 `TextView` 后以全屏 JS 浮层与 2–3 秒 `PendingIntent` 强逼开启。
- [[[sample] Hook_FlexTV_JSBridgeOnData_ef9c1ee9]] — 2024 年真机 UTG 实测 Hook 样本（`FlexTV` 影视壳），主入口为透明单空格页，借本地 HTML 与 `Android.onData` JS 桥拉起系统无障碍页并叠加悬浮 WebView 引导条、2 秒死循环重跳，内含 Facebook/Google/WhatsApp 等多品牌变脸别名。
