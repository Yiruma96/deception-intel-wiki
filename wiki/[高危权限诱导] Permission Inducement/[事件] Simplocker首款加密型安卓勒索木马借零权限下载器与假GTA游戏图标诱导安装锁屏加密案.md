---
title: "[事件] Simplocker首款加密型安卓勒索木马借零权限下载器与假GTA游戏图标诱导安装锁屏加密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东欧与全球"
date: "2014-06"
hop: "Hop-87A"
ui_self_check: "受害者先安装看似零敏感权限的USSDDualWidget小工具，随后被弹窗重定向诱导开启未知来源侧载顶着侠盗猎车手GTA图标的木马，启动即遭全盘SD卡文件加密与前置拍照锁屏。"
---

# [事件] Simplocker首款加密型安卓勒索木马借零权限下载器与假GTA游戏图标诱导安装锁屏加密案

## 0. §四.4 界面诱骗一句话自检
> 受害者先安装看似零敏感权限的USSDDualWidget小工具，随后被弹窗重定向诱导开启未知来源侧载顶着侠盗猎车手GTA图标的木马，启动即遭全盘SD卡文件加密与前置拍照锁屏。

## 1. 事件摘要与核心载体
ESET披露首款兼具文件加密与Tor通信能力的安卓勒索家族Android/Simplocker演进链路：攻击者先分发几乎不声明任何危险权限的伪装小部件USSDDualWidget通过用户权限审视，启动后自动打开外部重定向URL诱导下载伪装成热门手游Grand Theft Auto: San Andreas或视频播放器的核心载荷，激活管理与存储权限后加密文档并展示前置相机抓拍照锁屏勒索。

## 2. 端侧交互行为链（4 阶段）
1. 分发零敏感静态权限的伪装桌面小部件USSDDualWidget降低用户安装警惕 → 2. 启动小部件自动拉起浏览器重定向跳转受控服务器推送伪装GTA手游图标的二阶段包 → 3. 诱导用户开启未知来源侧载并批准存储与管理员权限运行假游戏程序 → 4. 后台AES加密SD卡照片文档、连接Tor洋葱C2并展示受害者自拍恐吓界面索要赎金

## 3. 权威披露原话与界面诱骗信号
> The downloader masquerading as USSDDualWidget has practically no potentially harmful permissions so a user who scrutinizes permissions may allow it, before redirecting to serve Android/Simplocker posing as Grand Theft Auto: San Andreas to encrypt files and display a camera photo nag screen.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger追踪零权限空壳下载器首次启动即跳外部链接侧载二阶段高危包并执行存储加密与锁屏置顶的跨应用攻击链。

## 5. 权威一手信源
- [Simplocker ransomware: New variants spread by Android downloader apps](https://www.welivesecurity.com/2014/06/25/simplocker-new-variants/)
