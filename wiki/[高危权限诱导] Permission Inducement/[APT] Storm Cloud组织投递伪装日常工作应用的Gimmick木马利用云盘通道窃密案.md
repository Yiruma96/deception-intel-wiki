---
title: "[APT] Storm Cloud组织投递伪装日常工作应用的Gimmick木马利用云盘通道窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "亚太"
date: "2022-03"
hop: "Hop-84B"
ui_self_check: "受害者在日常办公桌面或目录界面中，被定制成与自身岗位常用软件及工作文稿高度一致的名称与图标诱导直接点击运行恶意程序并授予用户目录驻留权限。"
---

# [APT] Storm Cloud组织投递伪装日常工作应用的Gimmick木马利用云盘通道窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在日常办公桌面或目录界面中，被定制成与自身岗位常用软件及工作文稿高度一致的名称与图标诱导直接点击运行恶意程序并授予用户目录驻留权限。

## 1. 事件摘要与核心载体
Storm Cloud针对亚太企业投递伪装常用办公程序的Gimmick载荷，诱导员工运行并注册启动代理，仅在工作日借合法云盘通道隐蔽回连窃密。

## 2. 端侧交互行为链（4 阶段）
1. 针对亚太目标员工岗位特征定制同名同路径的伪装办公应用程序 → 2. 诱导用户直接点击启动并在用户个人资源库静默注册启动代理 → 3. 解密内置授权凭据并仅在当地工作时段连接公共云盘服务 → 4. 通过云盘加密文件队列异步下发终端命令并回传凭据与敏感文件

## 3. 权威披露原话与界面诱骗信号
> The file name and install path were unique to the victim system and had been configured in a manner designed to blend in with job functions of the user.

## 4. 3B Agent 端侧防御与检测要点
审计用户目录伪装办公应用的启动代理注册行为，结合工作日节律性云存储接口加密传输特征识别隐蔽信道。

## 5. 权威一手信源
- [Storm Cloud on the Horizon: GIMMICK Malware Strikes at macOS - Volexity](https://www.volexity.com/blog/2022/03/22/storm-cloud-on-the-horizon-gimmick-malware-strikes-at-macos/)
- [New macOS malware Gimmick detected and protected against - Jamf](https://www.jamf.com/blog/jamf-gimmick-malware-pulling-strings-macos/)
