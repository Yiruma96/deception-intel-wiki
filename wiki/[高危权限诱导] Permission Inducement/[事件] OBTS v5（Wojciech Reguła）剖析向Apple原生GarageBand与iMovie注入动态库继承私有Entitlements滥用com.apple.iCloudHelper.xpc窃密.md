---
title: "[事件] OBTS v5（Wojciech Reguła）剖析向Apple原生GarageBand与iMovie注入动态库继承私有Entitlements滥用com.apple.iCloudHelper.xpc窃密"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-10"
hop: "Hop-140B"
ui_self_check: "Wojciech Reguła在OBTS v5实证通过向持有Apple私有Entitlements的GarageBand与iMovie注入恶意动态库，骗过AMFI校验并调用com.apple.iCloudHelper.xpc直接提取用户iCloud认证令牌及定位、通讯录、日历与提醒事项。"
---

# [事件] OBTS v5（Wojciech Reguła）剖析向Apple原生GarageBand与iMovie注入动态库继承私有Entitlements滥用com.apple.iCloudHelper.xpc窃密

## 0. §四.4 界面诱骗一句话自检
> Wojciech Reguła在OBTS v5实证通过向持有Apple私有Entitlements的GarageBand与iMovie注入恶意动态库，骗过AMFI校验并调用com.apple.iCloudHelper.xpc直接提取用户iCloud认证令牌及定位、通讯录、日历与提醒事项。

## 1. 事件摘要与核心载体
安全研究员Wojciech Reguła在Objective by the Sea v5发表演讲《What happens on your Mac, stays on Apple's iCloud?!》，系统揭露了macOS私有Entitlements与动态库注入结合绕过TCC的高阶攻击链：由于Apple官方原生应用（如GarageBand与iMovie）出厂即携带高阶私有Entitlements，一旦攻击者向此类宿主注入恶意动态库（Dylib Injection），内核AMFI与系统校验组件仍会认可宿主签名与私有权限；借此恶意代码不仅免弹窗绕过TCC直接窃取受害者定位、通讯录、日历与提醒事项，还可直接与系统XPC服务com.apple.iCloudHelper.xpc通信提取用户iCloud认证令牌。

## 2. 端侧交互行为链（4 阶段）
1. 低权限恶意载荷落地macOS终端，刻意避免直接弹出TCC隐私询问框以防暴露 → 2. 探测本机已安装且携带Apple私有Entitlements的官方原生应用（如GarageBand或iMovie） → 3. 利用动态库注入漏洞将恶意Dylib加载进目标原生宿主进程上下文，顺利通过AMFI私有权限核验 → 4. 借宿主私有Entitlements零弹窗查询com.apple.iCloudHelper.xpc盗取iCloud令牌并静默读取定位、通讯录、日历与提醒事项

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v5实证向持有私有Entitlements的GarageBand与iMovie注入恶意Dylib可通过AMFI校验，零TCC弹窗窃取iCloud认证令牌及通讯录/日历/定位数据。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需基于Apple ESF重点监控GarageBand、iMovie等Apple签名原生应用加载非官方路径动态库及异常连接com.apple.iCloudHelper.xpc的行为。

## 5. 权威一手信源
- [What happens on your Mac, stays on Apple's iCloud?! - OBTS v5 (Wojciech Reguła)](https://objectivebythesea.org/v5/talks/OBTS_v5_wRegu%C5%82a.pdf)
