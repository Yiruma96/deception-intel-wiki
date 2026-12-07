---
title: "[事件] OBTS v1（Thomas Reed）《Code Signing Flaw in macOS》揭示Gatekeeper首次放行摘除Quarantine后不再复检签名的持久化劫持面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-11"
hop: "Hop-137B"
ui_self_check: "Malwarebytes Mac安全总监Thomas Reed在OBTS v1指出Gatekeeper仅在应用带有com.apple.quarantine标记时检查代码签名，首次打开摘除隔离标记后Gatekeeper永不再复检，导致已放行合法App可被后续篡改寄生。"
---

# [事件] OBTS v1（Thomas Reed）《Code Signing Flaw in macOS》揭示Gatekeeper首次放行摘除Quarantine后不再复检签名的持久化劫持面

## 0. §四.4 界面诱骗一句话自检
> Malwarebytes Mac安全总监Thomas Reed在OBTS v1指出Gatekeeper仅在应用带有com.apple.quarantine标记时检查代码签名，首次打开摘除隔离标记后Gatekeeper永不再复检，导致已放行合法App可被后续篡改寄生。

## 1. 事件摘要与核心载体
Malwarebytes Mac与移动安全总监Thomas Reed在首届Objective by the Sea（OBTS v1）发表经典演讲《Code signing flaw in macOS》，直指macOS代码签名与Gatekeeper设计中的长期结构性盲区：尽管现代macOS默认要求互联网下载应用具备代码签名并在首次打开时接受Gatekeeper核验，但Gatekeeper的签名检查严格绑定于com.apple.quarantine隔离属性——一旦用户首次确认打开合法应用，系统即永久移除该应用的隔离标记，此后即便本地恶意载荷向该可信应用包内注入代码或篡改资源实现持久化寄生，Gatekeeper也不会再触发二次签名校验。

## 2. 端侧交互行为链（4 阶段）
1. 合法第三方macOS应用经正常下载并在用户首次双击打开通过Gatekeeper校验后，系统自动移除其com.apple.quarantine标记 → 2. 低权限恶意载荷落地后瞄准用户目录下已去隔离的可信应用包或辅助插件 → 3. 向已放行应用内植入恶意逻辑或劫持其启动链实现持久化寄生 → 4. 因缺失隔离标记，被篡改应用后续每次启动均不再触发Gatekeeper复检弹窗

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v1揭示Gatekeeper仅对带quarantine标记的应用检查代码签名，首次放行摘除隔离属性后便不再复检，构成已安装应用被篡改寄生的经典持久化面。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应定期对/Applications及用户目录下的已安装App执行运行期代码签名完整性复验（结合Apple App Protection与ESF文件写入监控），及时发现被后门寄生的合法应用。

## 5. 权威一手信源
- [Code signing flaw in macOS - OBTS v1 (Thomas Reed)](https://objectivebythesea.org/v1/talks/OBTS_v1_Reed.pdf)
