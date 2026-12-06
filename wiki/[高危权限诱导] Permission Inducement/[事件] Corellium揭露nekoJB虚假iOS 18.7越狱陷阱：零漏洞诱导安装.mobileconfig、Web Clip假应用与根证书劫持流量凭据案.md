---
title: "[事件] Corellium揭露nekoJB虚假iOS 18.7越狱陷阱：零漏洞诱导安装.mobileconfig、Web Clip假应用与根证书劫持流量凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-112B"
ui_self_check: "号称支持最新iOS 18.7的“nekoJB越狱工具”官网诱导用户反复下载安装.mobileconfig配置描述文件、桌面Web Clip书签与自定义根证书，在毫无内核漏洞利用的情况下从信任层彻底击穿流量与账号防线。"
---

# [事件] Corellium揭露nekoJB虚假iOS 18.7越狱陷阱：零漏洞诱导安装.mobileconfig、Web Clip假应用与根证书劫持流量凭据案

## 0. §四.4 界面诱骗一句话自检
> 号称支持最新iOS 18.7的“nekoJB越狱工具”官网诱导用户反复下载安装.mobileconfig配置描述文件、桌面Web Clip书签与自定义根证书，在毫无内核漏洞利用的情况下从信任层彻底击穿流量与账号防线。

## 1. 事件摘要与核心载体
NHI Management Group 援引 Corellium 深度调查（`nekoJB Jailbreak Scam`），剖析了针对最新苹果系统（宣称支持 `iOS 18.7`）的虚假越狱配置描述文件诈骗链。此类攻击根本无需昂贵的内核 0-day 漏洞，而是直接瞄准操作系统的**配置信任层（Trust Layer）**：攻击者通过社交媒体和搜索引擎推广虚假越狱门户，以“一键解锁越狱商店”为饵，诱导用户反复下载并手动批准安装 **`.mobileconfig` 配置描述文件**、伪装成原生越狱 App 的桌面 **Web Clip** 以及**恶意根证书（Root Certificate）**，同时夹带捐款支付诱饵与多次重定向广告。一旦受害者被引导在系统设置批准该描述文件并信任根证书，攻击者即可在不触发传统代码执行告警的情况下重路由设备流量、实施 HTTPS 中间人窃听并定向钓鱼收割 Apple ID 与金融凭据。

## 2. 端侧交互行为链（4 阶段）
1. **L0 热门新版系统“一键越狱”诱饵引流**：搭建声称支持 `iOS 18.7` 的 `nekoJB` 越狱官网，精准吸引追求越狱解锁插件的苹果用户。
2. **L1 诱导反复下载批准.mobileconfig与根证书**：点击下载越狱工具后并非安装包，而是要求前往系统设置批准安装携带 Web Clip、代理/VPN 与根证书的 `.mobileconfig`。
3. **L2 桌面Web Clip伪装原生越狱图标持续导流**：描述文件在主屏生成酷似真实越狱应用的图标，打开实为钓鱼网页继续诱导输入账号密码或支付所谓“解锁捐款”。
4. **L4 信任层失陷引发流量中间人与凭据收割**：若用户进一步开启根证书完全信任，设备所有 HTTPS 通信与登录路径均暴露在攻击者可控中间人之下。

## 3. 权威披露原话与界面诱骗信号
> Corellium 案例分析一针见血地指出，虚假越狱骗局根本不依赖代码漏洞，而是通过诱导用户亲手安装 .mobileconfig、Web Clip 与根证书在配置信任层瓦解了苹果安全模型。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：对非受管设备下载的 `.mobileconfig` 重点检测是否同时捆绑 `com.apple.webClip.managed` 伪应用书签、`com.apple.security.root` 根证书与代理重定向字段。
- **page-tagger（页面打标）**：将所有宣称“免电脑/在线一键越狱最新系统、需先安装描述文件或捐赠解锁”的网站直接打上高危配置欺诈红标。
- **HSDR + 3B Agent**：严控个人与办公苹果设备的 `.mobileconfig` 安装权限，一旦检测到“关于本机 -> 证书信任设置”新增非企业受管根 CA 立即高亮告警并引导撤销。

## 5. 权威一手信源
- [Fake iOS 18.7 Jailbreak Scams (nekoJB): Exploiting Trust Layer via .mobileconfig Profiles, Web Clips & Root Certificates - NHI / Corellium](https://nhimg.org/community/identity-beyond-iam/fake-ios-jailbreak-scams-what-mobile-security-teams-need-to-know/)
