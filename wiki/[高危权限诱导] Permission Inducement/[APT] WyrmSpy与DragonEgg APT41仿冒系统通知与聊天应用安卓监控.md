---
title: "[APT] WyrmSpy与DragonEgg APT41仿冒系统通知与聊天应用安卓监控"
schema_version: "2.2"
hop: "Hop-32A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "中国周边/亚太"
date: "2023-07"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] WyrmSpy与DragonEgg APT41仿冒系统通知与聊天应用安卓监控

## 1. 事件摘要与核心载体
归因于 APT41 关联活动的安卓监控家族 WyrmSpy 与 DragonEgg 分别伪装为默认系统通知服务、输入法或流行即时通讯应用，诱导用户侧载并授予敏感权限，借助动态加载模块持续窃取位置、照片、短信与音频。

## 2. 端侧交互行为链（4 阶段）
1. 通过定向链接或非官方渠道分发仿冒系统通知、键盘或 Telegram 安装包 → 2. 诱导受害者完成侧载并授予存储、麦克风、定位及通知读取权限 → 3. 启动后从远端下载核心载荷组件（如 `smallmload.jar`）动态加载 → 4. 长期潜伏收集设备隐私并回传控制服务器。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字推广文案（主要借系统组件更新或常用社交软件伪装）。

## 4. 3B Agent 端侧防御与检测要点
核验系统级应用数字签名与官方商店来源；3B Agent 对非官方包名却冒充系统通知/输入法并请求全量隐私权限的 APK 强制阻断。

## 5. 权威一手信源
- [Lookout: WyrmSpy & DragonEgg Surveillanceware (APT41)](https://www.lookout.com/threat-intelligence/article/wyrmspy-dragonegg-surveillanceware-apt41)
