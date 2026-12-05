---
title: "[事件] Medusa Reborn假快递与政府退费短信网页诱装极简权限APK黑屏远控"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "土耳其/欧美"
date: "2024-06"
ui_self_check: "受害者在短信诱链的假快递（Purolator）或政府退费（Cimer Aidat İadesi）页面侧载安装，被诱导授无障碍权限遭黑屏远控。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Medusa Reborn假快递与政府退费短信网页诱装极简权限APK黑屏远控

## 0. §四.4 界面诱骗一句话自检
> 受害者在短信诱链的假快递（Purolator）或政府退费（Cimer Aidat İadesi）页面侧载安装，被诱导授无障碍权限遭黑屏远控。

## 1. 事件摘要与核心载体
Cleafy 2024 年 6 月披露 Medusa Reborn 仅保留极简权限清单规避杀软，通过假快递与假政府退费（如 "Cimer Aidat İadesi"）网页诱装后，索取无障碍权限实施黑屏遮罩（`setoverlay`）与 VNC 盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 短信钓鱼诱导点击假快递/退费网页 → 2. 侧载极简权限 Dropper 安装包 → 3. 弹窗诱导授予无障碍服务权限 → 4. 启动黑屏遮罩与 VNC 远程转账。

## 3. 权威披露原话与界面诱骗信号
> Cimer Aidat İadesi

## 4. 3B Agent 端侧防御与检测要点
不能仅靠权限数量少放行侧载应用，只要运行期申请无障碍并尝试黑屏覆盖即属极高危。

## 5. 权威一手信源
- [Cleafy Labs: Medusa Reborn Compact Banking Trojan](https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered)
