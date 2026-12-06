---
title: "[事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "全球"
date: "2024-11"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] ClickFix 仿冒浏览器验证与报错弹窗滥用 mshta 加载远控木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在假浏览器报错或假人机验证网页中被验证指引诱导打开运行框并粘贴执行剪贴板中的mshta命令，内存加载AsyncRAT与XWorm远控木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：全球 ｜ **时间**：`2024-11`
- **核心摘要**：多起 ClickFix 战役通过假浏览器报错与假人机验证页劫持剪贴板，诱导受害者打开运行框粘贴执行，借助系统自带的 mshta 工具加载远控脚本并植入 AsyncRAT 与 XWorm。

## 2. 端侧用户诱导行为链（四步法）

1. 受害者因钓鱼链接或被黑网页进入假浏览器报错或假验证页面 → 2. 点击验证按钮后页面暗中将调用 mshta 的恶意命令写入剪贴板 → 3. 诱导用户通过快捷键打开运行框并粘贴回车执行 → 4. mshta 远程解析混淆脚本并内存加载 AsyncRAT 或 XWorm 获取主机控制权

## 3. 一手通报与诱骗话术原话

> If the clipboard payload was executed, MSHTA was executed to run the HTA script in a HTML file obfuscated with ProtWare HTML Guardian Personal Edition.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在终端利用应用程序控制策略禁用或严格审计 mshta 等系统离地执行工具，并拦截运行框发起的异常外连请求。

## 5. 一手核验信源

1. [ClickFix Malware & Social Engineering Threat Grows - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
2. [Unveiling Fake CAPTCHA and ClickFix Attacks - Splunk](https://www.splunk.com/ja_jp/blog/security/unveiling-fake-captcha-clickfix-attacks.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202603_FakeCaptcha_PureHVNC_InvBAT_568KB_DictAndCJKUnicode_EnvObf_7a2cb732|Windows 2026-03 FakeCaptcha 投递 PureHVNC 批处理 inv.bat（568 KB 英文词典+康熙部首/易经卦象 Unicode 空变量切割混淆实样）]]（`2026-03-31` | `Windows` | `7a2cb732e58e`）
- [[samples/[sample] ClickFix_202509_LummaStealer_YourFileIsReady_5xIPRecon_6bd0257f|ClickFix 2025-09 LummaStealer 假下载准备页（五路公网 IP 指纹探针 + 伪造只读下载链接复制陷阱实样）]]（`6bd0257f45b4`，`Windows`，永久落盘验证）
- [[samples/[sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e|[sample] ClickFix_2026Dec_SMPackage_GlobalThisVMObfJS_ba44ca2e（2026-12-05 最新ClickFix混淆JScript实样smpackage.js：165KB globalThis虚拟化混淆+XMLHTTP二阶段投递）]]（`sha256:ba44ca2e7aaa` · 本地实样已落盘）
- [[samples/[sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1|[sample] ClickFix_MoneyLoader_2026Dec_CloudflareWARP_AdoptiumJRE_4520efe1（2026-12-06 最新ClickFix二阶段deploy.ps1：伪装Cloudflare WARP安全更新+加Defender白名单+从GitHub直下官方OpenJDK 17运行恶意JAR）]]（`sha256:4520efe170d8` · 本地实样已落盘）
