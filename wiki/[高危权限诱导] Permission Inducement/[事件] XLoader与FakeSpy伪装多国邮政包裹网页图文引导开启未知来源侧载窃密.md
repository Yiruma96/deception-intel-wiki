---
title: "[事件] XLoader与FakeSpy伪装多国邮政包裹网页图文引导开启未知来源侧载窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "日韩/港台/欧美"
date: "2022-04"
ui_self_check: "受害者在仿冒邮政运营商短信打开的包裹查询移动网页界面，被“下载邮政官方App追踪包裹”及分步系统设置截图诱导，手动开启未知来源安装并授予短信与通讯录权限导致金融凭据被窃。"
tags:
  - "Hop-52B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] XLoader与FakeSpy伪装多国邮政包裹网页图文引导开启未知来源侧载窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒邮政运营商短信打开的包裹查询移动网页界面，被“下载邮政官方App追踪包裹”及分步系统设置截图诱导，手动开启未知来源安装并授予短信与通讯录权限导致金融凭据被窃。

## 1. 事件摘要与核心载体
Trend Micro 深度追踪互联安卓木马家族 XLoader 与 FakeSpy 的全球演进：针对日本、韩国、港台及欧美用户冒充各国邮政机构群发短信，落地高仿邮政追踪页诱导下载 APK，配本地语言图文指引开启未知来源安装，运行后窃取短信、身份证件与网银登录信息并继续裂变群发。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒日美欧邮政服务商群发包裹投递异常短信诱导点击短链 → 2. 高仿邮政移动网页提示需下载官方追踪客户端并展示未知来源安装图文教程 → 3. 受害者侧载运行伪装邮政 APK 并批准短信拦截、通讯录与悬浮窗权限 → 4. 弹出网银/运营商钓鱼框窃取凭据并遍历通讯录裂变群发。

## 3. 权威披露原话与界面诱骗信号
> FakeSpy, an Android malware that used SMS as an entry point to launch info-stealing attacks impersonating postal services.

## 4. 3B Agent 端侧防御与检测要点
端侧识别短信跳转仿冒邮政网页直接下发 APK 的典型 FakeSpy/XLoader 链路，阻断非官方商店物流应用申请短信读取与覆盖层权限。

## 5. 权威一手信源
- [Trend Micro Whitepaper: Evolution of XLoader and FakeSpy](https://documents.trendmicro.com/assets/pdf/wp-evolution-of-xloader-and-fakespy-two-interconnected-android-malware-families.pdf)
