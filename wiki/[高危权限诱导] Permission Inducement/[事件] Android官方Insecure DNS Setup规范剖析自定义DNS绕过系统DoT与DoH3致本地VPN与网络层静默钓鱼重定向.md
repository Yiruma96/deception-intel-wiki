---
title: "[事件] Android官方Insecure DNS Setup规范剖析自定义DNS绕过系统DoT与DoH3致本地VPN与网络层静默钓鱼重定向"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-141A"
ui_self_check: "若Android应用绕过Android 9+内置加密DNS（DoT/DoH3）自行实现不安全DNS解析，攻击者借本地VpnService或网络中间人即可实施DNS欺骗与缓存投毒，在用户毫无察觉下将业务流量重定向至高仿钓鱼站。"
---

# [事件] Android官方Insecure DNS Setup规范剖析自定义DNS绕过系统DoT与DoH3致本地VPN与网络层静默钓鱼重定向

## 0. §四.4 界面诱骗一句话自检
> 若Android应用绕过Android 9+内置加密DNS（DoT/DoH3）自行实现不安全DNS解析，攻击者借本地VpnService或网络中间人即可实施DNS欺骗与缓存投毒，在用户毫无察觉下将业务流量重定向至高仿钓鱼站。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Insecure DNS Setup》（归属OWASP MASVS-NETWORK）指出：自Android 9（API 28）起系统内置DNS-over-TLS（DoT），并在API 30进一步支持DNS-over-HTTP/3（DoH3）；一旦应用自定义不安全的DNS传输逻辑绕过系统默认安全解析，或诱导用户修改为不受信任的私人DNS服务器，攻击者即可通过DNS欺骗或缓存投毒在不触发明显界面异常的前提下将目标金融与登录流量静默导向恶意钓鱼站点。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过免费VPN/网络加速工具诱导用户批准本地VpnService或修改系统私人DNS指向恶意解析节点 → 2. 针对绕过系统DoT/DoH3实现自定义明文DNS的Android应用或受劫持终端发起DNS投毒 → 3. 将受害应用请求的合法银行或验证域名解析至攻击者控制的钓鱼服务器IP → 4. 用户在毫无察觉下被静默重定向至恶意站点提交账密与PII

## 3. 权威披露核心信号与界面诱骗机制
> Android官方Insecure DNS Setup规范警示自定义DNS配置会绕过Android 9+内置DoT/DoH3传输加密，使攻击者得以借DNS欺骗静默重定向至钓鱼站点。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应标红绕过系统DnsResolver自建明文UDP 53解析的敏感应用，HSDR需对非白名单应用或社工引导篡改系统Private DNS地址的行为触发强告警。

## 5. 权威一手信源
- [Insecure DNS Setup | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/bad-dns)
