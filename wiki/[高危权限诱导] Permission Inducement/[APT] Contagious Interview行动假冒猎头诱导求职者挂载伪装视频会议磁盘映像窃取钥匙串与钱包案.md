---
title: "[APT] Contagious Interview行动假冒猎头诱导求职者挂载伪装视频会议磁盘映像窃取钥匙串与钱包案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-82B"
ui_self_check: "求职者在远程技术面试环节中，被假冒招聘官以需安装专用视频会议客户端方可接入面试间的话术诱导，在苹果电脑上挂载伪装会议软件的磁盘映像并绕过拦截授权运行。"
---

# [APT] Contagious Interview行动假冒猎头诱导求职者挂载伪装视频会议磁盘映像窃取钥匙串与钱包案

## 0. §四.4 界面诱骗一句话自检
> 求职者在远程技术面试环节中，被假冒招聘官以需安装专用视频会议客户端方可接入面试间的话术诱导，在苹果电脑上挂载伪装会议软件的磁盘映像并绕过拦截授权运行。

## 1. 事件摘要与核心载体
朝鲜背景威胁组织在Contagious Interview行动中假冒科技企业猎头邀约开发者面试，诱导下载挂载伪装视频会议软件的恶意磁盘映像并手动放行，部署BeaverTail窃密。

## 2. 端侧交互行为链（4 阶段）
1. 社交平台假冒猎头联系开发者并发起线上技术面试邀约 → 2. 以视频通话故障为由诱导下载伪装会议组件的磁盘映像 → 3. 受害者挂载映像绕过安全拦截运行安装包并展示假登录窗 → 4. 后台静默释放窃密与远控载荷搜刮浏览器密码及数字钱包

## 3. 权威披露原话与界面诱骗信号
> The attackers invite the victim to participate in an online interview, where the threat actor attempts to convince the victim to download and install malware

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对陌生外链下载的未公证会议安装包执行沙箱预检，并在新装应用并发读取浏览器凭据库与钱包目录时立即阻断。

## 5. 权威一手信源
- [Contagious Interview: DPRK Threat Actors Lure Tech Industry Job Seekers to Install New Variants of BeaverTail and InvisibleFerret Malware - Unit 42](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters/)
- [APT Lazarus: Eager Crypto Beavers, Video calls and Games - Group-IB](https://www.group-ib.com/blog/apt-lazarus-python-scripts/)
