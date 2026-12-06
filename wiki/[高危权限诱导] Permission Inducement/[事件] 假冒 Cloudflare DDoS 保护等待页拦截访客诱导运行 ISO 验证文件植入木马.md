---
title: "[事件] 假冒 Cloudflare DDoS 保护等待页拦截访客诱导运行 ISO 验证文件植入木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-62B"
region: "Global"
date: "2022-08"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 假冒 Cloudflare DDoS 保护等待页拦截访客诱导运行 ISO 验证文件植入木马

## 0. §四.4 界面诱骗一句话自检

> 普通访客浏览被挂马网站触发高仿Cloudflare DDoS保护拦截页，被“下载security_install.iso获取个人验证码”话术诱导双击挂载ISO并运行恶意可执行文件，植入远控与窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Global ｜ **时间**：`2022-08`
- **核心摘要**：攻击者向遭入侵的 WordPress 网站注入恶意 JS，向正常访客弹出高仿 Cloudflare DDoS 保护拦截页，要求下载名为 security_install.iso 的“安全验证程序”并在本地运行以获取个人验证码，实则静默植入 NetSupport RAT 与 RaccoonStealer。

## 2. 端侧用户诱导行为链（四步法）

1. 访客浏览被挂马网站触发高仿 Cloudflare DDoS 拦截页 → 2. 页面提示必须下载 security_install.iso 获取访问验证码 → 3. 受害者双击挂载 ISO 并运行内含恶意可执行文件 → 4. 系统遭静默植入 NetSupport 远控与 Raccoon 窃密木马

## 3. 一手通报与诱骗话术原话

> Once they do that, they are instructed to run it and enter the 'personal verification code' they receive from it into the fake page.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应建立强规则拦截任何网页以“人机/DDoS 验证”名义触发的 ISO、MSI 或 EXE 文件下载与挂载执行行为。

## 5. 一手核验信源

1. [Fake DDoS Pages On WordPress Sites Lead to Malicious Downloads - Sucuri Blog](https://blog.sucuri.net/2022/08/fake-ddos-pages-on-wordpress-lead-to-drive-by-downloads.html)
2. [Fake DDoS protection pages are delivering malware! - Help Net Security](https://www.helpnetsecurity.com/2022/08/22/fake-ddos-protection-malware/)
