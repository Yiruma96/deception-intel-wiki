---
title: "[APT] Paper Werewolf投递伪装俄官方公文与采购函压缩包诱导员工双击运行植入后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "俄罗斯"
date: "2025-04"
hop: "Hop-70A"
ui_self_check: "受害者在解压邮件附件后呈现的伪装成政府部委公文与采购函图标的双扩展名文档界面，被紧急查阅官方科研采购通知的话术诱导双击打开文件，导致后台静默加载PowerModul与远控后门。"
---

# [APT] Paper Werewolf投递伪装俄官方公文与采购函压缩包诱导员工双击运行植入后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者在解压邮件附件后呈现的伪装成政府部委公文与采购函图标的双扩展名文档界面，被紧急查阅官方科研采购通知的话术诱导双击打开文件，导致后台静默加载PowerModul与远控后门。

## 1. 事件摘要与核心载体
APT组织Paper Werewolf（GOFFEE）借失陷供应商邮箱向俄罗斯政企发送冠以部委函件或采购表名称的RAR压缩包，内含伪装办公文档图标的双扩展名可执行程序，员工双击时前台弹出真实公文掩护，后台静默植入PowerModul后门。

## 2. 端侧交互行为链（4 阶段）
1. 利用被控合作方邮箱投递冠以政府部委公文与采购函标题的压缩包 → 2. 解压目录呈现伪装成PDF或Word图标的双扩展名可执行载荷 → 3. 员工双击打开核对业务内容时前台远程拉取并弹出真实公文画面掩护 → 4. 后台隐藏窗口静默执行受篡改宿主进程并部署PowerModul后门

## 3. 权威披露原话与界面诱骗信号
> When the user clicks the executable file, a decoy document is downloaded from the C2 and opened, while malicious activity is carried out in parallel.

## 4. 3B Agent 端侧防御与检测要点
企业终端统一取消隐藏已知文件扩展名，拦截归档附件中的双扩展名可执行程序并监控从解压临时目录拉起隐藏PowerShell的行为。

## 5. 权威一手信源
- [GOFFEE's recent attacks: new tools and techniques | Kaspersky Securelist](https://securelist.com/goffee-apt-new-attacks/116139/)
- [Espionage cluster Paper Werewolf engages in destructive behavior | BI.ZONE](https://bi.zone/eng/expertise/blog/paper-werewolf-sovmeshchaet-kibershpionazh-s-destruktivnymi-deystviyami/)
