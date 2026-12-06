---
title: "[APT] Higaisa借节庆贺卡与疫情简报伪装图标快捷方式诱导双击展示掩护文档植入后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "朝鲜半岛及东亚外交贸易圈"
date: "2020-06"
hop: "Hop-78B"
ui_self_check: "涉朝外交与经贸人员在解压邮件归档包后的资源管理器界面看到顶着文档图标的新年贺卡及疫情防护简报，双击快捷方式查阅前台真实掩护文档时触发多阶段远控木马加载。"
---

# [APT] Higaisa借节庆贺卡与疫情简报伪装图标快捷方式诱导双击展示掩护文档植入后门案

## 0. §四.4 界面诱骗一句话自检
> 涉朝外交与经贸人员在解压邮件归档包后的资源管理器界面看到顶着文档图标的新年贺卡及疫情防护简报，双击快捷方式查阅前台真实掩护文档时触发多阶段远控木马加载。

## 1. 事件摘要与核心载体
定向攻击组织向涉朝外交与贸易人员投递压缩附件，将恶意快捷方式伪装成新年问候与疫情防护公文图标，诱导双击查看前台真实掩护PDF同时在后台解码植入远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪装新年问候或疫情简报的邮件压缩附件 → 2. 篡改快捷方式图标伪装成常规PDF文档诱使点击 → 3. 双击后前台弹出真实新年贺卡或防疫指南掩护文档 → 4. 后台隐蔽解码释放多阶段加载器建立加密远控回连

## 3. 权威披露原话与界面诱骗信号
> In this latest incident, Higaisa used a malicious shortcut file ultimately responsible for creating a multi-stage attack that consists of several malicious scripts, payloads and decoy PDF documents.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体校验快捷方式显示图标与底层命令参数一致性，阻断一边打开掩护文档一边调用系统解码工具的行为。

## 5. 权威一手信源
- [New LNK attack tied to Higaisa APT discovered - Malwarebytes Labs](https://www.threatdown.com/blog/higaisa/)
- [The Return of the Higaisa APT - Zscaler ThreatLabZ](https://www.zscaler.com/blogs/security-research/return-higaisa-apt)
