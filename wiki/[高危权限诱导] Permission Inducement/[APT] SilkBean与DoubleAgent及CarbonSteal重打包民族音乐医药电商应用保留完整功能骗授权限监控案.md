---
title: "[APT] SilkBean与DoubleAgent及CarbonSteal重打包民族音乐医药电商应用保留完整功能骗授权限监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中亚、中东与亚太十四国"
date: "2020-07"
hop: "Hop-95A"
ui_self_check: "目标群体从第三方应用市场或钓鱼链接下载名为Sarkuy音乐、医药查询或电商购物的特色应用，前台听歌查药与购物体验完全正常，但安装时授予的录音、定位、通讯录与短信权限已被四大监控模块长期滥用。"
---

# [APT] SilkBean与DoubleAgent及CarbonSteal重打包民族音乐医药电商应用保留完整功能骗授权限监控案

## 0. §四.4 界面诱骗一句话自检
> 目标群体从第三方应用市场或钓鱼链接下载名为Sarkuy音乐、医药查询或电商购物的特色应用，前台听歌查药与购物体验完全正常，但安装时授予的录音、定位、通讯录与短信权限已被四大监控模块长期滥用。

## 1. 事件摘要与核心载体
Lookout威胁情报团队揭露跨度数年、波及14国目标群体的四大关联移动APT监控工具链SilkBean、DoubleAgent、CarbonSteal与GoldenEagle：攻击者放弃易引发警觉的空壳诱饵，将监控植入体深度重打包进功能100%完好的音乐流媒体（Sarkuy）、传统医药指南（TIBBIYJAWHAR）与本地电商（Tawarim）应用中；用户在正常使用日常服务时毫无戒心批准定位、录音、通讯录与存储权限，使后台得以长期静默回传个人通讯与行踪轨迹。

## 2. 端侧交互行为链（4 阶段）
1. 在第三方市场与钓鱼渠道分发重打包音乐、医药与电商等特定语种正版生活应用 → 2. 100%保留原版应用视听与查询功能，诱导用户在首次使用时自然批准定位、存储、短信与录音权限 → 3. 四大定制监控家族各司其职常驻后台，无需触发崩溃或异常弹窗即可持续访问敏感接口 → 4. 长期静默搜集目标通讯录、通话记录、短信内容、周边录音与实时GPS位置加密上传C2

## 3. 权威披露原话与界面诱骗信号
> Lookout专题报告指出，SilkBean、DoubleAgent、CarbonSteal与GoldenEagle均采用保留原版完整功能的应用重打包策略（如音乐、医药与电商App），借用户正常授权流程隐蔽获取全套设备监控权限。

## 4. 3B Agent 端侧防御与检测要点
结合SG对小语种特色文化、医药与音乐应用开展代码段重打包差异比对，拦截在正常业务SDK之外私自嵌入周期性采集通话短信与环境录音的独立C2模块。

## 5. 权威一手信源
- [Lookout Threat Intelligence: SilkBean, DoubleAgent, CarbonSteal & GoldenEagle Trojanized Apps](https://www.lookout.com/threat-intelligence/article/multiyear-surveillance-campaigns-discovered-targeting-uyghurs)
