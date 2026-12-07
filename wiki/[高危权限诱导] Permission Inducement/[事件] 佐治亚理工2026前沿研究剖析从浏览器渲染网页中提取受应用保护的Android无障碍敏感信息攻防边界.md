---
title: "[事件] 佐治亚理工2026前沿研究剖析从浏览器渲染网页中提取受应用保护的Android无障碍敏感信息攻防边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-01"
hop: "Hop-127A"
ui_self_check: "即便原生金融App逐步加强无障碍防读取保护，当用户通过手机浏览器访问网银或高敏网页时，浏览器渲染出的DOM无障碍树仍可能被恶意无障碍服务跨边界提取并绕过应用级保护。"
---

# [事件] 佐治亚理工2026前沿研究剖析从浏览器渲染网页中提取受应用保护的Android无障碍敏感信息攻防边界

## 0. §四.4 界面诱骗一句话自检
> 即便原生金融App逐步加强无障碍防读取保护，当用户通过手机浏览器访问网银或高敏网页时，浏览器渲染出的DOM无障碍树仍可能被恶意无障碍服务跨边界提取并绕过应用级保护。

## 1. 事件摘要与核心载体
佐治亚理工学院（Georgia Tech）Brendan Saltaformaggio团队于2026年1月发表前沿安全研究《Extracting App-Protected Accessibility Information from Browser-Rendered Websites》：在回顾Cloak and Dagger、覆盖层恶意软件与网页社会工程检测脉络的基础上，聚焦现代Android生态中原生App加固后出现的新型跨边界泄露面——剖析当受保护的金融或隐私内容通过移动浏览器网页渲染呈现时，浏览器引擎暴露给Android无障碍子系统的语义节点如何被恶意无障碍服务提取，揭示应用级无障碍隔离在“App内WebView/外部浏览器渲染”场景下的真实防线缺口。

## 2. 端侧交互行为链（4 阶段）
1. 银行与高敏服务在原生Android界面逐步启用防无障碍读取加固，迫使攻击者寻找Web渲染侧门 → 2. 受害者通过手机浏览器或内嵌WebView打开网银、政务或支付验证网页 → 3. 已获无障碍权限的恶意应用监听浏览器进程渲染生成的无障碍节点树 → 4. 绕过原生App级无障碍隔离限制，直接从浏览器渲染层提取本应受保护的账号、OTP与交易信息

## 3. 权威披露核心信号与界面诱骗机制
> 2026前沿研究指出当受保护内容经移动浏览器网页渲染呈现时，浏览器暴露的DOM无障碍树可能成为恶意无障碍服务绕过原生App级防护的新泄密通道。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需将无障碍敏感节点脱敏保护从原生金融App延伸至移动浏览器中的高敏网银/支付/政务域名页面，阻断第三方无障碍服务跨进程抓取敏感Web DOM节点。

## 5. 权威一手信源
- [Extracting App-Protected Accessibility Information from Browser-Rendered Websites - Georgia Tech (2026)](https://saltaformaggio.ece.gatech.edu/publications/xu2025lock.pdf)
