---
title: "[事件] DroidBot土耳其MaaS安卓远控覆盖77家欧拉金融机构实施隐蔽VNC与覆盖层盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "英/意/法/西/葡/拉美"
date: "2024-12"
ui_self_check: "受害者在钓鱼渠道侧载仿冒应用并被引导授予无障碍权限后，打开目标网银或加密交易所时遭到高仿登录覆盖层拦截输密，并在后台被隐蔽VNC实时控屏盗刷。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] DroidBot土耳其MaaS安卓远控覆盖77家欧拉金融机构实施隐蔽VNC与覆盖层盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害者在钓鱼渠道侧载仿冒应用并被引导授予无障碍权限后，打开目标网银或加密交易所时遭到高仿登录覆盖层拦截输密，并在后台被隐蔽VNC实时控屏盗刷。

## 1. 事件摘要与核心载体
Cleafy Labs 披露源自土耳其语开发者团队的新型安卓远控租赁平台（MaaS）DroidBot：采用 MQTT 外传与 HTTPS 指令下发双通道，覆盖英、意、法、西、葡等国 77 家银行、加密交易所及国家级机构，结合高仿登录覆盖层、击键记录与隐蔽 VNC 实时操控受害者设备实施端侧欺诈。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼短信与假商店页面投递多阶段解包伪装 APK 诱导侧载 → 2. 首次启动弹窗引导授予无障碍权限与界面监控权限 → 3. 监听 77 家目标金融/加密应用启动并注入高仿登录覆盖层与击键记录窃密 → 4. 通过隐蔽 VNC 远程接管屏幕并借助双通道指令直接在本机完成资金转移。

## 3. 权威披露原话与界面诱骗信号
> DroidBot is a modern RAT that combines hidden VNC and overlay attack techniques with spyware-like capabilities... targeting 77 distinct entities, including banking institutions, cryptocurrency exchanges, and national organisations.

## 4. 3B Agent 端侧防御与检测要点
端侧拦截未认证侧载应用请求无障碍并建立持久 MQTT 心跳通道的行为，对金融应用前台突现异源登录覆盖层与后台 VNC 截屏并发触发硬阻断。

## 5. 权威一手信源
- [Cleafy Labs: DroidBot Turkish MaaS Fraud Operation](https://www.cleafy.com/cleafy-labs/droidbot-insights-from-a-new-turkish-maas-fraud-operation)
