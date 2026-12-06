---
title: "[事件] 技术网页代码块与伪造云盘报错利用Pastejacking剪贴板覆写诱导粘贴终端执行指令案"
schema_version: "2.3"
entry_type: "事件"
category: "[ClickFix命令诱导] ClickFix Inducement"
region: "全球"
date: "2024-06"
hop: "Hop-73B"
ui_self_check: "受害者在技术博客代码块或伪造云文档连接报错网页界面中，被复制示例排障命令或点击修复连接异常的话术欺骗，将经剪贴板覆写夹带换行符与解码脚本的恶意指令粘贴至系统终端直接触发执行。"
---

# [事件] 技术网页代码块与伪造云盘报错利用Pastejacking剪贴板覆写诱导粘贴终端执行指令案

## 0. §四.4 界面诱骗一句话自检
> 受害者在技术博客代码块或伪造云文档连接报错网页界面中，被复制示例排障命令或点击修复连接异常的话术欺骗，将经剪贴板覆写夹带换行符与解码脚本的恶意指令粘贴至系统终端直接触发执行。

## 1. 事件摘要与核心载体
Hornetsecurity与SecurityWeek披露Pastejacking剪贴板投毒链：攻击者利用网页CSS隐藏文本或JS剪贴板覆写接口，在技术教程代码块及伪造报错页劫持用户复制动作，暗中写入尾部带换行符的远控下载指令，诱导粘贴进终端即自动执行DarkGate等木马。

## 2. 端侧交互行为链（4 阶段）
1. 在技术网页代码块或伪造云文档报错页植入CSS隐藏文本与剪贴板覆写脚本 → 2. 界面展示看似无害的排障命令诱导运维开发者选中复制或点击复制按钮 → 3. 脚本暗中将尾部夹带自动回车换行符与编码载荷的系统指令写入剪贴板 → 4. 受害者切回系统终端按下粘贴键瞬间无需回车即自动执行指令拉取木马

## 3. 权威披露原话与界面诱骗信号
> The fact that web browsers allow developers to manipulate the content of the clipboard can be exploited by attackers to trick unsuspecting users into executing potentially malicious code on their systems.

## 4. 3B Agent 端侧防御与检测要点
端侧安全智能体应比对网页可见选中文本与实际写入剪贴板缓冲区的差异，对包含隐藏换行符或远程拉取的多行指令强弹窗拦截。

## 5. 权威一手信源
- [Darkgate Pastejacking – Analysis and Breakdown of the Attack Chain - Hornetsecurity](https://www.hornetsecurity.com/en/blog/darkgate-pastejacking-analysis/)
- [Pastejacking Attack Allows Hackers to Execute Malicious Code - SecurityWeek](https://www.securityweek.com/pastejacking-attack-allows-hackers-execute-malicious-code/)
