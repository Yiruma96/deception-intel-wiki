---
title: "[事件] FjordPhantom借虚拟容器仿冒东南亚官方银行界面语音诱导盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "印尼/泰国/越南/新加坡/马来"
date: "2023-11"
ui_self_check: "受害者在短信链接下载的宿主虚拟容器银行App界面中，被冒充银行客服的呼叫中心人员实时电话引导话术欺骗，在被静默屏蔽风险弹窗的网银界面内输入登录凭证并执行大额转账。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] FjordPhantom借虚拟容器仿冒东南亚官方银行界面语音诱导盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害者在短信链接下载的宿主虚拟容器银行App界面中，被冒充银行客服的呼叫中心人员实时电话引导话术欺骗，在被静默屏蔽风险弹窗的网银界面内输入登录凭证并执行大额转账。

## 1. 事件摘要与核心载体
Promon 披露活跃于东南亚多国的 FjordPhantom 安卓银行木马（单户最高被骗约 1,000 万泰铢）：经短信诱导安装内置虚拟化容器的高仿银行 App，在容器内运行真银行客户端并 Hook 屏蔽风险弹窗，配合假客服来电引导受害者输入凭证完成转账。

## 2. 端侧交互行为链（4 阶段）
1. 短信与 IM 投递外观与官方手机银行一致的宿主 APK 诱导下载侧载 → 2. 启动后在虚拟容器中加载真实银行 APK 并 Hook 自动关闭安全告警弹窗 → 3. 呼叫中心假冒银行官方客服致电逐步指导操作容器内网银界面 → 4. 实时监控屏幕交互窃取登录口令与 OTP 或直接诱导完成大额转账。

## 3. 权威披露原话与界面诱骗信号
> A user is prompted to download an app that looks like their bank's own app. In reality, the downloaded app contains the real bank's Android app, but it is run in a virtual environment.

## 4. 3B Agent 端侧防御与检测要点
HSDR 检测非官方宿主进程通过虚拟文件系统加载金融 APK 及静默关闭风险提示框的异常特征；3B Agent 在通话状态下侧载容器渲染网银密码框与转账页时触发强阻断。

## 5. 权威一手信源
- [Promon: FjordPhantom Android Banking Malware](https://promon.io/security-news/fjordphantom-android-malware)
