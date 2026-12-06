---
title: "[APT] 朝鲜Contagious Interview假招聘官诱导开发者挂载MiroTalk与FreeConference视频会议DMG窃取钥匙串案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球软件与Web3开发者"
date: "2024-10"
hop: "Hop-91B"
ui_self_check: "求职开发者在远程面试邀约中按假HR要求从仿冒域名下载挂载MiroTalk.dmg或FreeConference会议客户端手动放行打开后，会议无法正常接通但iCloud钥匙串、十余款加密钱包扩展与浏览器密码已被洗劫。"
---

# [APT] 朝鲜Contagious Interview假招聘官诱导开发者挂载MiroTalk与FreeConference视频会议DMG窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 求职开发者在远程面试邀约中按假HR要求从仿冒域名下载挂载MiroTalk.dmg或FreeConference会议客户端手动放行打开后，会议无法正常接通但iCloud钥匙串、十余款加密钱包扩展与浏览器密码已被洗劫。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42与Objective-See披露朝鲜关联威胁组织Contagious Interview（DEV#POPPER）针对macOS开发者的原生磁盘映像社工链：假冒猎头或技术面试官在求职沟通中要求候选人使用指定视频会议软件参加面试，诱导其从高仿域名下载未签名的MiroTalk.dmg或FreeConference安装包并手动绕过Gatekeeper启动；内部原生版BeaverTail窃密器随即洗劫iCloud Keychain钥匙串及Chrome/Brave/Opera钱包插件，并拉取二阶段Python后门InvisibleFerret与AnyDesk建立持久远控。

## 2. 端侧交互行为链（4 阶段）
1. 假冒Web3或科技企业招聘官邀约远程视频面试并指定下载专属会议客户端MiroTalk或FreeConference → 2. 诱导macOS开发者从仿冒会议站点下载未签名DMG磁盘映像并在系统设置手动放行启动 → 3. 原生Mach-O版BeaverTail执行搜刮iCloud钥匙串与主流浏览器加密货币扩展私钥数据库 → 4. 自动拉取独立Python环境运行二阶段后门InvisibleFerret并静默部署AnyDesk实现持久化远控

## 3. 权威披露原话与界面诱骗信号
> In the Contagious Interview campaign, DPRK threat actors approach job seekers as fake recruiters requesting they join a hiring meeting via trojanized MiroTalk.dmg or FreeConference installers, delivering native BeaverTail to steal iCloud Keychain and crypto wallets before dropping InvisibleFerret.

## 4. 3B Agent 端侧防御与检测要点
在端侧结合SG + HSDR拦截求职沟通场景下新下载的未签名视频会议App刚一启动即遍历读取~/Library/Keychains、浏览器扩展IndexedDB钱包目录并静默拉取Python解释器与AnyDesk。

## 5. 权威一手信源
- [Contagious Interview: DPRK Threat Actors Lure Tech Job Seekers with MiroTalk and FreeConference - Unit 42](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters/)
- [North Korean Hackers Update Native BeaverTail Malware in MiroTalk.dmg for macOS](https://thehackernews.com/2024/07/north-korean-hackers-update-beavertail.html)
