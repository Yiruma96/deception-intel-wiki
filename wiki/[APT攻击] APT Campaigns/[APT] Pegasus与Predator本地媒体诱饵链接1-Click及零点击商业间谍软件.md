---
title: "[APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2024–2026"
region: "塞尔维亚、安哥拉、巴基斯坦及欧洲多国"
target_os: "iOS / Android"
schema_version: v2.1
actor_type: "APT"
incubation_mechanism: "Zero-Click / 1-Click Exploit Delivery"
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [APT] Pegasus与Predator本地媒体诱饵链接1-Click及零点击商业间谍软件

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：零点击与 1-Click 漏洞利用链） ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：塞尔维亚、安哥拉、巴基斯坦及欧洲多国 ｜ **目标端侧**：iOS / Android ｜ **关联组织/家族**：商业间谍软件（NSO Group / Intellexa 客户）

## 一、事件核心摘要

国际特赦组织安全实验室（Amnesty Security Lab）2025 年持续披露多国记者遭 Pegasus 与 Predator 商业间谍软件定向攻击，除零点击漏洞链外，攻击者还频繁利用本地化语言新闻域名（如塞尔维亚案例中的 `n1info.com`）作为过期/失效跳转诱饵，经 WhatsApp/Viber 投递 1-Click 恶意链接。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 社交搭讪与本地媒体诱饵：通过 WhatsApp/Viber/短信建立联系或直接发送仿冒本地新闻的 1-Click 链接（亦支持零点击）。
- 2. 浏览器/消息组件漏洞利用：目标点击或静默接收载荷后触发 iOS/Android 零日或 N 日漏洞链。
- 3. 隐蔽驻留对抗感知：在端侧加载商业间谍框架，隐藏进程与网络活动痕迹。
- 4. 全维度隐私窃密：持续回传加密聊天内容、实时定位、麦克风/摄像头与本地敏感文件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 塞尔维亚案例诱饵跳转域：`n1info.com`；投递通道：WhatsApp、Viber、SMS。

## 四、一手权威报告逐字原话

> We believe the continued use of n1info.com as a decoy domain for expired or failed Pegasus infection links, alongside the use of a Serbian language domain name, is indicative of the attacks being carried out by a single Serbian Pegasus customer who is using a consistent and repeated attack methodology.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 检测 IM 短链重定向至已知商业间谍软件基础设施特征或异常本地新闻域名跳转。

## 六、一手权威信源

- [Serbia: Journalists targeted with Pegasus spyware - Amnesty International Security Lab](https://securitylab.amnesty.org/latest/2025/03/journalists-targeted-with-pegasus-spyware/)
- [Angola: Prominent Journalist Hacked with Predator Spyware - Amnesty International USA](https://www.amnestyusa.org/press-releases/angola-prominent-journalist-hacked-with-predator-spyware/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_HackingTeam_CrisisMac_58e4e485|[sample] APT_HackingTeam_CrisisMac_58e4e485（Hacking Team商业间谍软件OSX.Crisis/Morcut：CoreAudio麦克风+截屏键录+全量应用监控）]]（`sha256:58e4e4853c6c` · 本地实样已落盘）
