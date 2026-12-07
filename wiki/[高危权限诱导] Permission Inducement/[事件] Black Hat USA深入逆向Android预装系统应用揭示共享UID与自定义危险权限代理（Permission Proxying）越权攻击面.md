---
title: "[事件] Black Hat USA深入逆向Android预装系统应用揭示共享UID与自定义危险权限代理（Permission Proxying）越权攻击面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-08"
hop: "Hop-126A"
ui_self_check: "在碎片化Android OEM生态中，部分出厂预装系统应用运行于共享特权UID下却导出了仅受普通或自定义权限保护的组件，致使第三方侧载恶意应用可借“权限代理”绕过原生高危权限弹窗直接调用系统特权能力。"
---

# [事件] Black Hat USA深入逆向Android预装系统应用揭示共享UID与自定义危险权限代理（Permission Proxying）越权攻击面

## 0. §四.4 界面诱骗一句话自检
> 在碎片化Android OEM生态中，部分出厂预装系统应用运行于共享特权UID下却导出了仅受普通或自定义权限保护的组件，致使第三方侧载恶意应用可借“权限代理”绕过原生高危权限弹窗直接调用系统特权能力。

## 1. 事件摘要与核心载体
Google Project Zero研究员Maddie Stone在Black Hat USA发表经典演讲《Securing the System: A Deep Dive into Reversing Android Pre-Installed Apps》：系统揭示Android OEM厂商预装应用引入的隐藏权限提权与绕过面——由于大量预装应用运行于高特权共享UID（sharedUserId）上下文并拥有系统级敏感权限，若其导出组件（android:exported="true"）仅配置了protectionLevel为dangerous的自定义权限或存在校验疏漏，任意第三方侧载应用只需声明该自定义权限或借社工诱点即可把预装系统应用当成“权限代理（Permission Proxy）”使用，从而在无需直接向用户索要高危系统权限的前提下越权触发底层特权操作。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者针对特定Android OEM机型逆向分析出厂预装系统应用清单与导出组件 → 2. 定位运行在共享特权UID下且仅受可请求自定义权限保护的导出Service或Receiver → 3. 侧载恶意应用声明对应自定义权限以规避高危系统权限审查与敏感弹窗警觉 → 4. 调用预装应用导出接口作为“权限代理”间接执行特权操作实现隐蔽越权

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat USA揭示Android OEM预装应用因共享特权UID与导出组件自定义权限配置不当，易沦为恶意软件规避原生高危权限弹窗的“权限代理”。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计阶段识别非系统侧载应用异常请求OEM预装组件专属自定义权限的行为，并由HSDR监控特权预装服务响应外部第三方App调用触发的敏感系统动作。

## 5. 权威一手信源
- [Securing the System: A Deep Dive into Reversing Android Pre-Installed Apps - Black Hat USA](https://i.blackhat.com/USA-19/Thursday/us-19-Stone-Securing-The-System-A-Deep-Dive-Into-Reversing-Android-Preinstalled-Apps.pdf)
