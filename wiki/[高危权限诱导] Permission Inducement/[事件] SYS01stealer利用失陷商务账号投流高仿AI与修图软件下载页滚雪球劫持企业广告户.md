---
title: "[事件] SYS01stealer利用失陷商务账号投流高仿AI与修图软件下载页滚雪球劫持企业广告户"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球企业营销团队与个人终端"
date: "2024-10"
ui_self_check: "受害者在Facebook与YouTube刷到的知名AI工具或修图软件推广广告落地页界面，被“免费下载桌面专业版”按钮诱导下载解压运行伪装安装包，致浏览器会话与Meta商务广告账户被劫持。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] SYS01stealer利用失陷商务账号投流高仿AI与修图软件下载页滚雪球劫持企业广告户

## 0. §四.4 界面诱骗一句话自检
> 受害者在Facebook与YouTube刷到的知名AI工具或修图软件推广广告落地页界面，被“免费下载桌面专业版”按钮诱导下载解压运行伪装安装包，致浏览器会话与Meta商务广告账户被劫持。

## 1. 事件摘要与核心载体
Morphisec 与 Bitdefender 披露 SYS01stealer 自繁殖恶意广告网络：利用已盗取的 Meta 商业广告账户在 Facebook、YouTube 投放近百个高仿 AI 视频生成、照片编辑与办公软件广告，诱导用户从逼真落地页下载运行白加黑侧载压缩包，窃取 Cookie 并直接接管受害者的商业广告账户投入下一轮恶意广告扩散。

## 2. 端侧交互行为链（4 阶段）
1. 控制已失陷企业广告账户在主流社媒精准投放高仿 AI 与修图软件推广广告 → 2. 点击广告跳转高仿软件官网落地页诱导下载解压伪装安装压缩包 → 3. 双击运行后经合法白程序侧加载执行 PHP/Python 窃密组件搜刮浏览器凭据 → 4. 劫持受害者登录态下的商务广告管理账户并复用该账户继续自动投流扩散。

## 3. 权威披露原话与界面诱骗信号
> Each compromised Facebook business account can be repurposed to promote additional malicious ads, amplifying the reach of the campaign.

## 4. 3B Agent 端侧防御与检测要点
对从社媒信息流广告跳转下载的压缩包内“白程序 EXE + 未签名侧载 DLL + 嵌入式脚本解释器”组合执行行为阻断，隔离企业广告投放专用浏览器。

## 5. 权威一手信源
- [Morphisec: How SYS01 Stealer Hijacks Facebook Business Accounts](https://www.morphisec.com/blog/sys01stealer-facebook-info-stealer/)
- [The Hacker News (Bitdefender): Malvertising Hijacks Accounts to Spread SYS01stealer](https://thehackernews.com/2024/10/malvertising-campaign-hijacks-facebook.html)
