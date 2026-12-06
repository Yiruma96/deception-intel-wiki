---
title: "[事件] 移动商店免费试用工具Fleeceware利用隐藏关闭按钮与矛盾条款暗黑界面诱导高价订阅案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2024-10"
hop: "Hop-71B"
ui_self_check: "受害者在二维码扫描仪、手电筒或星座测试应用启动即弹出的全屏“3天免费试用”引导界面中，被极度弱化隐藏的关闭按钮、醒目继续按钮与底部微小矛盾的高额周扣费条款误导，按压指纹或面容确认而背负每年数百美元的自动续费订阅。"
---

# [事件] 移动商店免费试用工具Fleeceware利用隐藏关闭按钮与矛盾条款暗黑界面诱导高价订阅案

## 0. §四.4 界面诱骗一句话自检
> 受害者在二维码扫描仪、手电筒或星座测试应用启动即弹出的全屏“3天免费试用”引导界面中，被极度弱化隐藏的关闭按钮、醒目继续按钮与底部微小矛盾的高额周扣费条款误导，按压指纹或面容确认而背负每年数百美元的自动续费订阅。

## 1. 事件摘要与核心载体
USENIX Security披露的DARKFLEECE研究对超50亿下载量的移动端订阅应用开展UI暗黑模式测绘，揭示75%可疑Fleeceware不依赖恶意代码，而是通过隐藏关闭入口、突出免费字样却折叠周扣高价条款等欺骗性订阅界面诱导用户盲签扣费。

## 2. 端侧交互行为链（4 阶段）
1. 轻量工具应用上架官方商店并在首次打开时强制弹出全屏免费试用遮罩页 → 2. 采用视觉干扰暗黑模式极度缩小或延迟渲染右上角关闭按钮 → 3. 主标题高亮“免费试用”而将每周数十美元自动续费金额缩小弱化隐藏 → 4. 诱导用户点击继续并顺手完成指纹或面容支付确认触发长周期高额扣款

## 3. 权威披露原话与界面诱骗信号
> fleeceware leverages dark patterns to orchestrate subscription app scams, with most of these dark patterns observable in the subscription UI, leading to users' financial detriment.

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与视觉智能体应直接解析订阅结算页UI布局对比度与文本关联关系，高亮提取真实续费周期与年化折算金额，阻断隐藏关闭按钮的欺骗性付费墙。

## 5. 权威一手信源
- [DARKFLEECE: Probing the Dark Side of Android Subscription Apps | USENIX Security 2024](https://www.usenix.org/system/files/sec24fall-prepub-2543-yue.pdf)
