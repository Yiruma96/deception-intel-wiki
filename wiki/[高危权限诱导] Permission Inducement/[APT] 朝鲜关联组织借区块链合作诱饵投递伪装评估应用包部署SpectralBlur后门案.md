---
title: "[APT] 朝鲜关联组织借区块链合作诱饵投递伪装评估应用包部署SpectralBlur后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-01"
hop: "Hop-84B"
ui_self_check: "受害者在下载目录或共享目录解包界面中，被区块链业务合作与项目代码评估话术诱导手动放行未签名程序运行并批准目录读写与终端访问权限。"
---

# [APT] 朝鲜关联组织借区块链合作诱饵投递伪装评估应用包部署SpectralBlur后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者在下载目录或共享目录解包界面中，被区块链业务合作与项目代码评估话术诱导手动放行未签名程序运行并批准目录读写与终端访问权限。

## 1. 事件摘要与核心载体
朝鲜关联攻击者借区块链业务合作诱饵投递伪装项目评估包，诱导开发者解包运行未签名程序并授予目录与终端权限，建立伪终端会话执行远程命令与文件窃取。

## 2. 端侧交互行为链（4 阶段）
1. 以加密货币与区块链业务合作名义向开发者投递伪装项目评估包 → 2. 诱导目标解包手动运行未签名隐藏二进制并批准本地目录访问权限 → 3. 读取同目录加密配置文件并通过多次进程派生分配独立伪终端 → 4. 建立自定义流加密通信信道执行远程终端命令与文件覆写窃取

## 3. 权威披露原话与界面诱骗信号
> SpectralBlur is a moderately capable backdoor, that can upload/download files, run a shell, update its configuration, delete files, hibernate or sleep, based on commands issued from the C2.

## 4. 3B Agent 端侧防御与检测要点
拦截共享与下载目录中未签名隐藏可执行文件的启动行为，重点监控异常伪终端分配与加密套接字远程交互活动。

## 5. 权威一手信源
- [100DaysofYARA - SpectralBlur](https://g-les.github.io/yara/2024/01/03/100DaysofYARA_SpectralBlur.html)
- [Analyzing DPRK's SpectralBlur - Objective-See](https://objective-see.org/blog/blog_0x78.html)
