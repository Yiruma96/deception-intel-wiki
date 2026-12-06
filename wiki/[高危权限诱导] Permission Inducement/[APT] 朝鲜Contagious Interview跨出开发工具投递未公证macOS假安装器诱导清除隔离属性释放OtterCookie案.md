---
title: "[APT] 朝鲜Contagious Interview跨出开发工具投递未公证macOS假安装器诱导清除隔离属性释放OtterCookie案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-97B"
ui_self_check: "非研发岗或求职者在面试沟通中收到对方发来的专用macOS应用安装包，因无苹果公证触发Gatekeeper拦截后按对方给出的操作步骤手动移除隔离属性强行打开，随即在后台植入四合一OtterCookie远控窃密套件。"
---

# [APT] 朝鲜Contagious Interview跨出开发工具投递未公证macOS假安装器诱导清除隔离属性释放OtterCookie案

## 0. §四.4 界面诱骗一句话自检
> 非研发岗或求职者在面试沟通中收到对方发来的专用macOS应用安装包，因无苹果公证触发Gatekeeper拦截后按对方给出的操作步骤手动移除隔离属性强行打开，随即在后台植入四合一OtterCookie远控窃密套件。

## 1. 事件摘要与核心载体
Jamf Threat Labs于2026年9月披露朝鲜关联组织Contagious Interview的战术外溢演进：该团伙此前长期依赖恶意Git钩子、npm包或VS Code `tasks.json`针对程序员实施编译器投毒，而在最新战役中开始直接向更广泛的职场目标投递独立的木马化macOS应用程序安装器（与此前Git基础设施同源）；由于该捆绑包缺乏有效Apple开发者签名与公证（Notarization）必遭Gatekeeper拦截，攻击者配套提供分步拆盾指引诱导受害者手动剥离`com.apple.quarantine`扩展隔离属性启动应用，进而在内存中解密释放包含Socket.IO远控木马（`scdata`）在内的四组件`OtterCookie`载荷。

## 2. 端侧交互行为链（4 阶段）
1. 在招聘面试或商务协作沟通中跳出代码仓库场景，直接向目标发送伪装成专用办公或面试客户端的macOS安装包 → 2. 无签名未公证应用首次打开遭Gatekeeper阻断，攻击者通过话术指导受害者手动清除`com.apple.quarantine`隔离属性放行 → 3. 用户完成拆盾启动伪装应用，后台静默解混淆加载关联Contagious Interview基础设施的OtterCookie核心载荷 → 4. 激活基于Socket.IO的`scdata`远控通道及剪贴板、文档与加密资产搜刮模块实施持久化潜伏渗透

## 3. 权威披露原话与界面诱骗信号
> Jamf Threat Labs于2026年9月报告指出，Contagious Interview行动已跨出传统的Git钩子与VS Code开发工作流，转而直接分发未签名公证的木马化macOS安装器，诱导目标移除com.apple.quarantine隔离属性绕过Gatekeeper以植入四组件OtterCookie木马。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR监测用户针对刚从浏览器或IM落地的无签名`.app`执行`xattr -d/-c com.apple.quarantine`操作，一旦该进程启动后建立Socket.IO长连接或访问钥匙串及钱包目录立即阻断隔离。

## 5. 权威一手信源
- [Contagious Interview Steps Outside Developer Workflow with Trojanized macOS Installers Dropping OtterCookie - Jamf Threat Labs](https://www.jamf.com/blog/contagious-interview-trojanized-macos-installers/)
