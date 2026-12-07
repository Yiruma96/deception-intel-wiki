---
title: "[事件] Android官方Unsafe X509TrustManager与Log Info Disclosure规范封堵空证书链校验中间人窃密及系统日志凭据泄露面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-139A"
ui_self_check: "空实现的X509TrustManager.checkServerTrusted会无条件信任任意自签证书从而放大本地VPN/代理中间人窃密危害，而敏感凭据打入系统日志则在无线ADB与调试诱导下造成明文凭据外泄。"
---

# [事件] Android官方Unsafe X509TrustManager与Log Info Disclosure规范封堵空证书链校验中间人窃密及系统日志凭据泄露面

## 0. §四.4 界面诱骗一句话自检
> 空实现的X509TrustManager.checkServerTrusted会无条件信任任意自签证书从而放大本地VPN/代理中间人窃密危害，而敏感凭据打入系统日志则在无线ADB与调试诱导下造成明文凭据外泄。

## 1. 事件摘要与核心载体
综合Android Developers官方两份基础防线规范（《Unsafe X509TrustManager》与《Log Info Disclosure》）：前者指出在自定义X509TrustManager中将checkServerTrusted或checkClientTrusted留空将导致应用无条件信任任何自签证书链，使攻击者借助本地VpnService或恶意代理无需诱导安装系统根证书即可直接解密该应用全部HTTPS流量；后者指出将认证令牌、密码或PII写入Android系统日志（Logcat）会在受害者被诱导开启无线ADB或调试模式后被瞬间全量导出，扩大社工诱导开启开发者选项的次生危害。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者诱导Android用户授予本地VpnService代理权限，或以客服排障名义诱导开启无线ADB调试 → 2. 针对存在空checkServerTrusted实现的应用直接在本地VPN层以自签证书实施HTTPS中间人解密 → 3. 针对存在Log Info Disclosure缺陷的应用经ADB读取Logcat日志直接提取明文会话令牌与敏感PII → 4. 无需额外破解系统加密即完成多应用凭据收割

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范警示空实现X509TrustManager无条件信任任意证书链，而Log Info Disclosure在调试/ADB上下文中直接导致敏感令牌与PII泄露。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应强制检出空实现checkServerTrusted与生产包明文打印令牌的Log调用，推动统一使用NetworkSecurityConfig替代自定义TrustManager。

## 5. 权威一手信源
- [Unsafe X509TrustManager | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-trustmanager)
- [Log Info Disclosure | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/log-info-disclosure)
