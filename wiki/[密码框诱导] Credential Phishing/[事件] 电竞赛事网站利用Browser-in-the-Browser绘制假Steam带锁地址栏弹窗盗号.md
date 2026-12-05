---
title: "[事件] 电竞赛事网站利用Browser-in-the-Browser绘制假Steam带锁地址栏弹窗盗号"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球Steam游戏玩家"
date: "2022-09"
ui_self_check: "受害者在虚假CS电竞赛事或饰品网页点击“通过Steam登录”后弹出的页内HTML/CSS伪造浏览器子窗口界面，看到地址栏显示真实`steamcommunity.com`与SSL锁图标而放下戒心，输入账密与Steam令牌被盗号。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 电竞赛事网站利用Browser-in-the-Browser绘制假Steam带锁地址栏弹窗盗号

## 0. §四.4 界面诱骗一句话自检
> 受害者在虚假CS电竞赛事或饰品网页点击“通过Steam登录”后弹出的页内HTML/CSS伪造浏览器子窗口界面，看到地址栏显示真实`steamcommunity.com`与SSL锁图标而放下戒心，输入账密与Steam令牌被盗号。

## 1. 事件摘要与核心载体
Group-IB 深度拆解针对 Steam 玩家的 Browser-in-the-Browser（BitB）钓鱼套件：钓鱼页不打开真浏览器弹窗，而是用 JS 与 iframe 在当前 DOM 内绘制含窗口控制按钮、SSL 安全锁图标与真实 `steamcommunity.com` URL 文本的假弹窗（无法拖出主浏览器边界），实时校验账密并索取双因素验证码秒级洗劫高价饰品库存。

## 2. 端侧交互行为链（4 阶段）
1. 假冒电竞战队投票或赛事报名链接诱导玩家访问第三方钓鱼页并点击 Steam 登录 → 2. 脚本在当前网页 DOM 内渲染含假标题栏、SSL 锁图标与真实官方 URL 的伪浏览器窗口 → 3. 玩家见地址栏域名“完全正确”遂输入 Steam 账号密码（输错还会实时回显官方报错） → 4. 进一步弹出二步验证码输入框实时劫持账号转移饰品。

## 3. 权威披露原话与界面诱骗信号
> The fake window always displays an SSL certificate lock symbol... Its size is limited to the browser window (it cannot be moved beyond the browser window), but most users do not notice this functional limitation.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 检测网页 DOM 内通过 CSS/iframe 伪造操作系统窗口标题栏、关闭按钮与静态只读地址栏文本（含其他高敏域名字符串）的 BitB 典型结构并直接标红遮蔽。

## 5. 权威一手信源
- [Group-IB: Letting Off Steam Browser-in-the-Browser Phishing Analysis](https://www.group-ib.com/blog/steam/)
