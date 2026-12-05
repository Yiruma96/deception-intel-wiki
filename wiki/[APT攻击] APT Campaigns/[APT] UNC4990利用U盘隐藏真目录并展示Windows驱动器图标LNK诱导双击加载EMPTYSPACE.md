---
title: "[APT] UNC4990利用U盘隐藏真目录并展示Windows驱动器图标LNK诱导双击加载EMPTYSPACE"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "意大利及欧洲医疗交通建筑机构"
date: "2024-01"
ui_self_check: "受害者在插入受感染USB闪存盘后的资源管理器界面，看到命名为“厂商名+容量（如KINGSTON 32GB）”且设为Windows默认磁盘驱动器图标的LNK快捷方式，误当真实U盘分区双击触发木马。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] UNC4990利用U盘隐藏真目录并展示Windows驱动器图标LNK诱导双击加载EMPTYSPACE

## 0. §四.4 界面诱骗一句话自检
> 受害者在插入受感染USB闪存盘后的资源管理器界面，看到命名为“厂商名+容量（如KINGSTON 32GB）”且设为Windows默认磁盘驱动器图标的LNK快捷方式，误当真实U盘分区双击触发木马。

## 1. 事件摘要与核心载体
Google Cloud Mandiant 披露在欧洲高频传播的 UNC4990 移动介质界面障眼法行动：在受感染 U 盘根目录隐藏真实文件夹，仅留一个设为 Windows 默认硬盘驱动器图标且以品牌容量命名的 `.lnk` 快捷方式；员工误当磁盘分区双击浏览文件时，前台正常打开隐藏目录麻痹用户，后台经合法平台预览页拉取 EMPTYSPACE 与 QUIETBOARD 后门。

## 2. 端侧交互行为链（4 阶段）
1. 通过外包与办公流转将受感染 USB 闪存盘接入医疗、交通与建筑企业终端 → 2. U 盘根目录仅显示设为系统默认驱动器图标的容量命名 `.lnk` 快捷方式 → 3. 员工误认磁盘分区双击打开，前台正常弹出隐藏文件夹内容掩盖异常 → 4. 后台脚本经 Vimeo/Ars Technica 等合法页面编码文本拉取部署 EMPTYSPACE 后门。

## 3. 权威披露原话与界面诱骗信号
> the icon of the LNK file was set to the Microsoft Windows default icon for drives. This was likely done to entice unsuspecting users to double click the file.

## 4. 3B Agent 端侧防御与检测要点
端侧对外接可移动介质（Removable Drive）根目录下的 `.lnk` 快捷方式调用 `cmd`/`powershell`/`explorer` 链条实施默认拦截并强制显示扩展名。

## 5. 权威一手信源
- [Google Cloud Mandiant: Evolution of UNC4990 USB Malware EMPTYSPACE](https://cloud.google.com/blog/topics/threat-intelligence/unc4990-evolution-usb-malware/)
