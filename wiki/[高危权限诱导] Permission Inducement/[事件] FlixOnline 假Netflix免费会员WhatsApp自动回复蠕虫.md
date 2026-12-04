---
title: "[事件] FlixOnline 假Netflix免费会员WhatsApp自动回复蠕虫"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2021–2024"
region: "全球 Google Play 用户"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] FlixOnline 假Netflix免费会员WhatsApp自动回复蠕虫

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：全球 Google Play 用户 ｜ **目标端侧**：Android ｜ **关联组织/家族**：WhatsApp 蠕虫式钓鱼黑产

## 一、事件核心摘要

Check Point 披露上架 Google Play 的恶意应用 `FlixOnline`（包名 `com.fab.wflixonline`），假冒免费观看 Netflix 全球内容，滥用通知监听权限（Notification Listener）在后台劫持 WhatsApp 收到的每条消息并自动回复钓鱼链接实现蠕虫扩散。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 正规商店免费流媒体诱饵：以“免费观看全球 Netflix 剧集”吸引用户从 Google Play 下载 `com.fab.wflixonline`。
- 2. 诱导开启通知监听与悬浮窗：借口“优化播放体验”诱导授予 `NotificationListenerService`、忽略电池优化与悬浮窗权限。
- 3. 劫持 WhatsApp 自动回复：每当收到 WhatsApp 新消息，木马即调用通知快捷回复接口自动发送“2个月免费 Netflix”钓鱼链接。
- 4. 凭据窃取与蠕虫裂变：收件人因信任好友发送而点击链接填卡受骗并安装同款恶意应用。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 包名：`com.fab.wflixonline`；核心滥用权限：`BIND_NOTIFICATION_LISTENER_SERVICE`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 禁止非系统/非穿戴配套应用调用其他 IM 通知的 `RemoteInput` 自动回复接口。

## 五、一手权威信源

- [New Wormable Android Malware Spreads by Creating Auto-Replies to Messages in WhatsApp - Check Point Research](https://research.checkpoint.com/2021/new-wormable-android-malware-spreads-by-creating-auto-replies-to-messages-in-whatsapp/)
