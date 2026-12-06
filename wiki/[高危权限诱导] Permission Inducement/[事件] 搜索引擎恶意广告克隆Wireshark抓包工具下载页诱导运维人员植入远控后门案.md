---
title: "[事件] 搜索引擎恶意广告克隆Wireshark抓包工具下载页诱导运维人员植入远控后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美与欧洲"
date: "2024-02"
hop: "Hop-79B"
ui_self_check: "企业网络运维人员在点击搜索推广链接进入的高仿Wireshark官方下载页面上被正版协议分析工具下载界面诱导运行捆绑后门载荷的伪装安装程序。"
---

# [事件] 搜索引擎恶意广告克隆Wireshark抓包工具下载页诱导运维人员植入远控后门案

## 0. §四.4 界面诱骗一句话自检
> 企业网络运维人员在点击搜索推广链接进入的高仿Wireshark官方下载页面上被正版协议分析工具下载界面诱导运行捆绑后门载荷的伪装安装程序。

## 1. 事件摘要与核心载体
勒索软件附属团伙投放搜索引擎竞价广告拦截Wireshark检索流量，通过校验广告点击来源参数将运维工程师定向至像素级克隆下载页，诱导运行捆绑动态库侧加载木马的伪装安装包以建立内网远控通道。

## 2. 端侧交互行为链（4 阶段）
1. 检索抓包工具时点击置顶恶意搜索广告触发来源校验跳转 → 2. 呈现像素级克隆的Wireshark官方下载界面消除戒心 → 3. 诱导运维人员下载挂载磁盘映像并运行伪装安装程序 → 4. 正常安装抓包软件掩护下侧加载释放远控信标横向渗透

## 3. 权威披露原话与界面诱骗信号
> using malvertising to convince an unsuspecting user to download

## 4. 3B Agent 端侧防御与检测要点
对搜索引擎广告跳转的软件下载落地页实施品牌视觉与域名一致性核验，并监控安装进程在公共目录释放异常运行环境与侧加载行为。

## 5. 权威一手信源
- [Darktrace - Protecting Against ALPHV BlackCat Ransomware](https://www.darktrace.com/blog/no-bad-luck-for-darktrace-combatting-alphv-blackcat-ransomware)
- [Sophos X-Ops - Into the tank with Nitrogen](https://news.sophos.com/en-us/2023/07/26/into-the-tank-with-nitrogen/)
