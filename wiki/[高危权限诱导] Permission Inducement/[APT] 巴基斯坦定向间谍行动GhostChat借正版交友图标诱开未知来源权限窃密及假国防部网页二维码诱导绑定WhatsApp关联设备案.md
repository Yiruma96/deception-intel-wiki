---
title: "[APT] 巴基斯坦定向间谍行动GhostChat借正版交友图标诱开未知来源权限窃密及假国防部网页二维码诱导绑定WhatsApp关联设备案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "南亚（巴基斯坦政军与特定目标）"
date: "2026-01"
hop: "Hop-104A"
ui_self_check: "受害者受浪漫交友聊天引流手动开启“允许安装未知来源应用”侧载盗用正版交友软件图标的空壳GhostChat授予通讯录与存储权限，或访问仿冒国防部网站按页面指引打开手机WhatsApp扫描二维码，导致账号被静默绑定至攻击者异地设备且仅留下一条极易忽略的状态栏已关联设备通知。"
---

# [APT] 巴基斯坦定向间谍行动GhostChat借正版交友图标诱开未知来源权限窃密及假国防部网页二维码诱导绑定WhatsApp关联设备案

## 0. §四.4 界面诱骗一句话自检
> 受害者受浪漫交友聊天引流手动开启“允许安装未知来源应用”侧载盗用正版交友软件图标的空壳GhostChat授予通讯录与存储权限，或访问仿冒国防部网站按页面指引打开手机WhatsApp扫描二维码，导致账号被静默绑定至攻击者异地设备且仅留下一条极易忽略的状态栏已关联设备通知。

## 1. 事件摘要与核心载体
ESET研究团队揭露针对巴基斯坦目标的双轨社交工程移动监控行动：其一，从未上架Google Play的定向间谍软件`GhostChat`盗用合法交友软件图标，通过恋爱交友话术诱骗目标手动开启Android“安装未知来源应用”权限完成侧载，应用内部不含原版交友核心逻辑，专职诱骗运行时权限窃取本地隐私文件与通讯录；其二，同步披露的跨设备会话劫持链架设高仿国防部（Ministry of Defence）官方网站展示动态二维码，诱导目标使用手机WhatsApp扫码登录核验（与GREF组织使用`BadBazaar`静默自动关联Signal异曲同工）——扫码瞬间受害者WhatsApp全量历史与实时消息即同步至攻击者终端，端侧仅在一段时间后弹出一栏常规的“已关联新设备”状态栏系统通知。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过社交情感诱导（Romance Lure）或发送仿冒国防部政务通知链接接触巴基斯坦高价值目标 → 2. 路径A：诱导在系统设置放行未知来源安装权限，侧载盗用正版交友图标的无功能间谍壳`GhostChat`索取敏感读取权限 → 3. 路径B：在假冒国防部网页动态渲染WhatsApp Web配对二维码，以身份核验名义诱导受害者用手机端扫码授权 → 4. 攻击者异地浏览器完整镜像受害者端到端加密聊天记录，而受害者若未留意或被其他恶意应用消除了“已关联新设备”通知则长期失陷

## 3. 权威披露原话与界面诱骗信号
> ESET威胁研究报告披露，针对巴基斯坦的定向行动一方面利用盗用合法交友图标但缺失原功能的GhostChat诱导手动开启未知来源侧载窃密，另一方面架设假冒国防部网站诱导扫描二维码关联WhatsApp设备（并对比了BadBazaar自动关联Signal手法）。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别非`web.whatsapp.com`官方域名嵌入实时中继配对二维码的政务/福利钓鱼页，并在端侧3B Agent捕捉到即时通讯应用内触发相机扫码且访问源来自外部浏览器链接时，强弹“扫码将向他人同步您的全部聊天记录”语音级防诈提醒。

## 5. 权威一手信源
- [Love? Actually: GhostChat Fake Dating App Spyware & Fake Ministry of Defence WhatsApp QR-Linking in Pakistan - ESET](https://www.eset.com/blog/en/research/love-actually-fake-dating-app-used-lure-targeted-spyware-campaign-pakistan/)
