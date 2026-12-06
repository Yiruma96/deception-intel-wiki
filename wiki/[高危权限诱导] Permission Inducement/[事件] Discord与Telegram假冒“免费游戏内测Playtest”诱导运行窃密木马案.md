---
title: "[事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案"
category: "高危权限诱导"
hop: "Hop 30B"
active_period: "2024-07 – 2026-03"
region: "全球 Discord、Steam 与 Telegram 玩家及开发者"
target_os: "Windows / Android"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 30B"
---

# [事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024-07 – 2026-03 ｜ **主要波及地区**：全球 Discord、Steam 与 Telegram 玩家及开发者 ｜ **目标端侧**：Windows / Android ｜ **关联组织/家族**：游戏社群社工窃密团伙

## 一、事件核心摘要

Bitdefender 与 ESET 披露跨社群“免费游戏内测（Playtest）”骗局持续活跃至 2026 年：攻击者盗用好友账号或冒充独立工作室发送限量内测私信，或蹭 1.5 亿用户游戏 Hamster Kombat 热度在 Telegram 频道（`t.me/hamster_easy`）分发挂机脚本，实则投递 Lumma Stealer 与 Ratel 间谍软件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 盗号私信或热点频道引流：盗用好友 Discord/Steam 账号邀约“免费测试未发布独立游戏”，或在 Telegram 推假外挂。
- 2. 诱导运行未签名测试构建包：发送高仿游戏官网与带密码的 Playtest 安装包或挂机脚本。
- 3. 静默释放信息窃密载荷：运行后无真实游戏画面（或仅播视频），后台落地 Lumma Stealer / Ratel。
- 4. 盗取账号裂变扩散：窃取 Discord/Steam 令牌与加密钱包，并用被盗账号继续私信好友扩散。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 涉案频道示例：`t.me/hamster_easy`；载荷：Lumma Stealer、Ratel 间谍软件。

## 四、一手权威报告逐字原话

> Cybercriminals are targeting gamers with fake invitations to test unreleased video games by using platforms such as Steam, Discord, and YouTube to distribute malware and steal accounts.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别 Discord/Steam 好友突发私信要求“下载并输入密码运行未发布游戏测试包”高危盗号裂变特征。

## 六、一手权威信源

- [The Fake Game Playtest Scam Explained - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/fake-game-playtest-scam)
- [The tap-estry of threats targeting Hamster Kombat players - ESET](https://www.eset.com/blog/en/research/tap-estry-threats-targeting-hamster-kombat-players/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_LoseLose_59MB_Destructive_Game_Trojan_dd4e6795|macOS LoseLose（Objective-See 5.90MB 伪装街机射击游戏诱导用户亲手删毁本机文件破坏性木马实样）]]（`dd4e67950158`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_HellRaiser_BrutalGift_REALbasic_GUI_RAT_ed9dbad0|macOS HellRaiser / Brutal Gift 5.0b7（5.77MB REALbasic 多框架远控客户端实样）]]（`ed9dbad0a970`，`macOS`，永久落盘验证）
