---
title: "[APT] ScarCruft投递伪装韩国金融机构安全通知的编译帮助文档诱导双击阅读窗口植入RokRAT案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "韩国"
date: "2023-05"
hop: "Hop-76B"
ui_self_check: "韩国涉朝与政企人员在双击打开伪装成金融机构安全通知的编译帮助文件阅读窗口时，被查阅账户安全公告的界面内容迷惑，在打开帮助页面的瞬间静默触发内置恶意脚本植入云端通信后门。"
---

# [APT] ScarCruft投递伪装韩国金融机构安全通知的编译帮助文档诱导双击阅读窗口植入RokRAT案

## 0. §四.4 界面诱骗一句话自检
> 韩国涉朝与政企人员在双击打开伪装成金融机构安全通知的编译帮助文件阅读窗口时，被查阅账户安全公告的界面内容迷惑，在打开帮助页面的瞬间静默触发内置恶意脚本植入云端通信后门。

## 1. 事件摘要与核心载体
安博士与安全研究团队披露朝鲜半岛定向攻击组织利用编译帮助文档发动鱼叉钓鱼，受害者双击附件后会看到逼真的韩国金融公司安全邮件通知帮助界面，而内嵌超文本标记脚本在后台静默执行命令部署远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 定向发送附带伪装成金融安全通知或学术简报的编译帮助文档邮件 → 2. 诱导目标人员双击打开附件弹出看似正常的帮助阅读窗口 → 3. 界面渲染韩文金融安全提醒正文掩护后台对象组件触发 → 4. 静默调用脚本链解密并内存加载以合法网盘为信道的远控后门

## 3. 权威披露原话与界面诱骗信号
> When the CHM file is executed, it displays a Help screen disguised as a security email from a Korean financial company.

## 4. 3B Agent 端侧防御与检测要点
端侧安全代理应对外部邮件或网盘来源的编译帮助文件实施打开预警，阻断帮助阅读器进程派生命令脚本解释器。

## 5. 权威一手信源
- [ScarCruft Distributing RokRAT Malware Disguised as Financial Security Mail (CHM) - AhnLab ASEC](https://asec.ahnlab.com/en/49089/)
- [Chain Reaction: RokRAT's Missing Link - Check Point Research](https://research.checkpoint.com/2023/chain-reaction-rokrats-missing-link/)
