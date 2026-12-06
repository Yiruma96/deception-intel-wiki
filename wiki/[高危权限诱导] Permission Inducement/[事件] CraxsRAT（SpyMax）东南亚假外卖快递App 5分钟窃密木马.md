---
title: "[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2024"
region: "马来西亚及亚太地区"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024 ｜ **主要波及地区**：马来西亚及亚太地区 ｜ **目标端侧**：Android ｜ **关联组织/家族**：CraxsRAT 商业远控使用者

## 一、事件核心摘要

Group-IB 披露 CraxsRAT 在马来西亚及亚太地区借虚假快递、外卖或清洁服务广告大肆传播，受害者安装恶意 APK（如 `com.vdd.weddebum900k`）后仅需 5 分钟即遭凭据窃取、20 分钟内银行账户被清空。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 社媒低价服务广告引流：在 Facebook/Instagram 投放低价家政、外卖或快递广告，诱导跳转 WhatsApp 私聊。
- 2. 私聊发送定制 APK：客服发送虚假订购/支付 App 安装包并手把手指导开启“允许安装未知来源”。
- 3. 无障碍与全面远控：开启无障碍权限后 5 分钟内窃取锁屏密码、短信验证码与银行凭据。
- 4. 20 分钟极速清空：远程控屏登录受害者手机银行，约 20 分钟内完成多笔转账并静音屏蔽银行通知。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型包名：`com.vdd.weddebum900k`；SHA-256：`775f7b2ce1861a3ef59f002ccaff76f5e864e2a7125d935281847e5fbf6b5c0b`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测即时通讯软件内接收的 APK 安装后立即请求无障碍与短信读取；3B Agent: 识别“下单必须安装专用 App”跨端诱导话术。

## 五、一手权威信源

- [CraxsRAT Malware Analysis - Group-IB](https://www.group-ib.com/blog/craxs-rat-malware/)
- [CraxsRAT Targeting Malaysia - Group-IB](https://www.group-ib.com/blog/craxs-rat-malaysia/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202611_SpyNote_WeChatPkgMasquerade_99Perm_A11y_ZeroLauncher_fb66eb76|Android 2026-11 SpyNote 冒充微信包名 com.tencent.mm（99 项极限权限 + 无障碍 + 零桌面图标 + 印度斋浦尔自签实样）]]（`fb66eb769214` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_CraxsApp_2026Nov_20Perms_TripleA11yAdminVPN_18f4cc72|[sample] Android_CraxsApp_2026Nov_20Perms_TripleA11yAdminVPN_18f4cc72（2026-11-18 CraxsRAT新实样：仅20权限集齐无障碍+设备管理+VPN三件套+ARSC伪装System Keyboard+10项全能DEX原语+手机号绑定诱导）]]（`sha256:18f4cc720254` · 本地实样已落盘）
- [[samples/[sample] Android_SpyMax_CoronaLive_PassiveEventAllZeroXML_8b48c125|[sample] Android_SpyMax_CoronaLive_PassiveEventAllZeroXML_8b48c125（SpyMax疫情主题corona live 1.1：零引导纯静默无障碍+缺失XML元数据全事件监听eventTypes=-1+内嵌二阶段APK）]]（`sha256:8b48c12522aa` · 本地实样已落盘）
- [SpyMax (`fight.participate.messenger` / `ee7cc851`) — 2025-02 南京NP证书+OPPO/OPLUS国产权限与14项全栈劫持API(含抹机与VPN)实测逆向](samples/[sample]%20SpyMax_fight.participate.messenger_ee7cc851.md)
- [[[sample] SpyMax_Fotos4Perm360Jiagu_c0c624fa]] — 8.0 MB 极简 SpyMax 释放器 `fotos`（`rnc.rtmg.zszhhk.htcq`），全清单仅有 **4 项权限**、零特殊组件声明且双 Launcher Activity 类名皆为空白，套用 `360Jiagu` 加固与 `CN=np, L=南京` 证书，内藏 `package_installer_session`、`keyguard_pin_check` 与 `type_accessibility_overlay`。
- [[[sample] SpyMax_FlayvrTargetSDK22_97e63e60]] — 采用极端 **`targetSdk=22`（Android 5.1）** 降级规避手法的 SpyMax 样本，劫持合法相册应用包名 `com.flayvr.flayvr`（桌面显示 `Images`），借旧版兼容模式在安装瞬间一次性静默获授 29 项敏感权限，免去所有 Android 6+ 运行时授权弹窗，同时注册无障碍服务。
- [[[sample] SpyMax_VoidPubgHackZeroGuide_c585e17b]] — Pool-02 实测游戏外挂社工主题 SpyMax 样本（`package.name.suffix`，`'Void PubgHack'`），应用内零引导文案，依赖外部社群/视频教程诱导游戏玩家自行前往系统设置开启无描述无障碍服务，冷启动即藏图标并连 `sabanjm2[.]ddns[.]net:7771` 开启全量读屏与远程摄像头。
