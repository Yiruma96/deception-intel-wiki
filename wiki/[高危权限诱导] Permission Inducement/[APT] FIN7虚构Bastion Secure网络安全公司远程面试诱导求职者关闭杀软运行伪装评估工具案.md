---
title: "[APT] FIN7虚构Bastion Secure网络安全公司远程面试诱导求职者关闭杀软运行伪装评估工具案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "东欧与全球"
date: "2021-10"
hop: "Hop-72B"
ui_self_check: "求职系统管理员与研发人员在虚构安全公司Bastion Secure的远程面试与实操考核界面中，被岗前渗透测试任务考核与保密协议话术欺骗，主动关闭终端杀毒防护并下载运行伪装成命令管理器的远控后门。"
---

# [APT] FIN7虚构Bastion Secure网络安全公司远程面试诱导求职者关闭杀软运行伪装评估工具案

## 0. §四.4 界面诱骗一句话自检
> 求职系统管理员与研发人员在虚构安全公司Bastion Secure的远程面试与实操考核界面中，被岗前渗透测试任务考核与保密协议话术欺骗，主动关闭终端杀毒防护并下载运行伪装成命令管理器的远控后门。

## 1. 事件摘要与核心载体
Recorded Future披露FIN7（Sangria Tempest）盗用合法安全厂商网页源码搭建虚假网络安全公司Bastion Secure招聘主页，在多轮远程面试后以商业渗透测试实操考核为名，诱导IT求职者禁用杀软并运行实为Carbanak与Lizar后门的伪装测试套件。

## 2. 端侧交互行为链（4 阶段）
1. 克隆真实安全企业官网搭建Bastion Secure虚假招聘门户发布高薪IT岗位 → 2. 开展远程面试签署虚假合同并以考核要求施压求职者手动关闭杀毒防护 → 3. 诱导求职者下载并运行伪装成内部渗透评估套件的命令管理器程序 → 4. 静默加载Carbanak与Lizar后门驱使受害者不知情参与企业勒索侦察

## 3. 权威披露原话与界面诱骗信号
> During the interview process, the source was given several tools for test assignments that the source would use if employed.

## 4. 3B Agent 端侧防御与检测要点
端侧安全智能体应高度警惕远程求职面试场景中要求手动关闭防病毒软件并运行未签名实操考核工具的社会工程学攻击链。

## 5. 权威一手信源
- [FIN7 Recruits Talent for Push into Ransomware (Bastion Secure) - Recorded Future](https://www.recordedfuture.com/blog/fin7-ransomware-bastion-secure)
