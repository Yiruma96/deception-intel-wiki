---
title: "[APT] DarkHotel 高端酒店Wi-Fi实名识别与假软件更新弹窗狙击高管"
category: "高危权限诱导"
hop: "Hop 27A"
active_period: "2007–2024（经典物理场景精准劫持蓝本）"
region: "日本、中国、俄罗斯及亚洲高端商旅酒店"
target_os: "Windows"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - 高危权限诱导
  - "Hop 27A"
---

# [APT] DarkHotel 高端酒店Wi-Fi实名识别与假软件更新弹窗狙击高管

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2007–2024（经典物理场景精准劫持蓝本） ｜ **主要波及地区**：日本、中国、俄罗斯及亚洲高端商旅酒店 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：DarkHotel（Tapaoux / Karba）

## 一、事件核心摘要

卡巴斯基深度披露的定向间谍组织 DarkHotel 提前入侵亚洲豪华酒店 Wi-Fi 服务器，待目标企业高管（CEO/VP/研发总监）在认证门户输入姓氏与房号确认身份后，精准弹出带伪造数字签名的 Google Toolbar/Adobe Flash/Windows Messenger 更新框，植入窃密后门后立即清痕撤离。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 预判行程入侵酒店网络：提前掌握高管差旅信息，潜伏控制豪华酒店 Wi-Fi 本地服务器。
- 2. 门户实名精准筛选：高管连网输入姓氏与房号后精确锁定目标，避免惊动普通住客。
- 3. 伪签名软件更新弹窗：立即向目标终端推送逼真的 Google Toolbar/Adobe Flash 更新框并附伪造证书签名。
- 4. 窃密驻留与离店清痕：高管点击更新后静默植入键盘记录与后门，随即清除酒店服务器上的注入脚本。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装软件：Google Toolbar、Adobe Flash、Windows Messenger；工具集：Tapaoux、Pioneer、Karba。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 在公共酒店/机场 Wi-Fi 强制门户刚认证后弹出第三方软件更新下载请求时直接强阻断。

## 五、一手权威信源

- [The Dark Story of DarkHotel - Kaspersky](https://www.kaspersky.com/blog/the-dark-story-of-darkhotel/15022/)
- [DarkHotel Technical Whitepaper - Kaspersky (PDF)](https://media.kasperskycontenthub.com/wp-content/uploads/sites/43/2018/03/08070903/darkhotel_kl_07.11.pdf)
