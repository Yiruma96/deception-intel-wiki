---
title: "[APT] Exodus间谍平台伪装二十五款移动运营商客服助手潜伏Google Play三年骗授权限拉取二阶段提权后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲（意大利）"
date: "2019-04"
hop: "Hop-94A"
ui_self_check: "手机用户从Google Play官方商店下载看似本国电信运营商推出的SIM卡与套餐服务助手应用并批准基础设备与电话权限后，后台静默拉取二阶段载荷开启反向Shell与全量录音窃密。"
---

# [APT] Exodus间谍平台伪装二十五款移动运营商客服助手潜伏Google Play三年骗授权限拉取二阶段提权后门案

## 0. §四.4 界面诱骗一句话自检
> 手机用户从Google Play官方商店下载看似本国电信运营商推出的SIM卡与套餐服务助手应用并批准基础设备与电话权限后，后台静默拉取二阶段载荷开启反向Shell与全量录音窃密。

## 1. 事件摘要与核心载体
非营利安全组织Security Without Borders与Bitdefender披露在Google Play官方商店潜伏长达三年的商业级安卓监控平台Exodus（共发现25个伪装移动运营商客服助手的意大利语马甲包）：第一阶段加载器Exodus One披着合法电信账单与套餐查询外衣绕过商店审查，诱导目标用户安装并授予手机识别码与基础权限；校验目标信息匹配后静默拉取全功能二阶段载荷Exodus Two及守护进程，采集通话录音、环境音频、Wi-Fi密码与即时通讯记录。

## 2. 端侧交互行为链（4 阶段）
1. 精心制作25款仿冒本地移动通信运营商官方服务助手的意大利语应用长期上架Google Play → 2. 诱导目标用户从官方商店放心下载并在首屏批准读取电话状态与网络配置权限 → 3. 第一阶段Exodus One校验IMEI与手机号命中目标池后连接C2拉取二阶段核心包Exodus Two → 4. 启动本地反向Shell与rootdaemon提权采集进程，全量窃取通话录音、相机照片与社交数据库

## 3. 权威披露原话与界面诱骗信号
> Security Without Borders与Bitdefender调查指出，商业监控软件Exodus伪装成25款移动运营商服务应用绕过Google Play过滤潜伏数年，由一阶段收集设备标识后动态下发二阶段全功能监控载荷。

## 4. 3B Agent 端侧防御与检测要点
通过端侧SG + HSDR核验电信运营商官方应用开发者主体签名，严禁商店工具类应用在运行期动态拉取执行未签名ELF二进制（如rootdaemon）及建立反向Shell。

## 5. 权威一手信源
- [Italian Android Spyware Exodus Infected Google Play Store for Years via Fake Carrier Apps - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/italian-android-spyware-infected-google-play-store-for-years-researchers-find)
