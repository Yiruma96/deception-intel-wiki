---
title: "[事件] FrigidStealer借被黑网站假冒浏览器更新定向投递macOS窃密木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2025-02"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] FrigidStealer借被黑网站假冒浏览器更新定向投递macOS窃密木马

## 1. 事件摘要与核心载体
Proofpoint 2025 年 2 月披露威胁组织 TA2727 借助流量分发系统（TDS）在被入侵网站按浏览器指纹定向推送假冒 Chrome/Safari 更新 `.dmg`，内置 Go/Wails 编写的自签名 FrigidStealer，通过假密码框窃取登录口令、Safari Cookie、Apple Notes 与钱包文件。

## 2. 端侧交互行为链（4 阶段）
1. 访问被注入脚本的合法站点，经 TDS 筛选跳转至对应浏览器的假更新页面 → 2. 下载并挂载 `.dmg`，按图文指引右键“打开”放行自签名应用 → 3. 调用 AppleScript/`osascript` 弹出假密码框套取系统口令 → 4. 打包窃取浏览器 Cookie、桌面文档及 Apple Notes 外传控制端。

## 3. 权威披露原话与诱骗信号
> Upon execution, FrigidStealer uses Apple script files and osascript to prompt the user to enter their password, and then to gather data including browser cookies

## 4. 3B Agent 端侧防御与检测要点
浏览器更新仅通过应用内置更新机制完成，绝不从第三方弹窗下载 `.dmg`；端侧对 Go/Wails 自签名应用调用 `osascript` 弹窗索密触发强拦截。

## 5. 权威一手信源
- [Proofpoint: Update on Fake Updates & FrigidStealer](https://www.proofpoint.com/us/blog/threat-insight/update-fake-updates-two-new-actors-and-new-mac-malware)
- [Picus Security: FrigidStealer Explained](https://www.picussecurity.com/resource/blog/frigidstealer-explained-macos-infostealer-and-gatekeeper-bypass)
