---
title: "[事件] OBTS v8深度拆解Gatekeeper四大绕过路径与CDHash吊销失效风险及gatekeeper_user_override事件审计"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-10"
hop: "Hop-123B"
ui_self_check: "即便Apple引入公证与CDHash吊销机制，攻击者仍可通过诱导用户在系统设置点击“仍要打开”（产生gatekeeper_user_override事件）、供应链信任复用、NPM/PyPI恶意包及吊销滞后窗口绕过Gatekeeper防线。"
---

# [事件] OBTS v8深度拆解Gatekeeper四大绕过路径与CDHash吊销失效风险及gatekeeper_user_override事件审计

## 0. §四.4 界面诱骗一句话自检
> 即便Apple引入公证与CDHash吊销机制，攻击者仍可通过诱导用户在系统设置点击“仍要打开”（产生gatekeeper_user_override事件）、供应链信任复用、NPM/PyPI恶意包及吊销滞后窗口绕过Gatekeeper防线。

## 1. 事件摘要与核心载体
Objective by the Sea v8演讲《When CDHash Revocation Fails to Kill》（Ferdous Saljooki）系统梳理了当前macOS Gatekeeper防线被突破的四大实战向量：一是通过社工安装指引诱导用户在“系统设置 > 隐私与安全性”手动覆盖拦截（会在Endpoint Security层产生gatekeeper_user_override事件）；二是借供应链攻击复用既有可信软件信任链；三是经NPM或PyPI恶意包绕过常规浏览器下载隔离标记；四是利用已签名/已公证恶意软件在Apple CDHash吊销机制失效或滞后窗口内的存续能力持续执行。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过假安装向导诱导用户前往系统设置手动放行，或借NPM/PyPI与公证恶意包切入macOS终端 → 2. 手动放行触发gatekeeper_user_override系统覆写事件，而公证恶意包与包管理器载荷直接绕过常规拦截 → 3. 当Apple后续下发CDHash吊销列表时，已落盘持久化或变体载荷仍可能因吊销失效窗口继续存活 → 4. 端侧需结合gatekeeper_user_override遥测与行为监测弥补静态签名吊销的滞后盲区

## 3. 权威披露核心信号与界面诱骗机制
> Gatekeeper面临设置手动放行（gatekeeper_user_override）、供应链复用、NPM/PyPI恶意包与CDHash吊销失效四大绕过面，需叠加Endpoint Security行为审计。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应强制订阅Endpoint Security的gatekeeper_user_override事件，一旦监测到用户手动覆盖Gatekeeper放行未知应用，立即对该进程启动增强态TCC/Keychain/外联沙箱追踪。

## 5. 权威一手信源
- [When CDHash Revocation Fails to Kill - OBTS v8](https://objectivebythesea.org/v8/talks/OBTS_v8_fSaljooki.pdf)
