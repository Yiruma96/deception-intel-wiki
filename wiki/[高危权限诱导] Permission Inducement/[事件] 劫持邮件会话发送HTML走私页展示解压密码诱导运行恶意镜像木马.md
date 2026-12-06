---
title: "[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-67B"
region: "全球"
date: "2022-12"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-67B"
  - "端侧界面诱骗"
---

# [事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在本地浏览器打开的HTML邮件附件预览界面，被页面提示的文件保存弹窗与明文解压密码诱导，手动保存并输入密码解压运行QakBot恶意载荷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-67B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-12`
- **核心摘要**：攻击者劫持历史邮件发送内嵌脚本的HTML附件，受害者在浏览器打开后页面自动弹窗保存加密压缩包并直接展示解压密码，诱导其手动输入密码解压并运行木马。

## 2. 端侧用户诱导行为链（四步法）

1. 劫持历史邮件线程投递HTML附件 → 2. 浏览器本地解码重构加密压缩包并弹出保存框 → 3. 页面同步展示文档访问口令诱导手动解压 → 4. 受害者打开内含快捷方式触发木马加载

## 3. 一手通报与诱骗话术原话

> The HTML attachment also displays a password that the victim must use to open the encrypted zip archive that was constructed locally on the victim's machine.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在邮件网关拦截含内嵌二进制重构逻辑的HTML附件，并管控终端对外部镜像与脚本快捷方式的执行。

## 5. 一手核验信源

1. [HTML smugglers turn to SVG images - Cisco Talos Blog](https://blog.talosintelligence.com/html-smugglers-turn-to-svg-images/)
2. [An anatomy of HEAT attacks used by Qakbot campaigns - Menlo Security](https://www.menlosecurity.com/blog/an-anatomy-of-heat-attacks-used-by-qakbot-campaigns)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] HTMLSmuggling_PO10272026_c5f48ff4]] — 2026-10-27 捕获的 1.44 MB 采购单（PO）主题 HTML 走私样本，完全离线无外联请求，借“在线预览不可用”与 7 秒进度延迟伪造 `File scanned and confirmed virus free` 绿标背书，在浏览器内存中将 Base64 拼装为双扩展名可执行脚本 `PO10272026.PDF.cmd` 自动落盘并指导受害者前往下载目录双击。
