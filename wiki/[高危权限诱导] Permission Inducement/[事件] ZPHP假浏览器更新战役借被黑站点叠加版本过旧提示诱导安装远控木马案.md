---
title: "[事件] ZPHP假浏览器更新战役借被黑站点叠加版本过旧提示诱导安装远控木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-08"
hop: "Hop-69B"
ui_self_check: "受害者在浏览被入侵的商会或企业网站时，被内嵌框架渲染的伪造Chrome浏览器版本过旧更新提示界面误导，点击更新链接下载压缩包并运行加载脚本导致被植入远控木马。"
---

# [事件] ZPHP假浏览器更新战役借被黑站点叠加版本过旧提示诱导安装远控木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在浏览被入侵的商会或企业网站时，被内嵌框架渲染的伪造Chrome浏览器版本过旧更新提示界面误导，点击更新链接下载压缩包并运行加载脚本导致被植入远控木马。

## 1. 事件摘要与核心载体
ZPHP团伙在被入侵合法网站注入过滤脚本，动态创建全屏内嵌框架展示与访客浏览器匹配的伪造更新引导页，诱导点击Update Chrome按钮下载运行伪装更新包，静默拉取NetSupport RAT远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 浏览被植入环境过滤脚本的受信任网站 → 2. 动态渲染浏览器版本过旧伪造更新界面诱导点击按钮 → 3. 下载伪装更新压缩包并手动解压运行加载器 → 4. 链式拉取并静默安装NetSupport远控木马接管终端

## 3. 权威披露原话与界面诱骗信号
> The campaign uses compromised sites to present a fake Chrome browser update to entice victims, leading them to install a remote administration software tool (RAT) called NetSupport Manager.

## 4. 3B Agent 端侧防御与检测要点
在网页侧拦截未知分发域名的动态全屏内嵌框架加载，终端侧阻断从压缩包直接启动脚本解释器并审计非授权远程管理软件落地。

## 5. 权威一手信源
- [Exploring New Techniques of Fake Browser Updates Leading to NetSupport RAT - Trellix](https://www.trellix.com/blogs/research/new-techniques-of-fake-browser-updates/)
- [Beware Fake Browser Updates: TA569, Rogueraticate & More | Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/are-you-sure-your-browser-date-current-landscape-fake-browser-updates)
