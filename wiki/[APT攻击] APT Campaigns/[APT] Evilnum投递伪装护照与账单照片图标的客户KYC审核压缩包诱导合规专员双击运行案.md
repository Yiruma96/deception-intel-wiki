---
title: "[APT] Evilnum投递伪装护照与账单照片图标的客户KYC审核压缩包诱导合规专员双击运行案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "欧洲与英国"
date: "2020-07"
hop: "Hop-70A"
ui_self_check: "金融科技公司合规审核员在解压云盘客户开户资料包后看到的伪装成身份证件、信用卡与地址账单照片图标的LNK快捷方式界面，被完成客户实名KYC核验的话术诱导双击打开图片，导致后台静默执行恶意脚本植入远控木马。"
---

# [APT] Evilnum投递伪装护照与账单照片图标的客户KYC审核压缩包诱导合规专员双击运行案

## 0. §四.4 界面诱骗一句话自检
> 金融科技公司合规审核员在解压云盘客户开户资料包后看到的伪装成身份证件、信用卡与地址账单照片图标的LNK快捷方式界面，被完成客户实名KYC核验的话术诱导双击打开图片，导致后台静默执行恶意脚本植入远控木马。

## 1. 事件摘要与核心载体
ESET披露Evilnum组织针对欧洲与英国在线交易及金融科技平台客服合规团队，发送指向云盘客户KYC审核材料ZIP包的鱼叉邮件，内含伪装护照与水电账单照片图标的双扩展名LNK快捷方式，双击时弹出真证件图掩护并植入Evilnum与Golden Chickens套件。

## 2. 端侧交互行为链（4 阶段）
1. 向金融科技平台合规客服发送附带云盘客户开户KYC资料链接的邮件 → 2. 解压ZIP档案呈现伪装成护照、信用卡与地址证明照片图标的LNK文件 → 3. 审核员双击图标核验材料时前台释放并打开真实证件照片消除怀疑 → 4. 后台静默删除快捷方式并运行JS加载器窃取交易平台凭据与客户数据

## 3. 权威披露原话与界面诱骗信号
> Targets are approached with spearphishing emails that contain a link to a ZIP file hosted on Google Drive. That archive contains several LNK files

## 4. 3B Agent 端侧防御与检测要点
金融企业KYC审核工作台应通过隔离Web预览沙箱渲染外部客户上传证件，严禁在办公终端本地解压并直接双击含LNK快捷方式的压缩包。

## 5. 权威一手信源
- [More evil: A deep look at Evilnum and its toolset - ESET WeLiveSecurity](https://www.welivesecurity.com/2020/07/09/more-evil-deep-look-evilnum-toolset/)
