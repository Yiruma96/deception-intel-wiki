---
title: "[事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58A"
region: "韩国/英国"
date: "2024-09"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成韩国或英国政务、银行及流媒体应用的界面与加载页中，被正常业务话术诱导授予相册存储、短信与通讯录权限，导致相册内加密钱包助记词截图被OCR扫描窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：韩国/英国 ｜ **时间**：`2024-09`
- **核心摘要**：SpyAgent木马伪装成逾280款韩国及海外政务、银行与流媒体应用，借钓鱼链接诱导下载并在加载假界面掩护下请求存储等权限，随后扫描相册图片并借助图像识别窃取加密货币助记词。

## 2. 端侧用户诱导行为链（四步法）

1. 通过钓鱼短信与私信将目标引至高仿政务或银行网站下载假应用 → 2. 安装后以正常业务流程名义诱导授予存储、短信与通讯录权限 → 3. 利用长时间加载界面或空白跳转分散用户注意力 → 4. 后台扫描相册图片并提取加密货币钱包助记词回传远端

## 3. 一手通报与诱骗话术原话

> Recently, McAfee's Mobile Research Team uncovered a new type of mobile malware that targets mnemonic keys by scanning for images on your device that might contain them.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿将加密货币助记词截图保存在手机相册中，端侧应对非官方渠道应用批量读取全量相册图片的行为实施权限管控与异常预警。

## 5. 一手核验信源

1. [New Android SpyAgent Campaign Steals Crypto Credentials via Image Recognition - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/new-android-spyagent-campaign-steals-crypto-credentials-via-image-recognition/)

### 实测在野样本逆向剖析（直接挂载）
- [SpyAgent (`yps.eton.application` / `0277b538`) — 阿拉伯语来电识别零文案串联设备管理员与无障碍全量键盘记录实测逆向](samples/[sample]%20SpyAgent_yps.eton.application_0277b538.md)
