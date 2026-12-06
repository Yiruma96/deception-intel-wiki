---
title: "[事件] Cyble披露RedHook越南政务金融钓鱼早期版本：诱开悬浮窗与无障碍叠加skt9 WebSocket远控及中文后台溯源案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "越南与东南亚"
date: "2025-07"
hop: "Hop-112A"
ui_self_check: "高仿越南金融与政府机构官网诱导下载木马化APK，安装后立即连续索要悬浮窗叠加（Overlay Access）与无障碍服务权限，随即建立skt9 WebSocket通道远程投放钓鱼页、录键并操控应用安装卸载。"
---

# [事件] Cyble披露RedHook越南政务金融钓鱼早期版本：诱开悬浮窗与无障碍叠加skt9 WebSocket远控及中文后台溯源案

## 0. §四.4 界面诱骗一句话自检
> 高仿越南金融与政府机构官网诱导下载木马化APK，安装后立即连续索要悬浮窗叠加（Overlay Access）与无障碍服务权限，随即建立skt9 WebSocket通道远程投放钓鱼页、录键并操控应用安装卸载。

## 1. 事件摘要与核心载体
SC Media 援引 Cyble Research and Intelligence Labs（CRIL）早期溯源报告，记录了后来演进出 `Shizuku` 无线调试提权的著名安卓银行木马 **`RedHook`** 在 2025 年 7 月首次针对越南移动用户发起大规模钓鱼行动时的原始端侧诱导架构。攻击者批量搭建仿冒越南政府机构与金融组织的钓鱼门户分发木马化 APK；用户安装启动后，应用即刻连环请求**悬浮窗叠加权限（Overlay Access）**与**无障碍服务（Android Accessibility Services）**；获权后通过 `skt9` 上的 WebSocket 建立低延迟远控通道，支撑操作员动态推送金融钓鱼覆盖层、实时记录键盘敲击、窃取通讯录与短信并远程执行静默装包或卸载安全应用；逆向发现其 C2 管理界面、日志字符串与内部代码均含中文文本，暴露出跨国黑产复用成熟越南欺诈基础设施的运作模式。

## 2. 端侧交互行为链（4 阶段）
1. **L0 高仿越南政务与金融机构网站诱装**：搭建本地化政务/银行克隆门户诱导越南安卓用户下载木马化 APK。
2. **L1–L2 悬浮窗与无障碍双高危权限连环索要**：安装后立即弹出权限引导流程，依次索取 `SYSTEM_ALERT_WINDOW` 悬浮窗与 `AccessibilityService` 权限。
3. **L3 建立skt9 WebSocket全双工远控通道**：借助 WebSocket 协议与中文控制面板保持实时心跳，接收远程投屏、点击与应用管理指令。
4. **L4 覆盖层窃密、短信外泄与远程装卸控制**：在目标金融应用上部署钓鱼覆盖层并录键窃密，窃取短信与通讯录，同时远程安装二阶段包或卸载安全防护工具。

## 3. 权威披露原话与界面诱骗信号
> Cyble 早期剖析完整记录了 RedHook 的起点：以高仿越南政务金融站点为入口，凭借悬浮窗与无障碍双权限打底，通过 skt9 WebSocket 通道串联起覆盖层钓鱼、按键记录与远程应用装卸能力。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：追踪并关联 `skt9` WebSocket 远控协议特征、中文调试日志字符串与越南政务/金融仿冒资源包的同源家族变种。
- **page-tagger（页面打标）**：拦截仿冒东南亚各国税务、公安与银行门户且引导下载非商店 APK 后立即要求悬浮窗与无障碍双权限的钓鱼流。
- **HSDR + 3B Agent**：监控非系统应用通过无障碍权限驱动系统安装器装卸其他应用的行为，在检测到金融覆盖层与外部 WebSocket 同步活跃时立即断网冻结。

## 5. 权威一手信源
- [Novel RedHook Android Trojan Targets Vietnamese Financial & Government Users via Overlay, Accessibility & skt9 WebSocket - SC Media](https://www.scworld.com/brief/novel-redhook-android-trojan-sets-sights-on-vietnam)
