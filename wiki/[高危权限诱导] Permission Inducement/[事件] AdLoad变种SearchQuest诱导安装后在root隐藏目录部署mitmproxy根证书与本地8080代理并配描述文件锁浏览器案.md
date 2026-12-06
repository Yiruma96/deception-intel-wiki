---
title: "[事件] AdLoad变种SearchQuest诱导安装后在root隐藏目录部署mitmproxy根证书与本地8080代理并配描述文件锁浏览器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-95B"
ui_self_check: "Mac用户被伪装播放器或工具安装器骗取权限后，系统网络设置被强制开启指向localhost:8080的持久化SOCKS5代理，/var/root/.mitmproxy被塞入解密证书且系统偏好设置多出锁死浏览器主页的配置描述文件。"
---

# [事件] AdLoad变种SearchQuest诱导安装后在root隐藏目录部署mitmproxy根证书与本地8080代理并配描述文件锁浏览器案

## 0. §四.4 界面诱骗一句话自检
> Mac用户被伪装播放器或工具安装器骗取权限后，系统网络设置被强制开启指向localhost:8080的持久化SOCKS5代理，/var/root/.mitmproxy被塞入解密证书且系统偏好设置多出锁死浏览器主页的配置描述文件。

## 1. 事件摘要与核心载体
SentinelLabs（Phil Stokes）深度拆解长盛不衰且迫使苹果专门为其维护独立清除器（XProtectRemediatorAdload）的顽固家族AdLoad（以SearchQuest变种为例）：受害者被虚假软件安装器诱骗执行提权后，木马一次性植入1个用户LaunchAgent、2个系统LaunchDaemons与每2.5小时执行的定时任务，更在`/var/root/.SearchQuest/`静默运行Python中间人脚本、在`/var/root/.mitmproxy`释放根证书并将系统网络SOCKS代理指向`localhost:8080`，同时下发恶意Configuration Profile配置描述文件与篡改sudoers彻底锁死浏览器。

## 2. 端侧交互行为链（4 阶段）
1. 假冒音视频解码或实用软件安装器诱导Mac用户放行运行并输入密码完成初始提权 → 2. 在用户与系统目录三路部署SearchQuestDaemon守护进程及2.5小时周期性JavaScriptCore任务互相拉起 → 3. 在/var/root/.mitmproxy投放解密证书并将系统网络设置持久化指向localhost:8080本地SOCKS5代理 → 4. 同步安装恶意Configuration Profile配置描述文件锁死Safari/Chrome设置并修改sudoers抵抗清理

## 3. 权威披露原话与界面诱骗信号
> SentinelLabs剖析报告揭示，AdLoad（SearchQuest）在/var/root隐藏目录部署Python脚本与.mitmproxy证书库，开启持久化localhost:8080网络SOCKS代理劫持流量，并配合系统配置描述文件锁死浏览器设置及篡改sudoers文件。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层联动监控“新增`localhost`回环端口全局SOCKS/HTTP代理 + `/var/root/.mitmproxy`证书生成 + 新增锁定浏览器设置Configuration Profile”的三元持久化组合并执行原子化一键清除。

## 5. 权威一手信源
- [How AdLoad (SearchQuest) macOS Malware Installs mitmproxy, SOCKS5 Proxy & Browser-Lock Profiles - SentinelLabs](https://www.sentinelone.com/labs/how-adload-macos-malware-continues-to-adapt-evade/)
