---
title: "[APT] Transparent Tribe（APT36）恋爱蜜罐诱装Android间谍软件CapraRAT"
category: "高危权限诱导"
hop: "Hop 27B"
active_period: "2022–2025"
region: "印度与巴基斯坦军政背景人员"
target_os: "Android"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - 高危权限诱导
  - "Hop 27B"
---

# [APT] Transparent Tribe（APT36）恋爱蜜罐诱装Android间谍软件CapraRAT

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2022–2025 ｜ **主要波及地区**：印度与巴基斯坦军政背景人员 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Transparent Tribe / APT36

## 一、事件核心摘要

ESET 与 SentinelOne 披露巴基斯坦关联组织 Transparent Tribe 以恋爱交友“蜜罐（Honey-trap）”人设接触印巴军政人员，诱导前往仿冒官网下载所谓“更安全”的私密聊天应用（MeetsApp/MeetUp）或假 YouTube 客户端，实则捆绑 CapraRAT 全面窃取录音、录像、短信与文件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 恋爱蜜罐社交搭讪：在主流社交平台用虚假女性人设与军政目标建立私人恋爱关系。
- 2. 切流至“更安全”聊天 App：以保护隐私为由劝说前往仿冒站点侧载 MeetsApp/MeetUp 或假 YouTube APK。
- 3. 正常功能掩护索取全权：应用保留基础聊天/浏览功能以掩盖意图，同步索要麦克风、相机、短信与存储权限。
- 4. 后台全维度军政窃密：CapraRAT 静默录音录像、截屏、窃取通话/短信记录并可远程拨号发短信。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装应用：MeetsApp、MeetUp、假 YouTube（CapraTube）；载荷家族：CapraRAT。

## 四、一手权威报告逐字原话

> Victims were probably targeted through a honey-trap romance scam, where they were initially contacted on another platform and then convinced to use supposedly “more secure” apps, which they were then lured into installing.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非商店侧载小众聊天 App 同时请求录音+相机+短信+通话记录全套敏感权限；3B Agent: 识别网恋诱导下载第三方“私密聊天软件”。

## 六、一手权威信源

- [Love scam or espionage? Transparent Tribe lures Indian and Pakistani officials - ESET](https://www.welivesecurity.com/2023/03/07/love-scam-espionage-transparent-tribe-lures-indian-pakistani-officials/)
- [CapraTube: Transparent Tribe's CapraRAT Mimics YouTube to Hijack Android Phones - SentinelOne](https://www.sentinelone.com/labs/capratube-transparent-tribes-caprarat-mimics-youtube-to-hijack-android-phones/)
