---
title: "[事件] Android官方Unsafe HostnameVerifier规范（2026-10更新）披露跳过X.509主机名校验致本地VPN与代理无感中间人窃密"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-139A"
ui_self_check: "若Android应用自定义HostnameVerifier始终返回true或误用SSLSession#isValid替代证书主机名核验，配合恶意本地VpnService或Wi-Fi代理即可无需安装用户根证书直接对应用敏感HTTPS流量实施中间人窃密。"
---

# [事件] Android官方Unsafe HostnameVerifier规范（2026-10更新）披露跳过X.509主机名校验致本地VPN与代理无感中间人窃密

## 0. §四.4 界面诱骗一句话自检
> 若Android应用自定义HostnameVerifier始终返回true或误用SSLSession#isValid替代证书主机名核验，配合恶意本地VpnService或Wi-Fi代理即可无需安装用户根证书直接对应用敏感HTTPS流量实施中间人窃密。

## 1. 事件摘要与核心载体
Android Developers于2026年10月23日更新《Unsafe HostnameVerifier》官方安全风险规范：指出部分应用为省事自定义了始终返回true的HostnameVerifier（如AllowAllHostnameVerifier）或错误以为SSLSession#isValid能校验TLS安全性，导致客户端完全跳过X.509证书主机名匹配；当攻击者通过免费VPN应用诱导用户授予本地VpnService权限或处于同网段时，仅需使用任意合法域名证书即可冒充目标服务器实施无告警中间人（MitM）攻击，截获PII、会话令牌与业务凭据；官方要求全面迁移至NetworkSecurityConfig.xml。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者诱导Android用户安装伪装“免费加速/隐私保护”的本地VpnService应用接管全机流量，或架设恶意热点 → 2. 探测终端上存在自定义弱HostnameVerifier（verify恒返回true）的金融或业务应用 → 3. 在本地VPN代理层向受害应用呈现攻击者自有合法域名证书冒充真实服务端 → 4. 应用未校验证书主机名直接放行，敏感会话与账密在零告警下遭中间人解密窃取

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月Unsafe HostnameVerifier规范指出恒返回true的verify实现与误用SSLSession#isValid可直接令本地或网络攻击者实施无告警HTTPS中间人窃密。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应利用AllowAllHostnameVerifierDetector规则静态检出自定义弱HostnameVerifier，并结合HSDR拦截本地VpnService对非预期TLS会话的透明代理劫持。

## 5. 权威一手信源
- [Unsafe HostnameVerifier | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-hostname)
