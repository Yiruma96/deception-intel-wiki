---
title: "[事件] AMOS高仿苹果iTunes商店页面推广并将敏感字符串与核心逻辑转移至Python投放器剥离主Mach-O静态特征案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球社交广告与开源托管平台"
date: "2024-09"
hop: "Hop-107B"
ui_self_check: "Mac用户在社交平台X点击推广广告跳入外观酷似苹果官方iTunes Store的软件下载页，下载运行后由于木马开发者故意将关键索密字符串与函数全部剥离转移进外层Python投放器而对主Mach-O二进制实施全混淆，传统只扫Mach-O特征码的静态杀软被轻易绕过。"
---

# [事件] AMOS高仿苹果iTunes商店页面推广并将敏感字符串与核心逻辑转移至Python投放器剥离主Mach-O静态特征案

## 0. §四.4 界面诱骗一句话自检
> Mac用户在社交平台X点击推广广告跳入外观酷似苹果官方iTunes Store的软件下载页，下载运行后由于木马开发者故意将关键索密字符串与函数全部剥离转移进外层Python投放器而对主Mach-O二进制实施全混淆，传统只扫Mach-O特征码的静态杀软被轻易绕过。

## 1. 事件摘要与核心载体
Sophos X-Ops在追踪`Atomic macOS Stealer`（连同竞争对手`MetaStealer`、`KeySteal`与`CherryPie`）基础设施与反检测演进时揭示了两项关键欺骗与免杀手法：在前端分发侧，恶意广告商在社交平台X（原Twitter）大举投放推广链接，落地页专门**像素级仿照苹果官方`iTunes Store`应用详情页排版**（并同步滥用GitHub仓库与开放目录托管伪装正版软件的样本，同一域名对Windows访客则分流投递`Rhadamanthys`）；在端侧代码结构侧，对比早期函数名清晰可读的Mach-O版本，新版AMOS不仅全面混淆了主二进制中的函数符号与字符串，还引入一枚前置**`Python Dropper`（Python投放器）**——将原本极易触发YARA静态规则的关键索密字符串与调度函数从主Mach-O剥离转移至外层Python脚本中动态拼接执行。

## 2. 端侧交互行为链（4 阶段）
1. 在社交平台X投放恶意广告，将Mac点击者引流至高度仿冒苹果官方`iTunes Store`视觉风格的软件下载着陆页 → 2. 诱导用户下载伪装常用桌面软件的安装包并按页面提示绕过首次启动限制 → 3. 先由外层`Python Dropper`解释执行包含敏感系统路径与密码弹窗话术的动态逻辑，再拉起全符号混淆的精简Mach-O核心 → 4. 规避针对单一Mach-O二进制的静态字符串扫描，将窃得的钥匙串与钱包数据汇总至带凭据保护的可视化C2面板

## 3. 权威披露原话与界面诱骗信号
> Sophos X-Ops追踪报告披露，AMOS运营商利用X平台恶意广告将用户导向酷似苹果iTunes Store的克隆页面，并在新版中通过全面混淆函数名及引入Python Dropper承载关键字符串与函数来逃避针对主Mach-O二进制的静态检测。

## 4. 3B Agent 端侧防御与检测要点
在page-tagger层阻断非`apple.com`域名复刻`iTunes Store / Mac App Store`官方下载界面的高仿钓鱼站，并在端侧SG静态与动态混合引擎中将DMG/应用包内捆绑的`.py`脚本与Mach-O二进制纳入统一跨语言联合调用图审查。

## 5. 权威一手信源
- [Atomic macOS Stealer Distribution via iTunes Store Clones & Function Migration to Python Droppers - Sophos X-Ops](https://www.sophos.com/en-us/blog/atomic-macos-stealer-leads-sensitive-data-theft-on-macos)
