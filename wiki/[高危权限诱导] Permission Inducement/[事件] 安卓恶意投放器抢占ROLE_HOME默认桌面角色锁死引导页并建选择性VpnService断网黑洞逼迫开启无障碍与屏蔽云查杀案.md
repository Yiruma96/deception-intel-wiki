---
title: "[事件] 安卓恶意投放器抢占ROLE_HOME默认桌面角色锁死引导页并建选择性VpnService断网黑洞逼迫开启无障碍与屏蔽云查杀案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Android侧载生态"
date: "2026-06"
hop: "Hop-104A"
ui_self_check: "受害者侧载伪装应用后被弹窗诱导设为“默认主屏幕应用（Default Home）”并点击确定开启VPN连接，随后每次按Home键都会跳回木马的本地HTML授权教程页，且全机其他App全部断网失联（连安全软件云查杀也无法上报），唯独按提示开完未知来源与无障碍后网络和桌面才恢复正常。"
---

# [事件] 安卓恶意投放器抢占ROLE_HOME默认桌面角色锁死引导页并建选择性VpnService断网黑洞逼迫开启无障碍与屏蔽云查杀案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装应用后被弹窗诱导设为“默认主屏幕应用（Default Home）”并点击确定开启VPN连接，随后每次按Home键都会跳回木马的本地HTML授权教程页，且全机其他App全部断网失联（连安全软件云查杀也无法上报），唯独按提示开完未知来源与无障碍后网络和桌面才恢复正常。

## 1. 事件摘要与核心载体
现代Android后渗透取证研究（结合免费VPN滥用实证）揭示两项高度协同的“环境劫持型”权限逼迫（Installation Coercion）新手法：第一，Dropper声明`CATEGORY_HOME`并弹窗诱导受害者将其设为**默认桌面启动器（`ROLE_HOME`）**，将剩余的受限设置解限与子包安装步骤渲染为本地HTML——受害者每次按下Home键试图退出都会重新打开木马的授权引导流，待子载荷成功拿到无障碍服务后Dropper再主动交还默认桌面角色消除异常；第二，Dropper调用`VpnService.prepare()`诱导批准建立本地VPN，利用排除列表仅放行木马自身包名联网而为全机配置默认IPv4/IPv6不转发黑洞路由——一方面使整机其他应用陷入“断网故障”假象迫使用户回到设置向导走完未知来源安装与无障碍授权，另一方面在子APK落地关键窗口期彻底切断本机杀软与Google云端信誉查杀服务器的在线验包通信，得手后立即关闭VPN恢复正常联网。

## 2. 端侧交互行为链（4 阶段）
1. 侧载Dropper启动后弹窗诱导受害者授予`ROLE_HOME`默认主屏幕角色，使每次按Home键均强制重回本地HTML分步授权向导 → 2. 同步弹出`VpnService`连接请求诱导用户点击确定，将Dropper自身加入VPN排除列表后对全机其余流量实施静默黑洞丢包 → 3. 制造“整机断网需完成安全配置修复”的交互压迫感，同时在子包释放安装窗口期物理阻断端侧安全软件向云端提交样本哈希查杀 → 4. 待子包顺利取得无障碍服务权限后，Dropper自动停止本地VPN恢复全机网络并主动释放默认桌面角色转入无感潜伏

## 3. 权威披露原话与界面诱骗信号
> Android恶意软件取证与VPN滥用研究总结指出，新型投放器一方面抢占ROLE_HOME默认启动器角色使每次按Home键均重开授权引导页，另一方面建立排他性VpnService默认路由黑洞令全机其他应用与云端安全查杀断网，待子载荷获取无障碍权限后即释放桌面角色并关闭VPN。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层建立强关联熔断：凡非桌面美化品类侧载APK同时申请`CATEGORY_HOME`（`ROLE_HOME`）与`PackageInstaller`会话，或开启`VpnService`调用`addDisallowedApplication`排除自身后对默认路由实施100%丢包断网者，立即强制终止其VPN与桌面角色。

## 5. 权威一手信源
- [Dozens of Android VPN Apps Abuse BIND_VPN_SERVICE & Traffic Manipulation Mechanics - Tripwire](https://www.tripwire.com/state-of-security/dozens-of-android-vpn-apps-fail-to-protect-users-privacy-study-reveals)
- [Android Malware Post-Exploitation: Default-Home Role Persistence & Selective VpnService Blackhole Coercion - HackTricks](https://hacktricks.wiki/en/generic-methodologies-and-resources/basic-forensic-methodology/android-malware-post-exploitation.html)
