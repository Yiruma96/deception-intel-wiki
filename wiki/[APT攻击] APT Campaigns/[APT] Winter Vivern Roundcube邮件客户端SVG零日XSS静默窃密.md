---
title: "[APT] Winter Vivern Roundcube邮件客户端SVG零日XSS静默窃密"
schema_version: "2.2"
hop: "Hop-32B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "欧洲/政府机构"
date: "2023-10"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-32B"
  - "APT"
---

# [APT] Winter Vivern Roundcube邮件客户端SVG零日XSS静默窃密

## 1. 事件摘要与核心载体
Winter Vivern 针对欧洲多国政府与智库的 Roundcube 网页邮箱服务器利用 CVE-2023-5631 跨站脚本零日漏洞，仅需受害者浏览一封构造的 SVG 邮件即可静默执行远端脚本，无需点击链接或下载附件即可窃取全部邮件内容。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向目标政务邮箱发送内嵌恶意 SVG 元素的普通外观邮件 → 2. 受害者在 Roundcube 网页端正常打开阅读该邮件（零额外交互） → 3. 触发存储型 XSS 加载远端恶意脚本并驻留当前会话 → 4. 静默遍历并外传收件箱内的敏感政务通信。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字邮件正文（重点在于纯预览触发而非社工诱导点击）。

## 4. 3B Agent 端侧防御与检测要点
及时修补网页邮箱服务端漏洞并启用严格内容安全策略（CSP）；端侧浏览器扩展阻断网页邮箱内发起的非同源未知脚本加载。

## 5. 权威一手信源
- [ESET Research: Winter Vivern Exploits Roundcube Zero-Day](https://www.eset.com/us/about/newsroom/research/eset-research-winter-vivern-attacks-roundcube-webmail-servers-of-governments-in-europe-through-zero-day-vulnerability/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202310_WinterVivern_RoundcubeZeroDayXSS_CVE20235631_Frametext_JS_05ae4c49|APT 2023-10 东欧 Winter Vivern（首次入库组织）Roundcube 网页邮箱零日 XSS 载荷 checkupdate.js（CVE-2023-5631 跨帧注入窃取全量邮件实样）]]（`05ae4c495c10` · `Web` · 本地实样已落盘）
