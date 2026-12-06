---
title: "[事件] Panda Workshop控制台驱动RATHat借无障碍自启无线调试植入脱离应用权限模型的抗卸载Go隧道案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与拉美及东南亚"
date: "2026-09"
hop: "Hop-98A"
ui_self_check: "受害者被诱导开启恶意应用的无障碍权限后，哪怕事后察觉异常去系统设置彻底卸载了该恶意APK，攻击者在重启前依然通过独立驻留在ADB Shell层级的原生Go服务与FRP反向隧道牢牢控制着整台手机。"
---

# [事件] Panda Workshop控制台驱动RATHat借无障碍自启无线调试植入脱离应用权限模型的抗卸载Go隧道案

## 0. §四.4 界面诱骗一句话自检
> 受害者被诱导开启恶意应用的无障碍权限后，哪怕事后察觉异常去系统设置彻底卸载了该恶意APK，攻击者在重启前依然通过独立驻留在ADB Shell层级的原生Go服务与FRP反向隧道牢牢控制着整台手机。

## 1. 事件摘要与核心载体
Cleafy威胁情报团队于2026年9月深度揭秘从BlackCat三度重构演进为`Panda Workshop`（自2026年4月起已在全球部署近百个独立MaaS实例）的RATHat自动化工厂：在该架构中，诱导用户安装并开启无障碍服务的APK仅仅是一次性“敲门砖”；一旦获授无障碍（遇到陌生机型UI卡壳时直接调用Gemini大模型视觉判断点击坐标），控制台即可一键指令手机自动开启开发者无线调试完成本机ADB配对，向系统底层推送独立编译的原生Go守护进程与FRP（Fast Reverse Proxy）反向穿透客户端——该Go服务运行于`shell`用户上下文，完全脱离Android应用进程沙盒与运行时权限模型约束，即使受害者将最初安装的恶意App彻底卸载删除，反向控制隧道在设备重启前依旧存活在线。

## 2. 端侧交互行为链（4 阶段）
1. 云端控制台定时自动重编译签名免杀APK，诱导欧拉美及东南亚目标侧载并在引导页开启AccessibilityService无障碍服务 → 2. 无障碍自动化（辅以Gemini大模型解析陌生ROM界面点击位置）自行打开无线调试并与本机adbd完成配对获取Shell权限 → 3. 操作员在Panda Workshop面板单点下发原生Go后台服务与FRP反向代理客户端，以独立`shell`身份脱离APK宿主进程运行 → 4. 即便机主发现并卸载入口APK，脱离应用权限模型的Go+FRP隧道依旧维持控制并由云端LLM自动解析短信估算存款余额精准洗劫

## 3. 权威披露原话与界面诱骗信号
> Cleafy实验室报告指出，重塑为Panda Workshop的RATHat仅将恶意App作为入口跳板：一旦用户授予无障碍权限，应用便自行开启无线调试配对ADB，一键部署脱离Android应用权限模型运行的原生Go服务与FRP反向隧道，即便卸载恶意应用仍能持续控机直至重启。

## 4. 3B Agent 端侧防御与检测要点
端侧安全防御不能止步于卸载恶意APK：HSDR必须在撤销或卸载曾触发无线调试的应用时同步审计并清理`shell` UID下残留的非系统ELF原生进程（如Go/FRP反向隧道）并强制关闭无线调试开关。

## 5. 权威一手信源
- [From BlackCat to Panda Workshop: RATHat Stages Native Go Service & FRP Reverse Tunnel via Wireless Debugging - Cleafy Labs](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)
