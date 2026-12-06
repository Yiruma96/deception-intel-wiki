---
title: "[事件] Roblox假冒免费Robux生成器与交易校验页诱导拖拽恶意书签窃取会话Cookie案"
schema_version: "2.3"
entry_type: "事件"
category: "[ClickFix命令诱导] ClickFix Inducement"
region: "全球"
date: "2023-11"
hop: "Hop-70B"
ui_self_check: "受害者在伪造的免费Robux申领或饰品交易核验网页上，被将验证按钮拖入浏览器书签栏并在官网点击完成角色核验的话术诱导，触发恶意JavaScript脚本读取ROBLOSECURITY会话凭证导致限量饰品被洗劫。"
---

# [事件] Roblox假冒免费Robux生成器与交易校验页诱导拖拽恶意书签窃取会话Cookie案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪造的免费Robux申领或饰品交易核验网页上，被将验证按钮拖入浏览器书签栏并在官网点击完成角色核验的话术诱导，触发恶意JavaScript脚本读取ROBLOSECURITY会话凭证导致限量饰品被洗劫。

## 1. 事件摘要与核心载体
Cisco Talos披露针对Roblox玩家的Beaming盗号骗局，攻击者搭建免费Robux生成器或饰品核验页面，通过动画指引玩家将内嵌恶意JS代码的Bookmarklet按钮拖至浏览器书签栏并在已登录官网点击，直接窃取会话Cookie绕过2FA洗劫资产。

## 2. 端侧交互行为链（4 阶段）
1. 以免费领取Robux或高价饰品交易核验为饵引导玩家访问诱导网页 → 2. 网页展示交互动画指导玩家将伪装验证按钮拖至浏览器书签栏 → 3. 玩家切换到已登录的Roblox官网页面并点击该恶意书签 → 4. 书签内JavaScript脚本提取会话Cookie外传并绕过二次验证转空饰品

## 3. 权威披露原话与界面诱骗信号
> the victim is asked to drag and drop the bookmark into the bookmarks bar and then click on it. The bookmark contains JavaScript code that steals the victim's session ID.

## 4. 3B Agent 端侧防御与检测要点
敏感会话Cookie应绑定设备硬件令牌与HttpOnly属性，端侧浏览器组件监控诱导拖拽javascript伪协议书签及导出HAR日志的交互行为。

## 5. 权威一手信源
- [Attackers use JavaScript URLs, API forms and more to scam users in popular online game Roblox - Cisco Talos](https://blog.talosintelligence.com/roblox-scam-overview/)
- [Free Robux or Subscription Generators - Roblox Support](https://en.help.roblox.com/hc/en-us/articles/204262550-Free-Robux-or-Subscription-Generators)
