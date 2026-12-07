---
title: "[事件] Aviatrix剖析TZRat与2026 MaaS安卓远控生态借AI辅助无障碍导航、跨重启ADB隧道与静音音频保活案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "罗马尼亚、阿联酋与全球"
date: "2026-12"
hop: "Hop-117A"
ui_self_check: "受害者侧载伪装Google Chrome加载页的APK并开启无障碍权限后，木马不仅自动开启开发者模式与ADB持久隧道（跨重启与Wi-Fi切换不中断），还结合AI辅助导航代理自动横向穿梭银行与加密应用并借静音音频循环隐蔽驻留。"
---

# [事件] Aviatrix剖析TZRat与2026 MaaS安卓远控生态借AI辅助无障碍导航、跨重启ADB隧道与静音音频保活案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装Google Chrome加载页的APK并开启无障碍权限后，木马不仅自动开启开发者模式与ADB持久隧道（跨重启与Wi-Fi切换不中断），还结合AI辅助导航代理自动横向穿梭银行与加密应用并借静音音频循环隐蔽驻留。

## 1. 事件摘要与核心载体
Aviatrix威胁研究中心于2026年12月将TZRat置于2026年MaaS安卓远控生态（涵盖HyperRat、Cellik、ZeroDayRAT、Oblivion RAT与Octagon）中展开攻击路径拆解：TZRat以高仿Google Chrome加载界面诱骗受害者侧载并授予无障碍服务，随后自动连贯启用设备管理员、开发者模式与USB/无线调试并完成本地ADB配对，建立跨设备重启与Wi-Fi网络切换均保持在线的Shell级持久隧道；其高阶变种进一步将无障碍自动化与AI辅助UI导航代理结合，在受控机内跨银行、加密货币与系统应用自动横向移动收割凭据与MFA码，并通过硬编码WebSocket C2支持逾100条指令及静音音频循环规避后台查杀。

## 2. 端侧交互行为链（4 阶段）
1. 借钓鱼页投递伪装Google Chrome加载屏的侧载APK诱导受害者开启无障碍服务 → 2. 自动串联激活设备管理员、开发者模式与ADB配对，建立跨重启与切网不掉线的持久ADB隧道 → 3. 结合无障碍自动化与AI辅助UI导航代理横向穿梭银行、加密钱包与系统应用批量窃取凭据与MFA → 4. 经WebSocket中继ADB隧道接收逾100条指令，并靠静音音频循环持续驻留企业员工移动终端

## 3. 权威披露核心信号与界面诱骗机制
> TZRat将无障碍提权、跨重启持久ADB隧道、AI辅助UI横向导航与静音音频保活融为一体，凸显企业员工移动终端被用作绕过零信任边界持久化跳板的紧迫风险。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR对无障碍触发开发者选项/ADB配对及WebSocket中继本地ADB端口流量实施强阻断，并向企业零信任准入层同步终端异常ADB开启与设备管理员变更状态。

## 5. 权威一手信源
- [TZRat Android Malware 2026: ADB Hijack, Screen Streaming & MaaS Threat - Aviatrix](https://aviatrix.ai/threat-research-center/tzrat-android-malware-adb-screen-streaming-2026/)
