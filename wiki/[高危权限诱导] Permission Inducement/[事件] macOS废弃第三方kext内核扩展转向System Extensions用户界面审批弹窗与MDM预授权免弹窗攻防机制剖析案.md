---
title: "[事件] macOS废弃第三方kext内核扩展转向System Extensions用户界面审批弹窗与MDM预授权免弹窗攻防机制剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS 10.15至macOS 26企业与个人终端"
date: "2026-04"
hop: "Hop-106B"
ui_self_check: "攻击者在未关闭SIP的现代Mac上无法再静默执行kextload加载内核级Rootkit，被迫转向诱导用户在“系统设置 → 隐私与安全性”点击允许加载伪装网络或安全工具的用户态System Extension（或滥用流氓MDM配置描述文件静默预批免除所有系统扩展与TCC弹窗）。"
---

# [事件] macOS废弃第三方kext内核扩展转向System Extensions用户界面审批弹窗与MDM预授权免弹窗攻防机制剖析案

## 0. §四.4 界面诱骗一句话自检
> 攻击者在未关闭SIP的现代Mac上无法再静默执行kextload加载内核级Rootkit，被迫转向诱导用户在“系统设置 → 隐私与安全性”点击允许加载伪装网络或安全工具的用户态System Extension（或滥用流氓MDM配置描述文件静默预批免除所有系统扩展与TCC弹窗）。

## 1. 事件摘要与核心载体
Trellix高级研究中心与趋势科技企业macOS MDM部署技术规范从攻防两端完整梳理了苹果自macOS 10.15起废弃第三方内核扩展（`kext`，即Ring 0内核级驱动）全面转向用户态**系统扩展（`System Extensions`：含Endpoint Security、Network Extension等）**引发的端侧权限诱导形态变迁：在现代默认开启SIP与AuxKC签名校验的Mac上，未经苹果特殊内核签名授权的恶意kext已无法直接通过`kextload`静默入核；攻击者若想建立底层流量劫持或防卸载驻留，要么通过恢复模式社工诱导用户关闭SIP加载遗留kext，要么将恶意逻辑封装为伪装防火墙/VPN加速器的**`System Extension`**——触发macOS强制弹出的“系统扩展已被阻止（System Extension Blocked）”提示框，手把手诱导用户跳入系统设置输入管理员密码手动点击“允许”；而在企业MDM侧，下发系统扩展与TCC预批`.mobileconfig`则会完全压制端侧一切安全弹窗（一旦MDM策略被劫持植入未知Team ID则实现彻底零提示驻留）。

## 2. 端侧交互行为链（4 阶段）
1. 受SIP与内核签名封锁限制，现代macOS恶意软件放弃传统`kextload`内核Rootkit，改用合法Developer ID封装伪装网络优化或安全插件的`System Extension` → 2. 首次启动触发系统级`System Extension Blocked`安全阻断弹窗，应用同步弹出带箭头的图文浮窗引导用户点击“打开系统设置” → 3. 诱导用户在`Privacy & Security`面板输入管理员开机密码点击“Allow（允许）”挂载持久化的网络或端点系统扩展（或借恶意MDM描述文件静默预授权免除弹窗） → 4. 获得跨重启常驻的底层网络包过滤、DNS代理或进程监控拦截特权

## 3. 权威披露原话与界面诱骗信号
> Trellix与Trend Micro技术文档指出，macOS自10.15起弃用不受安全策略约束的第三方kext转而强制要求用户交互批准加载System Extensions（仅在关闭SIP时方能加载无特权签名kext），而MDM配置描述文件则可通过预授权压制所有系统扩展与权限审批弹窗。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR订阅`sysextd`系统扩展生命周期与MDM `com.apple.system-extension-policy`配置变更：凡非企业白名单Team ID请求激活`NetworkExtension`或`EndpointSecurityExtension`，或非监管机出现压制审批弹窗的未知系统扩展描述文件，立即高危告警拦截。

## 5. 权威一手信源
- [macOS Kernel Extension (kext) Deprecation, AuxKC SIP Verification & Legacy/System Extension Persistence Mechanics - Trellix ARC](https://www.trellix.com/ja/advanced-research-center/insights-preview/)
- [Configuring macOS MDM Profiles to Suppress System/Kernel Extension User Approval Pop-ups - Trend Micro](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-configure-mdm-macos-agent)
