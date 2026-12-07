---
title: "[事件] Android官方ContentResolver困惑代理人（Confused Deputy）规范揭示借file与与与 URI诱骗高权邮件与分享App代读受保护私有文件"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-135A"
ui_self_check: "零权限恶意应用向已持有高权限的邮件或分享客户端传递特制file://或内部Provider URI，诱使其作为“困惑代理人”将本应用受保护私有附件打包回传给攻击者。"
---

# [事件] Android官方ContentResolver困惑代理人（Confused Deputy）规范揭示借file与与与 URI诱骗高权邮件与分享App代读受保护私有文件

## 0. §四.4 界面诱骗一句话自检
> 零权限恶意应用向已持有高权限的邮件或分享客户端传递特制file://或内部Provider URI，诱使其作为“困惑代理人”将本应用受保护私有附件打包回传给攻击者。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Content resolvers》将ContentResolver路径解析漏洞明确归类为典型的困惑代理人（Confused Deputy）权限越界攻击：攻击者自身不具备访问目标受保护数据的权限，但可构造特制file:// URI或内部ContentProvider路径并通过Intent诱发高权限应用（如邮件客户端或社交分享App）将其作为附件加载；受害高权限应用在自身权限上下文中读取了原本对攻击者不可见的受保护数据并随邮件/消息转发，形成无需任何危险权限声明的隐蔽数据中继窃取链。

## 2. 端侧交互行为链（4 阶段）
1. 无敏感权限恶意应用落地Android终端，避免触发任何高危权限申请弹窗 → 2. 构造指向目标应用受保护私有数据或他应用受限附件的恶意file://或ContentProvider URI → 3. 通过Intent拉起高信任邮件或聊天客户端诱发界面分享/发送附件流程 → 4. 受害高权客户端充当困惑代理人代为读取受保护文件并中继外泄给攻击者

## 3. 权威披露核心信号与界面诱骗机制
> Android官方ContentResolver规范指出恶意应用可借特制file:// URI将高权邮件或分享应用转化为困惑代理人，代其读取并中继受权限保护的私有文件。

## 4. 3B Agent 端侧防御与检测要点
端侧SG需排查接受外部Intent URI并通过ContentResolver直接附带发送的组件，HSDR应对外部传入指向/data/data私有路径的file:// URI附件请求实施硬拦截。

## 5. 权威一手信源
- [Content resolvers (Confused Deputy Risk) | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/content-resolver)
