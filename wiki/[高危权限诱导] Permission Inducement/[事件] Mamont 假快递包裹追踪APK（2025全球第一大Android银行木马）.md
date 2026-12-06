---
title: "[事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2024–2026"
region: "俄罗斯及独联体为主，辐射多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：俄罗斯及独联体为主，辐射多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Mamont 运营团伙

## 一、事件核心摘要

卡巴斯基《2025 移动威胁报告》显示 Mamont 已跃居全球第一大 Android 银行木马（占比约 50%）；仅 2024 年 10–11 月即拦截 31,000+ 次攻击，主打在即时通讯中伪装“快递追踪 App”或“你的照片.apk”。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 社工消息投递 APK：通过 Telegram/WhatsApp 发送“快递单号追踪”或“这是你的照片吗？”并附带 `.apk` 文件。
- 2. 诱导安装并索权：受害者误以为查看照片或物流详情而安装，授予读取短信、通知及推送权限。
- 3. 静默拦截银行短信：后台监听所有银行入账与动态验证码短信，并结合设备信息上报 C2。
- 4. 盗刷与自动裂变：利用短信指令或网银会话盗取资金，同时向受害者通讯录/群聊群发同款 APK 裂变传播。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 传播占比：2025 年约占全球 Android 银行木马检测量的 50%；典型诱饵：快递追踪 App、伪装照片名称 `.apk`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/HSDR: 拦截 IM 聊天中以图片/单号命名的 `.apk` 安装请求；检测新装应用在无前台交互下高频读取短信收件箱。

## 五、一手权威信源

- [Mamont banker disguised as parcel tracking app - Securelist](https://securelist.com/mamont-banker-disguised-as-parcel-tracking-app/115006/)
- [Mobile Threat Report 2025 - Securelist](https://securelist.com/mobile-threat-report-2025/119076/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] Mamont_Foto13SDK34_e8295e6c]] — SDK 34 极简 12 权限 Mamont 样本，甚至未改掉 Android Studio 默认模板包名 `com.example.application`，应用名伪装成私信常见文件 `'Foto(13).'`，零无障碍仅靠 `NotificationListener` + `default_sms_change` 窃取银行短信验证码，DEX 仍保留 `type_accessibility_overlay` 与 `keyguard_pin_check`。
