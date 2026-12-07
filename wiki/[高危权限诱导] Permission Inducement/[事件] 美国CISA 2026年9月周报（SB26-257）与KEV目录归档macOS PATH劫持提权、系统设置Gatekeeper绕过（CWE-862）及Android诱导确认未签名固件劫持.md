---
title: "[事件] 美国CISA 2026年9月周报（SB26-257）与KEV目录归档macOS PATH劫持提权、系统设置Gatekeeper绕过（CWE-862）及Android诱导确认未签名固件劫持"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国与全球"
date: "2026-09"
hop: "Hop-135A"
ui_self_check: "CISA 2026年9月漏洞周报SB26-257披露macOS应用以相对裸名调用sh/ioreg致低权攻击者借PATH劫持上下文提权、Android应用诱导单次确认后经未认证通道刷入未签名固件，并关联CISA KEV macOS系统设置Gatekeeper绕过（CWE-862）。"
---

# [事件] 美国CISA 2026年9月周报（SB26-257）与KEV目录归档macOS PATH劫持提权、系统设置Gatekeeper绕过（CWE-862）及Android诱导确认未签名固件劫持

## 0. §四.4 界面诱骗一句话自检
> CISA 2026年9月漏洞周报SB26-257披露macOS应用以相对裸名调用sh/ioreg致低权攻击者借PATH劫持上下文提权、Android应用诱导单次确认后经未认证通道刷入未签名固件，并关联CISA KEV macOS系统设置Gatekeeper绕过（CWE-862）。

## 1. 事件摘要与核心载体
美国网络安全与基础设施安全局（CISA）于2026年9月14日发布周报《Vulnerability Summary for the Week of September 7, 2026》（SB26-257），并结合CISA官方已知被利用漏洞目录（KEV），记录了三类跨端权限与信任边界失守风险：在macOS端，当高权宿主应用以裸名（bare name）而非绝对路径调用sh与ioreg时，低权限本地攻击者只需操纵PATH环境变量即可在宿主安全上下文中劫持执行任意二进制；CISA KEV亦归档了macOS系统偏好设置逻辑缺陷（CWE-862）导致的Gatekeeper在野绕过；在Android端，披露攻击者仿冒设备并诱导用户点击一次确认后即可经未认证且未签名更新通道强制推送恶意固件（CVE-2026-77974同批）。

## 2. 端侧交互行为链（4 阶段）
1. macOS端低权载荷探测高权应用裸名调用sh/ioreg的PATH解析缺陷，或借CWE-862系统设置逻辑缺陷在野绕过Gatekeeper检查 → 2. Android端攻击者伪造关联外设并诱导用户在配套App上点击单次确认弹窗 → 3. 分别在macOS高权上下文中借PATH优先路径劫持执行任意二进制，或在Android端经未认证未签名通道推送恶意固件 → 4. 实现跨权限边界的静默控制与持久化植入

## 3. 权威披露核心信号与界面诱骗机制
> CISA SB26-257与KEV目录归档macOS裸名调用sh/ioreg引发的PATH提权劫持、CWE-862在野Gatekeeper绕过及Android诱导单次确认刷入未签名固件风险。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应审计macOS高权进程调用外部命令行工具是否强制使用绝对路径，HSDR需拦截异常PATH重定向与非签名外设固件刷写请求。

## 5. 权威一手信源
- [Vulnerability Summary for the Week of September 7, 2026 (SB26-257) - CISA](https://www.cisa.gov/news-events/bulletins/sb26-257)
- [Known Exploited Vulnerabilities Catalog (macOS Gatekeeper Bypass CWE-862) - CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?search_api_fulltext=CVE-2026-27771&f%5B0%5D=vendor_project%3A796&page=4)
