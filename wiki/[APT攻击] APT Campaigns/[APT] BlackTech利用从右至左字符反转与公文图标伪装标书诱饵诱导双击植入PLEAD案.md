---
title: "[APT] BlackTech利用从右至左字符反转与公文图标伪装标书诱饵诱导双击植入PLEAD案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "东亚地区"
date: "2017-06"
hop: "Hop-78B"
ui_self_check: "政企员工在邮件与云盘下载界面看到冒充政务通知或商务标书的文档图标及反转后缀文件名，误以为是普通办公文件而双击执行，在浏览掩护文档时被植入内存后门。"
---

# [APT] BlackTech利用从右至左字符反转与公文图标伪装标书诱饵诱导双击植入PLEAD案

## 0. §四.4 界面诱骗一句话自检
> 政企员工在邮件与云盘下载界面看到冒充政务通知或商务标书的文档图标及反转后缀文件名，误以为是普通办公文件而双击执行，在浏览掩护文档时被植入内存后门。

## 1. 事件摘要与核心载体
定向攻击组织向东亚政企与科技机构发送鱼叉邮件，结合从右至左字符方向控制符与办公文档图标隐藏可执行文件真实属性，诱导双击查看掩护公文并加载远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 冒充政务机构或业务伙伴发送标书通知与云盘下载链接 → 2. 利用从右至左反转控制字符与文档图标伪装可执行程序 → 3. 诱导员工双击运行并在前台弹出真实掩护办公文档 → 4. 后台解密加载模块化远控后门窃取内网机密文档与凭据

## 3. 权威披露原话与界面诱骗信号
> PLEAD's installers are disguised as documents using the right-to-left-override (RTLO) technique to obfuscate the malware's filename. They are mostly accompanied by decoy documents to further trick users.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体扫描文件名中的双向控制反转字符与可执行程序文档图标伪装特征，在用户双击前弹窗阻断。

## 5. 权威一手信源
- [Following the Trail of BlackTech's Cyber Espionage Campaigns - Trend Micro](https://www.trendmicro.com/en/research/17/f/following-trail-blacktech-cyber-espionage-campaigns.html)
- [Malware TSCookie Analysis - JPCERT/CC](https://blogs.jpcert.or.jp/en/2018/03/malware-tscooki-7aa0.html)
