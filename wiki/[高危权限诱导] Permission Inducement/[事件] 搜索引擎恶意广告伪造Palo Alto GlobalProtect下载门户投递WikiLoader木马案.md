---
title: "[事件] 搜索引擎恶意广告伪造Palo Alto GlobalProtect下载门户投递WikiLoader木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美"
date: "2024-09"
hop: "Hop-77B"
ui_self_check: "企业员工在通过搜索广告进入的高仿GlobalProtect客户端下载门户上，被官方品牌视觉与下载按钮诱导，下载运行伪装成远程办公客户端的木马安装程序。"
---

# [事件] 搜索引擎恶意广告伪造Palo Alto GlobalProtect下载门户投递WikiLoader木马案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在通过搜索广告进入的高仿GlobalProtect客户端下载门户上，被官方品牌视觉与下载按钮诱导，下载运行伪装成远程办公客户端的木马安装程序。

## 1. 事件摘要与核心载体
攻击者利用恶意搜索广告伪造GlobalProtect官方下载门户，诱导办公人员下载运行伪装安装包，在桌面弹出假组件缺失报错提示的同时于后台侧加载远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 投放针对企业虚拟专网关键词的搜索引擎恶意广告 → 2. 将点击员工引流至像素级复刻的GlobalProtect下载页 → 3. 诱导下载解压并执行伪装客户端安装包 → 4. 弹出伪造报错窗口麻痹用户并在后台驻留远控载荷

## 3. 权威披露原话与界面诱骗信号
> The advertisements we observed linked to multiple fake sites serving spoofed GlobalProtect installers.

## 4. 3B Agent 端侧防御与检测要点
基于官方开发者签名证书白名单与浏览器下载来源标记联合校验，阻断搜索广告引流下载的伪装客户端执行。

## 5. 权威一手信源
- [Spoofed GlobalProtect Used to Deliver Unique WikiLoader Variant - Unit 42](https://unit42.paloaltonetworks.com/global-protect-vpn-spoof-distributes-wikiloader/)
