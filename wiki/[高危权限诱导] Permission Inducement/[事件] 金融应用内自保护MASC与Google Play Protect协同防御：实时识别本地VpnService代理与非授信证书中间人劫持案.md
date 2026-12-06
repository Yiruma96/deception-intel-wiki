---
title: "[事件] 金融应用内自保护MASC与Google Play Protect协同防御：实时识别本地VpnService代理与非授信证书中间人劫持案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球移动银行与支付应用安全架构"
date: "2025-08"
hop: "Hop-107A"
ui_self_check: "当储户已被外部钓鱼话术诱骗关闭Google Play Protect或安装了建立本地VpnService恶意代理与自签根证书的零日定制木马时，手机银行内置的应用内运行时自保护（MASC/RASP）在发起转账连接瞬间侦测到异常本地环回隧道IP与非预期证书链，当场熔断交易弥补整机级扫描盲区。"
---

# [事件] 金融应用内自保护MASC与Google Play Protect协同防御：实时识别本地VpnService代理与非授信证书中间人劫持案

## 0. §四.4 界面诱骗一句话自检
> 当储户已被外部钓鱼话术诱骗关闭Google Play Protect或安装了建立本地VpnService恶意代理与自签根证书的零日定制木马时，手机银行内置的应用内运行时自保护（MASC/RASP）在发起转账连接瞬间侦测到异常本地环回隧道IP与非预期证书链，当场熔断交易弥补整机级扫描盲区。

## 1. 事件摘要与核心载体
密码学与金融移动安全厂商Cryptomathic在对比Google Play Protect（整机级广谱恶意软件扫描）与移动应用安全核心（MASC / In-App RASP，金融应用内最后一公里防御）的攻防研究中，重点拆解了针对**本地`VpnService`代理劫持（Local Malicious Proxies）**的端侧纵深检测机制：针对新型定向银行木马通过社工向导诱导受害者停用Play Protect、随后调用Android `VpnService`拉起本地假VPN代理或篡改`hosts`将网银通信导向本地中间人端口（配合诱导安装不受信任的用户CA证书）的攻击路径，金融App内部集成的MASC探针直接监控当前Socket连接的底层网络接口参数、本地环回/TUN虚拟网卡IP跳数及服务端TLS证书指纹——一旦发现流量经过未知本地`VpnService`代理或遭遇非绑定证书链，无需依赖整机系统权限即刻阻断敏感交易。

## 2. 端侧交互行为链（4 阶段）
1. 定向新型银行木马借社工话术避开或诱导关闭Google Play Protect，在受害者手机侧载落地 → 2. 木马诱导用户点击批准`VpnService`建立本地恶意代理隧道（或篡改解析并诱导信任自签证书）企图拦截网银流量 → 3. 储户打开受保护的手机银行发起登录转账，整机级防线因零日样本特征未知或已被关闭而未能告警 → 4. 银行App内置MASC探针实时校验网络栈TUN接口状态、本地代理IP参数与严格证书绑定（Pinning），识别出`VpnService`中间人特征立即挂起会话并上报风控

## 3. 权威披露原话与界面诱骗信号
> Cryptomathic移动安全研究指出，高级Android恶意软件常设置虚假VPN或滥用Android VpnService建立本地恶意代理实施中间人劫持；当定向变种绕过Google Play Protect整机扫描时，金融应用内置MASC可通过实时监测异常本地代理IP与非授信证书守住最后一公里防线。

## 4. 3B Agent 端侧防御与检测要点
在端侧3B Agent与手机银行SDK协同协议中共享`ConnectivityManager.TRANSPORT_VPN`激活归属包名信号：每当金融会话启动期间存在非知名合规厂商签名的`VpnService`活跃隧道或用户凭证存储区（User Credential Store）新增未知CA证书时，自动触发高风险交易二次强核验。

## 5. 权威一手信源
- [Google Play Protect vs MASC: Detecting Local Malicious Proxies Abusing Android VpnService & Untrusted Certificates - Cryptomathic](https://www.cryptomathic.com/blog/google-play-protect-vs-masc-approaches-to-mobile-malware-protection)
