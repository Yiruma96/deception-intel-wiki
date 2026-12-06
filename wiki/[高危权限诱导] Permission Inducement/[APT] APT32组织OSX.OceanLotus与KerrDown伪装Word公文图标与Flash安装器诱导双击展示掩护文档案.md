---
title: "[APT] APT32组织OSX.OceanLotus与KerrDown伪装Word公文图标与Flash安装器诱导双击展示掩护文档案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "东南亚与全球"
date: "2019-02"
hop: "Hop-88A"
ui_self_check: "人权媒体与科研人员收到压缩包解压看到逼真的Word文档图标或Flash升级向导，双击打开后前台弹出正常越南语或业务文档供阅读而后台已执行多层解密植入后门。"
---

# [APT] APT32组织OSX.OceanLotus与KerrDown伪装Word公文图标与Flash安装器诱导双击展示掩护文档案

## 0. §四.4 界面诱骗一句话自检
> 人权媒体与科研人员收到压缩包解压看到逼真的Word文档图标或Flash升级向导，双击打开后前台弹出正常越南语或业务文档供阅读而后台已执行多层解密植入后门。

## 1. 事件摘要与核心载体
Palo Alto Unit 42与安全机构追踪东南亚APT32（OceanLotus）针对macOS目标的高级界面欺骗链路：攻击者将自定义下载器KerrDown与OSX.OceanLotus后门精心封装为无扩展名暴露、带高清Microsoft Word文档图标的应用包或伪造Adobe Flash安装器，目标双击运行后程序率先释放并调用系统默认阅读器打开真实诱饵公文消除警觉，后台在用户态完成多阶段AES解密驻留。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉邮件投递内含顶着高清Word办公文档图标的macOS应用包或假Flash升级安装器 → 2. 目标在访达中误将其认作普通业务Word文稿双击触发捆绑包内可执行加载器 → 3. 加载器立即释放诱饵Word或PDF公文并拉起办公软件在前台全屏展示掩盖进程活动 → 4. 后台运行KerrDown下载器拉取OSX.OceanLotus核心后门写入LaunchAgents持久窃密

## 3. 权威披露原话与界面诱骗信号
> OceanLotus distributes its macOS backdoor and custom KerrDown downloader via fake Adobe Flash Player installers and malicious app bundles disguised with Word document icons that display decoy documents to victims upon execution.

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对邮件归档解压出的无可见.app后缀但具备捆绑包目录结构与Word/PDF伪装图标的文件向用户弹出强可执行风险提示。

## 5. 权威一手信源
- [Tracking OceanLotus' Custom Downloader KerrDown and Decoy Lures](https://unit42.paloaltonetworks.com/tracking-oceanlotus-new-downloader-kerrdown/)
- [OSX.OceanLotus Malware Family Technical Dossier](https://malpedia.caad.fkie.fraunhofer.de/details/osx.oceanlotus)
