---
title: "[事件] 假冒企业IT合规邮件投递恶意mobileconfig描述文件诱导批准植入Burp根证书与Wi-Fi代理窃取域凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球企业网"
date: "2026-11"
hop: "Hop-88A"
ui_self_check: "企业员工收到假冒IT支持部门要求维持设备安全合规的邮件附件，双击或轻点打开配置描述文件并在系统设置中点击安装批准，导致自动连入受控Wi-Fi代理泄露内网域账密。"
---

# [事件] 假冒企业IT合规邮件投递恶意mobileconfig描述文件诱导批准植入Burp根证书与Wi-Fi代理窃取域凭据案

## 0. §四.4 界面诱骗一句话自检
> 企业员工收到假冒IT支持部门要求维持设备安全合规的邮件附件，双击或轻点打开配置描述文件并在系统设置中点击安装批准，导致自动连入受控Wi-Fi代理泄露内网域账密。

## 1. 事件摘要与核心载体
NetSPI披露针对企业苹果终端（macOS与iOS）的实战化恶意mobileconfig社会工程攻击链：攻击者伪造企业IT部门发送“更新设备安全合规策略”钓鱼邮件附带定制描述文件，诱导员工在系统设置中手动点击批准安装；该描述文件同时下发预设Wi-Fi热点、受控HTTP/HTTPS代理服务器、受信任中间人根证书（Root CA）与恶意MDM注册配置，静默截获HTTP认证头中的企业域控明文凭据。

## 2. 端侧交互行为链（4 阶段）
1. 冒充企业IT合规支持邮箱向员工投递要求立即更新安全配置的mobileconfig附件 → 2. 员工双击打开描述文件并在系统设置管理界面点击安装输入密码完成信任授权 → 3. 描述文件自动向系统钥匙串导入中间人根证书并预设指向攻击者代理服务器的Wi-Fi配置 → 4. 终端自动接入受控网络将全量HTTPS请求经代理解密，直接窃取Authorization头中的企业域账号密码

## 3. 权威披露原话与界面诱骗信号
> The phishing email encourages device owners to install the attached .mobileconfig file to maintain compliance with company policy, configuring a specific Wi-Fi proxy host, trusted root CA certificates, WebClips, and a malicious MDM server to capture HTTPS traffic and domain credentials.

## 4. 3B Agent 端侧防御与检测要点
企业与个人终端应通过SG + HSDR校验配置描述文件的组织签名指纹，严禁非预置MDM渠道导入同时包含PayloadCertificate根证书与全局Wi-Fi代理载荷的mobileconfig文件。

## 5. 权威一手信源
- [Malicious MobileConfigs: Abusing Configuration Profiles, Root CAs, and MDM via Social Engineering](https://www.netspi.com/blog/technical-blog/mobile-application-pentesting/malicious-mobile-configs/)
