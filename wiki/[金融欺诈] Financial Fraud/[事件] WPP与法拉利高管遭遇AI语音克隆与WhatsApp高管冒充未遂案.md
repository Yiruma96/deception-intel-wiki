---
title: "[事件] WPP与法拉利高管遭遇AI语音克隆与WhatsApp高管冒充未遂案"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "英国/意大利"
date: "2024-07"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-40A"
  - "RealWorldCase"
---

# [事件] WPP与法拉利高管遭遇AI语音克隆与WhatsApp高管冒充未遂案

## 1. 事件摘要与核心载体
《卫报》与彭博 2024 年 5 月与 7 月先后披露针对全球广告巨头 WPP 与法拉利高管的 AI 深伪语音钓鱼未遂案：攻击者用公开头像注册 WhatsApp 账号，并在 Teams 或语音通话中用 AI 克隆 CEO 口音催促秘密并购，最终因法拉利高管临时追问“几天前推荐的书名”被当场识破。

## 2. 端侧交互行为链（4 阶段）
1. 用企业 CEO 公开照片在陌生号码注册 WhatsApp 发送“保密并购”紧急消息 → 2. 跨通道拉入 Teams 混合播放公开视频与克隆语音，或直接发起 AI 克隆语音通话催签 NDA → 3. 目标高管察觉声音机械感并抛出私密带外问题（询问近期推荐书名）验证身份 → 4. 攻击者答不上来立即挂断，两起行动均告失败。

## 3. 权威披露原话与诱骗信号
> Fortunately the attackers were not successful,

## 4. 3B Agent 端侧防御与检测要点
高管涉密资金与并购指令应预设动态带外口令或私密上下文反问机制，端侧通信工具对“陌生号码使用高管头像发起紧急保密交易”触发强提醒。

## 5. 权威一手信源
- [The Guardian: CEO of WPP Targeted by Deepfake Scam](https://www.theguardian.com/technology/article/2024/may/10/ceo-wpp-deepfake-scam)
- [ComplyCube (citing Bloomberg): Deepfake Fraud - The Ferrari Scandal](https://www.complycube.com/en/deepfake-fraud-the-ferrari-scandal/)
