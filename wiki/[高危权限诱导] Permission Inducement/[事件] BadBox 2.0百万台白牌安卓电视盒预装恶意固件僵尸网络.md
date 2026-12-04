---
title: "[事件] BadBox 2.0百万台白牌安卓电视盒预装恶意固件僵尸网络"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球222个国家和地区"
date: "2025-03"
tactics: ["Persistence", "Impact"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] BadBox 2.0百万台白牌安卓电视盒预装恶意固件僵尸网络

## 1. 事件摘要与核心载体
HUMAN 与 FBI 2025 年联合预警 BadBox 2.0 僵尸网络已感染逾 100 万台非官方认证的廉价安卓开源项目（AOSP）电视盒与平板，恶意后门在供应链固件层即被预装，联网后自动将家庭宽带变为住宅代理并开展广告欺诈与凭证撞库。

## 2. 端侧交互行为链（4 阶段）
1. 恶意固件在低价白牌安卓电视盒/投影仪出厂或分销环节被预先植入 → 2. 消费者购入并接入家庭 Wi-Fi 后，设备静默向控制端注册上线 → 3. 将受害者家庭网络出口转售为黑产住宅代理节点 → 4. 在后台不可见窗口运行点击欺诈或协助开展账号接管攻击。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露社工诱饵原话（属硬件供应链预装后门）。

## 4. 3B Agent 端侧防御与检测要点
避免购买无安全认证的廉价白牌安卓联网设备；家庭路由器与端侧安全网关监控智能电视盒产生的异常高频跨境代理连接。

## 5. 权威一手信源
- [HUMAN Security: BadBox 2.0 Disruption](https://www.humansecurity.com/learn/blog/badbox-2-0-the-sequel-no-one-wanted/)
- [FBI Public Service Announcement: Home IoT Devices & BadBox 2.0](https://www.fbi.gov/investigate/cyber/alerts/2025/home-internet-connected-devices-facilitate-criminal-activity)
