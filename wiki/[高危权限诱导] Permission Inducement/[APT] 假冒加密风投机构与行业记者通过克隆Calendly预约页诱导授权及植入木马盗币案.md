---
title: "[APT] 假冒加密风投机构与行业记者通过克隆Calendly预约页诱导授权及植入木马盗币案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-01"
hop: "Hop-74B"
ui_self_check: "Web3项目创始人在假冒知名风投合伙人或加密媒体记者发来的克隆Calendly会议预约界面中，被安排融资尽调或专访排期的话术诱导，点击日历连接按钮授权恶意OAuth应用或下载伪造会议修复脚本导致官推与多签钱包失守。"
---

# [APT] 假冒加密风投机构与行业记者通过克隆Calendly预约页诱导授权及植入木马盗币案

## 0. §四.4 界面诱骗一句话自检
> Web3项目创始人在假冒知名风投合伙人或加密媒体记者发来的克隆Calendly会议预约界面中，被安排融资尽调或专访排期的话术诱导，点击日历连接按钮授权恶意OAuth应用或下载伪造会议修复脚本导致官推与多签钱包失守。

## 1. 事件摘要与核心载体
慢雾与Bitdefender披露朝鲜关联黑客及加密诈骗团伙的高定向社工手法：攻击者在Telegram与X伪装顶级风投或媒体记者接洽项目方，发送克隆Calendly预约链接骗取账号授权或诱导下载恶意会议应用洗劫资产。

## 2. 端侧交互行为链（4 阶段）
1. 克隆知名加密风投合伙人或媒体记者身份在聊天软件长线沟通建立信任 → 2. 以敲定融资路演或专访排期为由发送像素级克隆的Calendly预约链接 → 3. 诱导目标在预约页点击同步日历批准恶意授权或下载虚假会议排障包 → 4. 接管项目方官方社交账号发布钓鱼链接并搜刮本地浏览器与多签私钥

## 3. 权威披露原话与界面诱骗信号
> They initiated conversations, scheduled fake meetings using platforms like Calendly, and convinced victims to download malicious App under the guise of resolving technical issues

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应核验Calendly预约链接真实顶级域名，拦截会议预约页面诱导高危发帖授权或下发可执行会议组件的行为。

## 5. 权威一手信源
- [Analysis of North Korean Hackers' Targeted Phishing Scams on Telegram - SlowMist](https://slowmist.medium.com/analysis-of-north-korean-hackers-targeted-phishing-scams-on-telegram-872db3f7392b)
- [Trezor's Twitter account hijacked by cryptocurrency scammers via bogus Calendly invite - Bitdefender](https://www.bitdefender.com/en-au/blog/hotforsecurity/trezors-twitter-account-hijacked-by-cryptocurrency-scammers-via-bogus-calendly-invite)
