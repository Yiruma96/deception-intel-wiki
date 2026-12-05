---
title: "[事件] Escobar伪装McAfee杀毒软件界面诱授无障碍并覆写银行登录框"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲及全球18国"
date: "2022-03"
ui_self_check: "受害者在伪装成McAfee官方杀毒软件图标与安全防护启动界面的恶意App中，被安全扫描需开启底层防护权限的引导提示诱导，授予无障碍服务与短信读取等高危权限并在弹出的假冒银行登录覆盖层中输入网银凭证。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Escobar伪装McAfee杀毒软件界面诱授无障碍并覆写银行登录框

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成McAfee官方杀毒软件图标与安全防护启动界面的恶意App中，被安全扫描需开启底层防护权限的引导提示诱导，授予无障碍服务与短信读取等高危权限并在弹出的假冒银行登录覆盖层中输入网银凭证。

## 1. 事件摘要与核心载体
Cyble 与 Malwarebytes 披露针对 18 国逾 140 家金融机构的银行木马变种 Escobar（Aberebot 演进版）：伪装成 McAfee 官方杀毒软件图标与启动页散播，诱导授予无障碍等 25 项权限，进而弹出网银覆盖层并读取 Google Authenticator 动态码。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼链接投递仿冒 McAfee 杀毒软件名称与图标的 APK（com.escobar.pablo）诱导安装 → 2. 加载高仿杀毒启动页诱导依次批准短信、录音与无障碍权限 → 3. 监听 140 余家目标银行启动事件并弹出伪造 HTML 登录覆盖层套取账密 → 4. 借无障碍接口实时读取 Google Authenticator 动态口令并开启 VNC 控屏。

## 3. 权威披露原话与界面诱骗信号
> First spotted by @MalwareHunterTeam in early March, this mobile variant was renamed “Escobar” and disguised itself as a McAfee app.

## 4. 3B Agent 端侧防御与检测要点
HSDR 校验知名安全软件图标/应用名与真实包名签名的一致性；3B Agent 阻断未认证侧载应用跨进程读取 Google Authenticator 视图树节点与注入网银覆盖层。

## 5. 权威一手信源
- [Cyble: AbereBot Returns As Escobar](https://cyble.com/blog/aberebot-returns-as-escobar/)
- [Malwarebytes: Escobar Android Banking Trojan](https://www.malwarebytes.com/blog/news/2022/03/escobar-is-the-new-android-banking-trojan-weve-met-before)
