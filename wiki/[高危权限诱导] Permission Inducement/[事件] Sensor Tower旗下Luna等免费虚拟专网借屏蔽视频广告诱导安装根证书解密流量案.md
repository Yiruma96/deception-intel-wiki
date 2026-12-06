---
title: "[事件] Sensor Tower旗下Luna等免费虚拟专网借屏蔽视频广告诱导安装根证书解密流量案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-03"
hop: "Hop-85A"
ui_self_check: "受害者在Luna虚拟专网与去广告应用内看到开启YouTube去广告扩展横幅，被诱导批准系统VpnService连接请求并进入安全设置手动导入根证书。"
---

# [事件] Sensor Tower旗下Luna等免费虚拟专网借屏蔽视频广告诱导安装根证书解密流量案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Luna虚拟专网与去广告应用内看到开启YouTube去广告扩展横幅，被诱导批准系统VpnService连接请求并进入安全设置手动导入根证书。

## 1. 事件摘要与核心载体
移动分析公司Sensor Tower隐瞒归属上架Luna与Adblock Focus等二十余款免费加速器应用（超3500万次下载），应用内横幅诱导用户批准Android VpnService连接请求并跳转外部页面在系统安全设置中安装Root CA根证书，解密跨应用HTTPS流量回传商业遥测。

## 2. 端侧交互行为链（4 阶段）
1. 商店下载主打免费加速与去广告的Luna虚拟专网应用 → 2. 应用内横幅以拦截YouTube广告为饵弹出系统VpnService连接确认框 → 3. 跳转引导页诱骗用户在系统安全凭据设置中手动安装根证书 → 4. 依托本地VPN隧道与根证书实施全机HTTPS流量中间人解密采集

## 3. 权威披露原话与界面诱骗信号
> After they're installed, the VPN and ad-blocker apps prompt users to install a root certificate so that the certificate issuer can access all traffic and data passing through a phone.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger对应用内去广告诱导横幅与跳转系统安全设置导入CA根证书的跨页面意图链实施上下文一致性拦截。

## 5. 权威一手信源
- [Analytics firm's VPN and ad-blocking apps are secretly grabbing user data](https://www.sophos.com/en-us/blog/analytics-firms-vpn-and-ad-blocking-apps-are-secretly-grabbing-user-data)
- [Sensor Tower used VPN, ad-blocking apps to secretly grab user data, report says](https://www.cnet.com/tech/mobile/sensor-tower-used-vpn-ad-blocking-apps-to-secretly-grab-user-data-report-says/)
