---
title: "[事件] Black Hat Asia 17剖析Android插件化与多开容器（VirtualApp与DroidPlugin）静默继承宿主未声明高危权限机制"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-03"
hop: "Hop-128A"
ui_self_check: "Android插件化与多开虚拟化容器（如VirtualApp、DroidPlugin、Parallel Space）预先声明海量高危权限并在共享UID/进程中加载外部APK，使恶意载荷免安装、免二次弹窗直接继承宿主全部敏感权限。"
---

# [事件] Black Hat Asia 17剖析Android插件化与多开容器（VirtualApp与DroidPlugin）静默继承宿主未声明高危权限机制

## 0. §四.4 界面诱骗一句话自检
> Android插件化与多开虚拟化容器（如VirtualApp、DroidPlugin、Parallel Space）预先声明海量高危权限并在共享UID/进程中加载外部APK，使恶意载荷免安装、免二次弹窗直接继承宿主全部敏感权限。

## 1. 事件摘要与核心载体
Black Hat Asia 17演讲《Don't Let Your App Play As An Android Plugin》（Luo）系统评估DroidPlugin、VirtualApp、Parallel Space、Multiple Accounts等主流Android插件化与多开引擎的滥用面：恶意软件利用插件容器动态加载外部未安装APK，在宿主进程、共享UID与宿主运行目录中直接运行，无需系统PackageInstaller走正常安装与权限告知流程，即可静默继承宿主预先持有的全套高危权限（Undeclared Permission）并绕过常规安装态安全扫描；研究同时提出通过ServiceName、SharedUID、AppRuntimeDir与未声明权限校验识别应用是否被拖入恶意宿主插件容器。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者以“应用多开/游戏辅助/省流分身”名义诱导用户安装内置VirtualApp/DroidPlugin框架并索取全套权限的宿主App → 2. 宿主在后台静默拉取并热加载恶意插件APK，完全绕过系统安装界面与权限清单展示 → 3. 恶意插件在宿主进程与共享UID上下文中运行，零弹窗直接继承宿主已获批的全部高危权限 → 4. 借壳在多开容器中劫持金融/社交目标App界面并隐蔽窃取敏感凭据

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat Asia 17证实Android插件化与多开容器可令未安装恶意APK免弹窗直接继承宿主海量未声明高危权限，规避传统安装态审计。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应识别VirtualApp/DroidPlugin等多开虚拟化引擎特征与过宽权限预声明，金融类App及HSDR需在运行期校验AppRuntimeDir与Process/SharedUID异常以防被寄生劫持。

## 5. 权威一手信源
- [Don't Let Your App Play As An Android Plugin - Black Hat Asia 17](https://blackhat.com/docs/asia-17/materials/asia-17-Luo-Anti-Plugin-Don't-Let-Your-App-Play-As-An-Android-Plugin.pdf)
