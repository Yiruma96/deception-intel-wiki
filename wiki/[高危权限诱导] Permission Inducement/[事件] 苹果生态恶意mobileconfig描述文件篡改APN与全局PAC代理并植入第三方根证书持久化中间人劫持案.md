---
title: "[事件] 苹果生态恶意mobileconfig描述文件篡改APN与全局PAC代理并植入第三方根证书持久化中间人劫持案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-10"
hop: "Hop-99B"
ui_self_check: "苹果Mac或移动终端用户点击伪装免费Wi-Fi认证、企业邮箱或网络加速器的网页下载并手动在系统设置批准安装mobileconfig描述文件后，整机流量被底层PAC代理或恶意VPN静默牵引，且因植入受信任第三方根证书使钓鱼网站全程绿锁无任何HTTPS告警。"
---

# [事件] 苹果生态恶意mobileconfig描述文件篡改APN与全局PAC代理并植入第三方根证书持久化中间人劫持案

## 0. §四.4 界面诱骗一句话自检
> 苹果Mac或移动终端用户点击伪装免费Wi-Fi认证、企业邮箱或网络加速器的网页下载并手动在系统设置批准安装mobileconfig描述文件后，整机流量被底层PAC代理或恶意VPN静默牵引，且因植入受信任第三方根证书使钓鱼网站全程绿锁无任何HTTPS告警。

## 1. 事件摘要与核心载体
Jamf威胁防御团队在《Malicious profiles – one of the most serious threats》专题报告中系统拆解了针对macOS与iOS的恶意配置描述文件（`.mobileconfig`）全链路危害：由于现代macOS要求用户在“系统设置 → 设备管理”手动点击安装并验证密码，攻击者通过伪造热点门户、合规安全加固或免费VPN引导用户亲手批准描述文件；该XML载荷无需直接包含可执行木马，而是组合下发`com.apple.security.root`（植入受信任第三方恶意根CA证书）、`com.apple.proxy.*`（全局或PAC自动代理脚本）、恶意VPN及蜂窝APN设置，并开启`PayloadRemovalDisallowed`增加移除门槛——使设备从此隐式无条件信任攻击者伪造的任意网银与企业SSO数字证书，在不触发任何浏览器证书报错或二次系统弹窗的前提下达成永久中间人监听。

## 2. 端侧交互行为链（4 阶段）
1. 通过伪造公共Wi-Fi登录页、企业邮件配置向导或免费加速工具诱导苹果用户下载恶意`.mobileconfig`描述文件 → 2. 网页指引用户打开系统设置“设备管理”面板手动点击安装并输入管理员口令完成系统级信任背书 → 3. 同步激活底层PAC代理/恶意VPN/APN路由重定向，并将攻击者控制的第三方Root CA注入系统钥匙串受信任根列表 → 4. 启用`PayloadRemovalDisallowed`阻碍普通移除，从此对受害者访问的一切HTTPS网银与办公站点实施零告警证书伪造与凭据嗅探

## 3. 权威披露原话与界面诱骗信号
> Jamf安全研究指出，诱导用户手动批准安装的恶意mobileconfig配置描述文件可通过组合配置恶意VPN、底层代理服务器或APN设置并植入受信任的第三方根CA证书，使苹果设备隐式信任攻击者签发的任意网站证书，在不触发任何浏览器域名不匹配警告下实现持久化中间人窃密。

## 4. 3B Agent 端侧防御与检测要点
结合SG + 3B Agent对`/var/db/ConfigurationProfiles/`及待安装`.mobileconfig`实施联合策略审计：凡非已知企业MDM签发却同时声明`com.apple.security.root`根证书与`com.apple.proxy`或`com.apple.vpn.managed`流控载荷者，立即定性为中间人劫持描述文件予以拦截。

## 5. 权威一手信源
- [Malicious Profiles: How Configuration Profiles Deploy Malicious VPNs, Proxies & Trusted Root CAs on Apple Devices - Jamf](https://www.jamf.com/blog/malicious-profiles-come/)
- [macOS Configuration Profiles Persistence: Root CA, PAC Proxy & PayloadRemovalDisallowed - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-auto-start-locations.html)
