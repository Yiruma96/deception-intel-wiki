---
title: "[事件] Promon解析PlayPraetor与SpyAgent冒充官方商店及客服直连诱开无障碍穿越应用沙箱与银行内生防护机制案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-05"
hop: "Hop-111A"
ui_self_check: "受害者点击短信钓鱼进入高仿Google Play页面或接到冒充品牌客服的指导电话，按指引重装重打包应用并开启无障碍权限以“打通安全校验”，随后真网银打开瞬间被伪造登录覆盖层截获账号与助记词。"
---

# [事件] Promon解析PlayPraetor与SpyAgent冒充官方商店及客服直连诱开无障碍穿越应用沙箱与银行内生防护机制案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击短信钓鱼进入高仿Google Play页面或接到冒充品牌客服的指导电话，按指引重装重打包应用并开启无障碍权限以“打通安全校验”，随后真网银打开瞬间被伪造登录覆盖层截获账号与助记词。

## 1. 事件摘要与核心载体
Promon 安全研究团队结合 `PlayPraetor` 与 `SpyAgent` 两类活跃移动金融威胁，从端侧界面信任与系统沙箱对抗维度剖析了现代银行木马为何无需系统漏洞即可击穿传统查杀防线。攻击者先搭建高仿 Google Play 商店或银行/政务/流媒体官网诱导下载重打包 APK，甚至直接由假客服人员致电一对一教唆开启无障碍服务（`Accessibility Services`）以合法穿透安卓应用沙箱隔离；一旦获权，木马持续监听前台目标应用，在真银行或加密钱包拉起的瞬间无缝铺设同款登录覆盖层并注入自动化触摸事件，使受害者在以为操作正版应用的错觉下交出网银口令与加密助记词。报告同时提出银行应用必须从内而外构建反屏幕阅读器滥用、反覆盖层遮挡与反恶意输入注入的纵深内生防护。

## 2. 端侧交互行为链（4 阶段）
1. **L0 仿冒Google Play钓鱼页与假客服语音双轨触达**：通过短信链接导向克隆商店页，或由假冒客服直接联系受害者以“版本异常/账号重验”诱导安装重打包 APK。
2. **L1 客服手把手教唆开启无障碍穿透沙箱**：在电话或应用内向导中说服用户授予无障碍权限，借操作系统辅助功能合法跨越应用间数据隔离墙。
3. **L2–L3 前台包名监听与像素级假登录覆盖层切换**：当监测到目标网银或加密钱包启动时，瞬时覆盖高仿登录/助记词恢复页截获凭据。
4. **L4 注入自动化触摸事件完成盗刷与端侧内生对抗**：利用无障碍自动点击执行转账，需依托金融应用内生的触摸来源校验与覆盖层感知机制予以阻断。

## 3. 权威披露原话与界面诱骗信号
> Promon 指出，PlayPraetor 与 SpyAgent 并不破坏真网银安装包，而是利用无障碍与悬浮覆盖层在界面信任层实施精准劫持，说明单纯依靠事后病毒库扫描已不足以保护移动端金融交易。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测重打包应用包名/签名异常以及同时申请无障碍、悬浮窗与外部存储相册读取（窃取助记词截图）的高危权限簇。
- **page-tagger（页面打标）**：对浏览器内高仿 Google Play 绿标下载页却触发直接 `.apk` 下载的网页实施实时阻断，并在通话期间拦截跳转系统无障碍设置页。
- **HSDR + 3B Agent**：在金融应用关键登录与助记词展示页开启 `FLAG_SECURE`、反覆盖层遮挡检测与非物理触摸事件拒收。

## 5. 权威一手信源
- [PlayPraetor Malware: Interface-Level Overlay Attacks, Accessibility Abuse & In-App Protection - Promon](https://promon.io/security-news/playpraetor-malware-why-banking-apps-need-protection-from-the-inside-out)
- [Mobile Malware Threats: Fake Google Play Pages, Customer Service Accessibility Coaching & SpyAgent Mnemonic Theft - Promon](https://promon.io/security-news/mobile-malware-2025)
