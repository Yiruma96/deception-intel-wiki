---
title: "[事件] Apple官方CertificateTransparency描述文件载荷规范：允许手动安装且借DisabledForDomains关闭指定域名CT校验的隐蔽MITM诱导"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-152B"
ui_self_check: "Apple开发者官方文档CertificateTransparency明确com.apple.security.certificatetransparency载荷在macOS与iOS上支持非受监管手动安装（Allow manual install），可通过DisabledForDomains（支持前导点号匹配子域）对特定目标域名关闭证书透明度强制校验，成为掩盖恶意伪造CA中间人攻击的高隐蔽配合载荷。"
---

# [事件] Apple官方CertificateTransparency描述文件载荷规范：允许手动安装且借DisabledForDomains关闭指定域名CT校验的隐蔽MITM诱导

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档CertificateTransparency明确com.apple.security.certificatetransparency载荷在macOS与iOS上支持非受监管手动安装（Allow manual install），可通过DisabledForDomains（支持前导点号匹配子域）对特定目标域名关闭证书透明度强制校验，成为掩盖恶意伪造CA中间人攻击的高隐蔽配合载荷。

## 1. 事件摘要与核心载体
Apple Developer官方《CertificateTransparency》（com.apple.security.certificatetransparency）规定了在macOS与iOS上豁免特定域名或证书链执行证书透明度（CT）强制校验的.mobileconfig载荷结构：支持通过DisabledForDomains数组（含前导点号匹配全部子域）或指定subjectPublicKeyInfo哈希关闭CT强制要求，且官方文档明确标注其支持直接手动安装（Allow manual install: macOS/iOS）与用户注册（Allowed in user enrollment）、无需设备处于受监管状态。在定向HTTPS中间人（MITM）诱骗中，攻击者可将该载荷与自签根证书及代理载荷打包下发，专门压制特定金融或企业域名的CT日志告警。

## 2. 端侧交互行为链（4 阶段）
1. 现代macOS与Safari强制要求公开受信任TLS证书具备合法证书透明度（CT）日志记录，增加了伪造或错签证书静默中间人拦截的难度 → 2. 攻击者在恶意.mobileconfig中将com.apple.security.certificatetransparency（配置DisabledForDomains指向目标银行/企业域名）与自签Root CA及代理载荷打包 → 3. 因该载荷允许非受监管设备手动安装，受害者双击批准后，针对目标域名的CT强制校验即被精准关闭 → 4. 端侧SG应对所有手动安装的.mobileconfig中包含com.apple.security.certificatetransparency并禁用外部公共域名CT校验的行为触发高危MITM拦截

## 3. 权威披露核心信号与界面诱骗机制
> Apple CertificateTransparency载荷允许非受监管Mac手动安装并经DisabledForDomains对指定域名关闭CT强制校验，是定向HTTPS中间人描述文件的隐蔽配合载荷。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在.mobileconfig静态扫描规则中将非企业MDM来源的com.apple.security.certificatetransparency（含DisabledForDomains）直接列为高危HTTPS降级劫持信号。

## 5. 权威一手信源
- [CertificateTransparency | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatetransparency)
