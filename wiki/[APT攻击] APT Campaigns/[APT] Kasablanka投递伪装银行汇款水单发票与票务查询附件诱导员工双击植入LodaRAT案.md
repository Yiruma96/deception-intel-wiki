---
title: "[APT] Kasablanka投递伪装银行汇款水单发票与票务查询附件诱导员工双击植入LodaRAT案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "孟加拉国 / 南亚与中东"
date: "2021-02"
hop: "Hop-72B"
ui_self_check: "金融机构与电信软件企业员工在收到仿冒本地合作银行域名的业务邮件后，被伪装成商业汇款发票、银行水单或电子票据查看器的附件欺骗，主动双击打开从而触发LodaRAT远控安装。"
---

# [APT] Kasablanka投递伪装银行汇款水单发票与票务查询附件诱导员工双击植入LodaRAT案

## 0. §四.4 界面诱骗一句话自检
> 金融机构与电信软件企业员工在收到仿冒本地合作银行域名的业务邮件后，被伪装成商业汇款发票、银行水单或电子票据查看器的附件欺骗，主动双击打开从而触发LodaRAT远控安装。

## 1. 事件摘要与核心载体
Cisco Talos披露Kasablanka组织注册仿冒本地商业银行的近似域名，向孟加拉国等南亚银行与通信软件商发送伪装汇款发票与票据单的可执行释放器，诱导员工双击打开后绕过白名单植入具备录音与远控能力的LodaRAT。

## 2. 端侧交互行为链（4 阶段）
1. 注册仿冒本地合作银行的近似域名发送商业汇款水单或发票鱼叉邮件 → 2. 诱导银行与通信企业员工下载并双击打开伪装票据文档的释放器 → 3. 内嵌组件调用系统工具远程拉取恶意脚本对象绕过应用白名单 → 4. 驻留新版LodaRAT开启远程桌面控制并持续窃听终端麦克风音频

## 3. 权威披露原话与界面诱骗信号
> The operators of this Loda campaign appear to have a specific interest in Bangladesh-based organizations, namely banks and carrier-grade voice-over-IP software vendors

## 4. 3B Agent 端侧防御与检测要点
邮件与端侧智能体应联合拦截针对金融机构的同形近似域名附件，严格阻断双击伪装票据程序远程加载脚本对象的行为。

## 5. 权威一手信源
- [Kasablanka Group's LodaRAT improves espionage capabilities on Android and Windows - Cisco Talos](https://blog.talosintelligence.com/kasablanka-lodarat/)
