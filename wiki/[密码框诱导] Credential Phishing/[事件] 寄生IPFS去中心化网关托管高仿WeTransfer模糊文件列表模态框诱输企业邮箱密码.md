---
title: "[事件] 寄生IPFS去中心化网关托管高仿WeTransfer模糊文件列表模态框诱输企业邮箱密码"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球外贸与商务企业"
date: "2025-10"
ui_self_check: "商务人员在IPFS公共网关承载的高仿WeTransfer待下载采购单/财务报表模糊列表与登录模态框界面，被“文件即将过期须验证收件邮箱密码下载”话术诱导在弹窗输入企业邮箱密码。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 寄生IPFS去中心化网关托管高仿WeTransfer模糊文件列表模态框诱输企业邮箱密码

## 0. §四.4 界面诱骗一句话自检
> 商务人员在IPFS公共网关承载的高仿WeTransfer待下载采购单/财务报表模糊列表与登录模态框界面，被“文件即将过期须验证收件邮箱密码下载”话术诱导在弹窗输入企业邮箱密码。

## 1. 事件摘要与核心载体
Netskope Threat Labs 披露大规模寄生星际文件系统（IPFS）公共网关的商务文件传输钓鱼行动：攻击者将高仿 WeTransfer 接收界面静态 HTML 部署在抗封禁的 IPFS 节点上，页面展示通用商务合同/发票文件名列表，点击“Download”即弹出预填收件人邮箱的密码验证模态框，将外贸与财务人员输入的邮箱密码异步外传。

## 2. 端侧交互行为链（4 阶段）
1. 将高仿 WeTransfer 文件接收静态网页上传至去中心化 IPFS 公共网关节点 → 2. 发送“合作方发来待查收采购单/发票即将过期”邮件引导点击网关链接 → 3. 页面渲染逼真待下载商务文件列表并在点击下载时弹出邮箱身份验证框 → 4. 受害者输入预填企业邮箱对应的密码后被静默回传用于 BEC 截留货款。

## 3. 权威披露原话与界面诱骗信号
> The majority of them use generic work-related file names as a social engineering technique... WeTransfer phishing page hosted in IPFS.

## 4. 3B Agent 端侧防御与检测要点
提醒用户正规 WeTransfer 下载公开分享文件无需输入个人电子邮箱登录密码；page-tagger 精准识别 IPFS 网关承载的“文件列表遮罩 + 预填邮箱密码框”模板。

## 5. 权威一手信源
- [Netskope Threat Labs: IPFS Used to Host WeTransfer Phishing Content](https://www.netskope.com/blog/interplanetary-file-system-a-decentralized-place-to-host-phishing-content)
