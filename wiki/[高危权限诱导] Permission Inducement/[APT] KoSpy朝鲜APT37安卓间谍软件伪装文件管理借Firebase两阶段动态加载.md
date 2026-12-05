---
title: "[APT] KoSpy朝鲜APT37安卓间谍软件伪装文件管理借Firebase两阶段动态加载"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "韩国/英语区"
date: "2025-03"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-42A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] KoSpy朝鲜APT37安卓间谍软件伪装文件管理借Firebase两阶段动态加载

## 1. 事件摘要与核心载体
Lookout 2025 年 3 月披露朝鲜 ScarCruft（APT37）运营的安卓间谍软件 KoSpy，伪装为文件管理器与系统更新工具上架 Play 与第三方商店，利用 Firebase 云数据库实施两阶段 C2 配置下发，借无障碍与隐私权限窃取短信、录音与击键。

## 2. 端侧交互行为链（4 阶段）
1. 在应用商店上架伪装文件管理或系统工具的诱饵应用 → 2. 启动后连接 Firebase 获取真实 C2 配置并校验模拟器环境 → 3. 动态加载远端窃密插件并诱导授予无障碍与隐私权限 → 4. 窃取短信、通话记录、环境录音与按键并加密回传。

## 3. 权威披露原话与诱骗信号
> It uses a two-stage C2 infrastructure that retrieves initial configurations from a Firebase cloud database.

## 4. 3B Agent 端侧防御与检测要点
端侧监控工具类应用通过云数据库动态拉取可执行插件并索取无障碍/录音全量权限的异常行为。

## 5. 权威一手信源
- [Lookout: KoSpy Spyware by North Korean APT37](https://www.lookout.com/threat-intelligence/article/lookout-discovers-new-spyware-by-north-korean-apt37)
