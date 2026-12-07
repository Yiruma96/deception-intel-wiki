---
title: "[事件] OBTS v6剖析macOS文件系统级攻击Lateralus借危险重命名与路径控制绕过用户级TCC数据库目录隔离"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-10"
hop: "Hop-127B"
ui_self_check: "即便macOS直接禁止普通进程修改~/Library/Application Support/com.apple.TCC/，攻击者仍可借文件系统危险重命名（Dangerous Rename）与完整路径控制技术（Lateralus）迂回篡改TCC受保护状态。"
---

# [事件] OBTS v6剖析macOS文件系统级攻击Lateralus借危险重命名与路径控制绕过用户级TCC数据库目录隔离

## 0. §四.4 界面诱骗一句话自检
> 即便macOS直接禁止普通进程修改~/Library/Application Support/com.apple.TCC/，攻击者仍可借文件系统危险重命名（Dangerous Rename）与完整路径控制技术（Lateralus）迂回篡改TCC受保护状态。

## 1. 事件摘要与核心载体
Objective by the Sea v6演讲《Unexpected, Unreasonable, Unfixable: Filesystem Attacks on macOS》（Gergely Kalman）深度揭示macOS文件系统原语与TCC隐私保护机制之间的结构性冲突：尽管SIP与沙箱阻止低权进程直接读写~/Library/Application Support/com.apple.TCC/目录以篡改TCC.db，但研究通过Lateralus等漏洞案例实证，攻击者可通过对父路径或关联目录实施“危险重命名（Dangerous Rename）”与内容可控的路径替换，间接绕过系统对TCC目录的直接保护边界。

## 2. 端侧交互行为链（4 阶段）
1. 低权限恶意载荷落地macOS终端，企图在无用户交互弹窗下获取隐私目录或设备资源权限 → 2. 规避对~/Library/Application Support/com.apple.TCC/的直接写操作以绕过SIP/沙箱直拦 → 3. 利用文件系统危险重命名与路径替换原语（Lateralus思路）劫持系统组件访问受控目录 → 4. 借路径混淆间接突破TCC防护边界完成静默授权或敏感数据窃取

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v6借Lateralus实证macOS文件系统危险重命名与路径替换原语可迂回挑战TCC目录隔离，暴露纯路径黑名单防护的根本局限。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需通过Endpoint Security监控针对~/Library/Application Support/及其上级路径的异常目录重命名、符号链接挂载与TCC相关文件原子替换行为。

## 5. 权威一手信源
- [Unexpected, Unreasonable, Unfixable: Filesystem Attacks on macOS - OBTS v6](https://objectivebythesea.org/v6/talks/OBTS_v6_gKalman.pdf)
