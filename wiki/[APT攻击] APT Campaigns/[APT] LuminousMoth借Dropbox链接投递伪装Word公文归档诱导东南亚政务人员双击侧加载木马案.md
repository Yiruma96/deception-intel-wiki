---
title: "[APT] LuminousMoth借Dropbox链接投递伪装Word公文归档诱导东南亚政务人员双击侧加载木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "菲律宾 / 缅甸 / 东南亚"
date: "2021-07"
hop: "Hop-70A"
ui_self_check: "东南亚政府人员在点击鱼叉邮件内的Dropbox云盘链接下载解压归档后，将伪装成Word政务公文名称的可执行诱饵双击打开，在阅读弹出的真实新闻公文画面时后台通过DLL侧加载植入窃密木马并感染U盘。"
---

# [APT] LuminousMoth借Dropbox链接投递伪装Word公文归档诱导东南亚政务人员双击侧加载木马案

## 0. §四.4 界面诱骗一句话自检
> 东南亚政府人员在点击鱼叉邮件内的Dropbox云盘链接下载解压归档后，将伪装成Word政务公文名称的可执行诱饵双击打开，在阅读弹出的真实新闻公文画面时后台通过DLL侧加载植入窃密木马并感染U盘。

## 1. 事件摘要与核心载体
卡巴斯基披露LuminousMoth组织向菲律宾、缅甸等东南亚政务实体发送含Dropbox下载链接的英语鱼叉邮件，引导下载解压伪装成Word公文的归档包，受害者双击查看时前台展示真实政务文章，后台侧加载恶意DLL窃密并向移动U盘传播。

## 2. 端侧交互行为链（4 阶段）
1. 向东南亚政府部门发送附带Dropbox公文下载链接的鱼叉钓鱼邮件 → 2. 目标点击云盘界面下载RAR归档并在本地解压出伪装Word图标程序 → 3. 受害者双击打开伪装公文后屏幕正常呈现真实政策新闻诱饵消除戒心 → 4. 后台利用合法签名程序DLL侧加载驻留窃密木马并监听感染接入的U盘

## 3. 权威披露原话与界面诱骗信号
> It consists of sending a spear-phishing email to the victim containing a Dropbox download link. The link leads to a RAR archive that masquerades as a Word

## 4. 3B Agent 端侧防御与检测要点
在政务终端对网盘外链下载归档内的伪装办公图标PE程序与LNK文件实施图标-文件头一致性校验，阻断白加黑DLL侧加载链。

## 5. 权威一手信源
- [LuminousMoth APT: Sweeping attacks for the chosen few - Kaspersky Securelist](https://securelist.com/apt-luminousmoth/103332/)
