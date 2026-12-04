---
title: "[APT] Hermit RCS Lab 运营商断网短信诱装高危权限监控应用"
schema_version: "2.2"
hop: "Hop-32A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "意大利/哈萨克斯坦"
date: "2022-06"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] Hermit RCS Lab 运营商断网短信诱装高危权限监控应用

## 1. 事件摘要与核心载体
商业监控软件 Hermit（RCS Lab）在部分场景中配合运营商临时切断目标移动数据，随后发送冒充运营商或通信软件的短信链接，诱导受害者侧载伪造的运营商配置应用（如 `com.ios.Carrier` 或仿冒品牌服务应用）获取高危权限。

## 2. 端侧交互行为链（4 阶段）
1. 制造移动数据中断或发送仿冒运营商短信链接 → 2. 受害者为恢复网络点击链接并信任企业签名或允许未知来源安装 → 3. 假运营商应用在端侧索取录音、通讯录、短信及无障碍等高危权限 → 4. 后台加载模块化载荷持续窃取通话与通讯数据。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字短信原文（核心话术为引导安装运营商恢复/配置应用）。

## 4. 3B Agent 端侧防御与检测要点
严禁通过短信链接安装企业签名描述文件或侧载 APK；端侧 Agent 拦截短信跳转后紧跟企业证书安装/未知来源授权的复合行为链。

## 5. 权威一手信源
- [Google TAG: Hermit Spyware in Italy and Kazakhstan](https://blog.google/threat-analysis-group/italian-spyware-vendor-targets-users-in-italy-and-kazakhstan/)
- [Lookout: Hermit Spyware Discovery](https://www.lookout.com/threat-intelligence/article/hermit-spyware-discovery)
