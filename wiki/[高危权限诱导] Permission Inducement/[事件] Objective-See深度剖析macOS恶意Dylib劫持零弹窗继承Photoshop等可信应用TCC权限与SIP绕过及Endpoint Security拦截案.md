---
title: "[事件] Objective-See深度剖析macOS恶意Dylib劫持零弹窗继承Photoshop等可信应用TCC权限与SIP绕过及Endpoint Security拦截案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-121B"
ui_self_check: "攻击者在macOS终端不直接弹窗索取权限，而是借DYLD_INSERT_LIBRARIES或劫持Photoshop等已获TCC授权应用的动态库（如libtbb.12.6.dylib），以宿主身份零弹窗静默读取TCC受保护目录并穿透应用防火墙。"
---

# [事件] Objective-See深度剖析macOS恶意Dylib劫持零弹窗继承Photoshop等可信应用TCC权限与SIP绕过及Endpoint Security拦截案

## 0. §四.4 界面诱骗一句话自检
> 攻击者在macOS终端不直接弹窗索取权限，而是借DYLD_INSERT_LIBRARIES或劫持Photoshop等已获TCC授权应用的动态库（如libtbb.12.6.dylib），以宿主身份零弹窗静默读取TCC受保护目录并穿透应用防火墙。

## 1. 事件摘要与核心载体
Objective-See创始人Patrick Wardle于2026年8月23日发表深度专题《Detecting (Evil) Dylibs》，系统剖析macOS动态库（dylib）滥用如何静默继承高危权限：攻击路径涵盖篡改Safari Info.plist植入DYLD_INSERT_LIBRARIES、向libffmpeg.dylib Intel切片注入后台C2下载线程、利用DEVELOPER_DIR与沙箱配置诱使带com.apple.system-task-ports权限的Apple采样工具加载恶意libswiftDemangle.dylib从而绕过SIP，以及劫持Adobe Photoshop的libtbb.12.6.dylib在零新增TCC弹窗下以Photoshop身份读取受TCC保护敏感文件并绕过应用防火墙；文章同步给出基于Apple Endpoint Security框架注册内存映射加载事件以在恶意dylib完全载入前比对代码签名并阻断的端侧检测方案。

## 2. 端侧交互行为链（4 阶段）
1. 恶意程序落地macOS终端后规避直接弹出敏感TCC隐私授权框以防引起受害者警觉 → 2. 定位已获用户TCC授权的可信宿主应用（如Photoshop/Safari）或带特权Entitlement的Apple组件 → 3. 通过DYLD_INSERT_LIBRARIES、路径劫持（如libtbb.12.6.dylib）或DEVELOPER_DIR诱使可信进程加载恶意dylib → 4. 以宿主进程身份零弹窗读取TCC受保护文件、绕过应用防火墙甚至获取任务端口穿透SIP防护

## 3. 权威披露核心信号与界面诱骗机制
> 恶意dylib借道Photoshop等已获授权宿主进程实现零弹窗继承TCC访问权限并隐匿于宿主身份下，需依托Endpoint Security在动态库映射加载前核验代码签名差异。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR依托Apple Endpoint Security框架拦截动态库加载（mmap）事件，对可信签名宿主加载未签名或Team ID不一致的外部dylib（如伪造libtbb/libswiftDemangle）在加载前实施强校验与阻断。

## 5. 权威一手信源
- [Detecting (Evil) Dylibs - Objective-See](https://objective-see.org/blog/blog_0x89.html)
