---
title: "[事件] ESET半年度威胁报告揭示macOS密码与钱包窃取木马暴涨127%及Google广告伪装正版软件诱导下载主航道案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS与跨平台数字货币持有者"
date: "2025-01"
hop: "Hop-107B"
ui_self_check: "Mac加密资产持有者在Google搜索常用办公、通讯或看盘工具时点击外观逼真的赞助广告，进入高仿官网被诱导下载伪装正版软件的AMOS及其模仿变种安装器，推动macOS端密码窃取木马（PSW）检出量半年内暴涨127%。"
---

# [事件] ESET半年度威胁报告揭示macOS密码与钱包窃取木马暴涨127%及Google广告伪装正版软件诱导下载主航道案

## 0. §四.4 界面诱骗一句话自检
> Mac加密资产持有者在Google搜索常用办公、通讯或看盘工具时点击外观逼真的赞助广告，进入高仿官网被诱导下载伪装正版软件的AMOS及其模仿变种安装器，推动macOS端密码窃取木马（PSW）检出量半年内暴涨127%。

## 1. 事件摘要与核心载体
ESET在半年度全球威胁报告加密资产专题中公布了一组直观反映macOS端侧诱骗攻击烈度跃迁的权威遥测数据：在全平台（Windows、Android与macOS）加密窃密木马半年环比增长56%的大背景下，**macOS平台上的密码窃取木马（Password Stealing Ware，PSW）检出量在半年内录得惊人的`127%`暴涨**；报告明确指出，这一爆发主要由Telegram黑市按MaaS模式兜售的`AMOS (Atomic Stealer)`及其繁衍出的大量模仿者与改壳变种驱动，其核心端侧触达路径高度统一——攻击者在Google广告网络（Google Ad Network）购买看似完全正规的搜索推广位，将用户诱骗至高仿真软件官网下载伪装合法软件的恶意安装器，通过诱导绕过Gatekeeper与输入系统密码精准洗劫加密货币钱包扩展与浏览器凭据（同期东南亚移动端则涌现诱导拍摄人脸生物特征伪造Deepfake过审的`GoldPickaxe`）。

## 2. 端侧交互行为链（4 阶段）
1. 黑产买断Google广告网络热门工具词条展示高可信推广链接，将Mac目标引流至像素级仿冒软件着陆页 → 2. 诱导用户下载伪装正版桌面客户端的DMG/PKG安装器，按页面图文指引手动豁免Gatekeeper首次运行拦截 → 3. 启动AMOS或其众多MaaS模仿变种，弹出系统密码验证框骗取开机口令解锁Keychain → 4. 定向搜刮本机多款浏览器保存口令与Web3钱包私钥助记词，驱动macOS平台PSW检出量半年激增127%

## 3. 权威披露原话与界面诱骗信号
> ESET全球威胁报告遥测显示，跨三端加密窃密木马半年增长56%，其中macOS平台密码窃取软件（PSW）检出量暴涨127%，核心驱动力来自Telegram售卖的AMOS及其模仿变种通过Google广告网络诱骗用户从仿冒网站下载伪装合法软件的恶意安装器。

## 4. 3B Agent 端侧防御与检测要点
针对驱动macOS PSW翻倍增长的“搜索引擎广告 → 仿冒软件站 → 未公证/短命签名DMG”主航道，端侧3B Agent应在浏览器触发`.dmg`/`.pkg`文件下载瞬间自动校验下载源域名年龄、搜索广告重定向链（`gclid`参数跳转陌生新注册域名）并在Finder挂载前给出高危拦截提示。

## 5. 权威一手信源
- [ESET Threat Report: macOS Password Stealing Ware (PSW) Surges 127% Driven by Google Ad Network AMOS Lures - WeLiveSecurity](https://www.welivesecurity.com/en/cybersecurity/crypto-soaring-threats-how-keep-wallet-safe/)
