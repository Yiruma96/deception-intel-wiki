---
title: "[APT] InvisiMole针对东欧军政外交部门投递伪装公文图标木马化自解压包案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "东欧（乌克兰等国）"
date: "2020-06"
hop: "Hop-80B"
ui_self_check: "受害者在部门文件共享与邮件附件界面中，被保留真实公文名称、图标与元数据的军事及外交文档所迷惑，双击打开诱饵自解压包阅读正常公文时，在后台静默触发隐蔽视音频监控套件植入。"
---

# [APT] InvisiMole针对东欧军政外交部门投递伪装公文图标木马化自解压包案

## 0. §四.4 界面诱骗一句话自检
> 受害者在部门文件共享与邮件附件界面中，被保留真实公文名称、图标与元数据的军事及外交文档所迷惑，双击打开诱饵自解压包阅读正常公文时，在后台静默触发隐蔽视音频监控套件植入。

## 1. 事件摘要与核心载体
InvisiMole向东欧军事与外交部门投递保留原始公文图标和名称的木马化自解压包，诱导人员双击打开前台真实掩护公文，后台多层解密植入隐蔽监控套件。

## 2. 端侧交互行为链（4 阶段）
1. 窃取真实部门公文捆绑恶意安装器制成保留原图标的自解压包 → 2. 军政外交人员在邮件或共享目录中双击该伪装文档图标 → 3. 前台正常弹出真实公文界面掩盖后台异常活动 → 4. 后台借合法工具链解密部署InvisiMole全功能监控套件

## 3. 权威披露原话与界面诱骗信号
> InvisiMole has been delivered as trojanized versions of software and documents, using deceiving names and icons and relying on user execution.

## 4. 3B Agent 端侧防御与检测要点
校验文档图标文件的真实可执行头部特征，阻断自解压包展示办公公文同时后台拉起白利用加载链。

## 5. 权威一手信源
- [Digging up InvisiMole's hidden arsenal - ESET Research](https://www.eset.com/blog/en/research/digging-up-invisimole-hidden-arsenal/)
- [InvisiMole: The hidden part of the story - ESET Research White Paper](https://web-assets.esetstatic.com/wls/2020/06/ESET_InvisiMole.pdf)
