---
title: "[事件] 公有CA失陷应急实证：针对eMudhra中级证书风险利用企业MDM描述文件强制更新macOS与Android信任存储阻断中间人案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS、iOS与Android企业终端生态"
date: "2026-10"
hop: "Hop-106B"
ui_self_check: "当公有信任链中的中级证书颁发机构（如2026年eMudhra中级CA安全事件）发生失陷或违规签发风险时，攻击者可持看似合法的TLS证书对终端实施零红字警告HTTPS中间人钓鱼，唯有依托企业MDM配置描述文件与本地HTTPS过滤黑名单紧急吊销覆盖系统默认根信任库方可闭环阻断。"
---

# [事件] 公有CA失陷应急实证：针对eMudhra中级证书风险利用企业MDM描述文件强制更新macOS与Android信任存储阻断中间人案

## 0. §四.4 界面诱骗一句话自检
> 当公有信任链中的中级证书颁发机构（如2026年eMudhra中级CA安全事件）发生失陷或违规签发风险时，攻击者可持看似合法的TLS证书对终端实施零红字警告HTTPS中间人钓鱼，唯有依托企业MDM配置描述文件与本地HTTPS过滤黑名单紧急吊销覆盖系统默认根信任库方可闭环阻断。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42应急响应指南与AdGuard v4.15.1安全更新记录了2026年10月围绕`eMudhra`中级证书颁发机构（Intermediate CAs）信任危机展开的端侧证书信任链攻防：与攻击者诱导用户在设备上手动安装自签名流氓Root CA不同，一旦预置于操作系统或跨平台应用自定义信任包（如Java keystore、Python `certifi`、移动App内置证书包）中的公有中级CA失陷，攻击者即可利用其签发的伪造域名证书在macOS与Android端实施**免本地装证弹窗的透明HTTPS中间人劫持与凭据钓鱼**；对此，Unit 42指导企业安全团队立即通过**移动设备管理（MDM）配置描述文件**向全网macOS与移动端点强制推送更新后的根与中级证书信任策略显式拉黑（Distrust）涉事CA，端侧本地VPN过滤工具（如AdGuard）亦同步在`VpnService` HTTPS过滤引擎中硬编码黑名单移交浏览器严格校验。

## 2. 端侧交互行为链（4 阶段）
1. 公有或区域性中级CA（如eMudhra事件）出现潜在失陷或异常签发风险，威胁使用系统默认或应用内置信任库的macOS与Android终端 → 2. 攻击者若持有问题链签发的伪造站点TLS证书，可在公共Wi-Fi或污染DNS下对受害终端实施零证书报错弹窗的HTTPS钓鱼劫持 → 3. 企业防御侧紧急构建MDM信任存储覆盖描述文件（Trust Store Configuration Profile）批量下发全网终端显式撤销涉事中级CA信任 → 4. 端侧本地`VpnService`安全网关同步更新内置CA黑名单并强制开启严格CRL/OCSP与Certificate Transparency（CT）日志核验

## 3. 权威披露原话与界面诱骗信号
> Unit 42应急指南与AdGuard 4.15.1安全公告记录了针对2026年eMudhra中级CA风险的双端防线响应：企业需通过MDM配置描述文件跨全量端点强制推送信任库更新以显式拉黑涉事中级证书，端侧HTTPS过滤组件亦同步将该CA列入黑名单防止TLS验证绕过。

## 4. 3B Agent 端侧防御与检测要点
在端侧3B Agent与SG静态审计中双管齐下：一方面扫描本机应用包是否硬编码捆绑已吊销或高风险CA证书锚点，另一方面确保系统钥匙串与MDM证书吊销策略实时对齐最新Apple/Google CT透明度与CRLite吊销清单。

## 5. 权威一手信源
- [Unit 42 Interim Guidance: Deploying Emergency Trust Store Updates via MDM to Distrust Compromised eMudhra Intermediate CAs - Palo Alto Networks](https://unit42.paloaltonetworks.com/?search=unit+42+jobs)
- [AdGuard for Android v4.15.1 Security Update Blacklisting Compromised eMudhra Certificates in Local VPN HTTPS Filtering](https://adguard.com/en/versions/android/release.html)
