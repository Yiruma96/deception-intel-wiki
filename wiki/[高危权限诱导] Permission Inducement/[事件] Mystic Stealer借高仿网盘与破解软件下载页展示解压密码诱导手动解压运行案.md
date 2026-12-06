---
title: "[事件] Mystic Stealer借高仿网盘与破解软件下载页展示解压密码诱导手动解压运行案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-04"
hop: "Hop-69B"
ui_self_check: "受害者在黑帽搜索排名导向的高仿网盘与破解专业软件下载落地页下载嵌套压缩包后，对照外层图片或页面展示的解压密码手动输入密码解压内层加密包并双击运行加载器，导致浏览器与加密钱包凭据被盗。"
---

# [事件] Mystic Stealer借高仿网盘与破解软件下载页展示解压密码诱导手动解压运行案

## 0. §四.4 界面诱骗一句话自检
> 受害者在黑帽搜索排名导向的高仿网盘与破解专业软件下载落地页下载嵌套压缩包后，对照外层图片或页面展示的解压密码手动输入密码解压内层加密包并双击运行加载器，导致浏览器与加密钱包凭据被盗。

## 1. 事件摘要与核心载体
攻击者利用黑帽SEO将高仿网盘与破解专业软件下载页推至搜索前列，诱导用户下载双层嵌套压缩包，并展示图片密码引导用户手动输入密码解压以绕过网关与杀软静态查杀，双击运行后触发Mystic Stealer搜刮浏览器与钱包数据。

## 2. 端侧交互行为链（4 阶段）
1. 搜索免费或破解专业软件进入黑帽SEO高仿网盘下载落地页 → 2. 点击下载双层压缩包并查看界面或内置图片展示的解压密码 → 3. 在解压弹窗手动输入密码绕过静态查杀并双击运行加载器 → 4. 内存解密执行Mystic Stealer窃取浏览器会话与加密钱包

## 3. 权威披露原话与界面诱骗信号
> This secondary ZIP archive is password-protected and the password is located in an image inside the first ZIP archive.

## 4. 3B Agent 端侧防御与检测要点
严禁下载运行附带明文解压密码提示的非官方软件压缩包，端侧应在加密归档解压落地瞬间对释放的可执行文件实施动态行为拦截。

## 5. 权威一手信源
- [Black Hat SEO Leveraged to Distribute Malware | ThreatLabz - Zscaler](https://www.zscaler.com/jp/blogs/security-research/black-hat-seo-leveraged-distribute-malware)
- [Mystic Stealer Revisited | ThreatLabz - Zscaler](https://www.zscaler.com/blogs/security-research/mystic-stealer-revisited)
