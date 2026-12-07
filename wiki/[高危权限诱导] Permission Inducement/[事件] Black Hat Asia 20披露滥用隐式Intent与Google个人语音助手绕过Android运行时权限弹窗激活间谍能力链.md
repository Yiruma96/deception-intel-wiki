---
title: "[事件] Black Hat Asia 20披露滥用隐式Intent与Google个人语音助手绕过Android运行时权限弹窗激活间谍能力链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-03"
hop: "Hop-128A"
ui_self_check: "零敏感权限恶意应用无需向用户弹出可疑的相机或定位运行时授权框，而是构造隐式Intent借道已获系统高度信任的Google个人语音助手与内置应用，静默代理触发拍照或敏感硬件能力。"
---

# [事件] Black Hat Asia 20披露滥用隐式Intent与Google个人语音助手绕过Android运行时权限弹窗激活间谍能力链

## 0. §四.4 界面诱骗一句话自检
> 零敏感权限恶意应用无需向用户弹出可疑的相机或定位运行时授权框，而是构造隐式Intent借道已获系统高度信任的Google个人语音助手与内置应用，静默代理触发拍照或敏感硬件能力。

## 1. 事件摘要与核心载体
Black Hat Asia 20演讲《Hey Google, Activate Spyware!》（Yalon）深入剖析Android权限体系与隐式Intent/个人语音助手（Google Personal Assistant）之间的信任传递盲区：虽然Android安全模型要求应用必须显式声明并向用户弹窗申请CAMERA等敏感运行时权限，但无权恶意应用可通过构造特定隐式Intent或触发预装语音助手命令链路，将敏感动作委派给已持有完备硬件权限的系统内置助手与相机组件执行，在不向受害者暴露自身敏感权限请求的前提下完成间谍能力激活与持久化。

## 2. 端侧交互行为链（4 阶段）
1. 表面无害且未声明CAMERA/RECORD_AUDIO等敏感权限的恶意应用诱导用户安装 → 2. 绕过传统运行时权限申请流程，避免在受害者面前弹出可疑敏感授权提示框 → 3. 构造隐式Intent或借道系统个人语音助手指令链路向已获系统特权的内置应用发起跨组件委派 → 4. 借助可信系统组件代理执行拍照或敏感采集动作，实现零敏感权限声明的隐蔽间谍功能

## 3. 权威披露核心信号与界面诱骗机制
> Black Hat Asia 20演示零敏感权限应用可借助隐式Intent与系统个人语音助手委派执行相机等敏感操作，绕开运行时权限弹窗审查。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需建立跨组件Intent调用链审计，对后台或非用户主动交互状态下频繁向语音助手、系统相机或敏感内置组件发送委派Intent的低权限应用实施异常拦截。

## 5. 权威一手信源
- [Hey Google, Activate Spyware! - Black Hat Asia 20](https://i.blackhat.com/asia-20/Friday/asia-20-Yalon-Hey-Google-Activate-Spyware.pdf)
