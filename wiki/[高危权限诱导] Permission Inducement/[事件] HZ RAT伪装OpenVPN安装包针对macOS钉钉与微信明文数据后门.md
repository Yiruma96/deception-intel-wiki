---
title: "[事件] HZ RAT伪装OpenVPN安装包针对macOS钉钉与微信明文数据后门"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "中国/企业内网"
date: "2024-08"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] HZ RAT伪装OpenVPN安装包针对macOS钉钉与微信明文数据后门

## 1. 事件摘要与核心载体
卡巴斯基 2024 年 8 月披露 HZ RAT 的 macOS 变种，伪装为 `OpenVPNConnect.pkg` 安装包，在正常拉起 OpenVPN 客户端掩护的同时后台运行后门，直接读取钉钉与微信未加密本地数据文件窃取员工姓名、工作邮箱、手机号与组织架构，部分样本直连企业私有 IP 指向内网横向渗透。

## 2. 端侧交互行为链（4 阶段）
1. 受害者下载并安装被木马化的 `OpenVPNConnect.pkg` 安装包 → 2. 启动时通过 `Info.plist` 先运行恶意脚本在后台拉起后门，前台打开正版 OpenVPN 掩护 → 3. 加密回连控制端接收远程 Shell 指令 → 4. 采集系统配置及微信/钉钉未加密数据文件与密码管理器站点清单回传。

## 3. 权威披露原话与诱骗信号
> Kaspersky expert analysis shows the macOS backdoor gathers information such as the victim's username, work email address and phone number from DingTalk and WeChat's unprotected data files

## 4. 3B Agent 端侧防御与检测要点
企业 VPN 客户端须经内部 MDM 统一分发并校验官方公证签名；端侧监控非微信/钉钉自身进程异常读取办公通讯本地数据目录的行为。

## 5. 权威一手信源
- [Kaspersky Securelist: HZ RAT Backdoor for macOS Attacks DingTalk & WeChat](https://securelist.com/hz-rat-attacks-wechat-and-dingtalk/113513/)
- [Kaspersky Press Release: HZ RAT macOS Backdoor](https://me-en.kaspersky.com/about/press-releases/kaspersky-uncovers-a-backdoor-targeting-macos-users-of-wechat-and-dingtalk)
