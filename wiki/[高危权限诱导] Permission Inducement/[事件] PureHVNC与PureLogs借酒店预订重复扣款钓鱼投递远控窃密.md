---
title: "[事件] PureHVNC与PureLogs借酒店预订重复扣款钓鱼投递远控窃密"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲/全球酒店业"
date: "2024-09"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] PureHVNC与PureLogs借酒店预订重复扣款钓鱼投递远控窃密

## 1. 事件摘要与核心载体
Sekoia 披露定向针对 Booking.com 合作酒店与住客的“I Paid Twice（我重复付款了）”钓鱼行动，攻击者冒充焦急住客发送附带恶意链接的投诉消息，诱导酒店前台员工下载运行 PureHVNC 远控与 PureLogs 窃密木马，进而接管酒店后台二次诈骗真实住客。

## 2. 端侧交互行为链（4 阶段）
1. 冒充住客向酒店发送“银行卡被重复扣款、请查看凭证截图”的紧急投诉 → 2. 酒店员工点击链接下载伪装为付款凭证图片的恶意程序 → 3. 运行后落地 PureHVNC 隐藏桌面远控与 PureLogs 窃密木马 → 4. 窃取酒店预订平台登录态，冒充酒店向真实旅客群发二次付款钓鱼链接。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字投诉邮件全文（核心高频主题为 `I Paid Twice` 重复扣款申诉）。

## 4. 3B Agent 端侧防御与检测要点
酒店与客服终端严禁直接打开客户发来的外部压缩包或可执行文件；端侧对伪装图片扩展名的可执行文件与隐藏桌面远控进程实时阻断。

## 5. 权威一手信源
- [Sekoia: 'I Paid Twice' Phishing Targeting Booking.com Hotels](https://www.sekoia.com/blog/phishing-campaigns-i-paid-twice-targeting-booking-com-hotels-and-customers)
