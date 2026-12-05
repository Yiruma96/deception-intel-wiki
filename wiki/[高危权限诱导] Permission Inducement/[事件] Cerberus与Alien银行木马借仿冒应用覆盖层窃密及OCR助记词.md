---
title: "[事件] Cerberus与Alien银行木马借仿冒应用覆盖层窃密及OCR助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2024-11"
ui_self_check: "受害者在仿冒应用与覆盖层界面，被功能/安全提示诱授无障碍并输入密码，遭银行凭证、OCR 助记词与 2FA 窃取。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Cerberus与Alien银行木马借仿冒应用覆盖层窃密及OCR助记词

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒应用与覆盖层界面，被功能/安全提示诱授无障碍并输入密码，遭银行凭证、OCR 助记词与 2FA 窃取。

## 1. 事件摘要与核心载体
ESET 2024 下半年威胁报告显示 Cerberus 等安卓银行木马遥测增长 56%，通过仿冒工具诱导开启无障碍并弹出高仿银行/钱包覆盖层窃密。

## 2. 端侧交互行为链（4 阶段）
1. 安装伪装实用工具的恶意 App → 2. 弹窗提示开启无障碍服务 → 3. 在银行/钱包前台弹出高仿登录覆盖层 → 4. 窃取凭证并劫持 2FA。

## 3. 权威披露原话与界面诱骗信号
> Android banking trojans such as Cerberus grew by 56%.

## 4. 3B Agent 端侧防御与检测要点
端侧开启金融应用防悬浮窗覆盖保护，拦截非系统应用通过无障碍读取短信验证码与认证器内容。

## 5. 权威一手信源
- [ESET: H2 2024 Threat Report](https://www.eset.com/bg/business/threat-report/)
