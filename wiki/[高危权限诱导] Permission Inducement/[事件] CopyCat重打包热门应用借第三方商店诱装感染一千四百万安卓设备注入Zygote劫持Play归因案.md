---
title: "[事件] CopyCat重打包热门应用借第三方商店诱装感染一千四百万安卓设备注入Zygote劫持Play归因案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东南亚与北美及全球"
date: "2017-07"
hop: "Hop-87B"
ui_self_check: "受害者在第三方应用市场或钓鱼链接下载重打包的热门游戏工具并开启未知来源侧载后，手机频繁弹出全屏欺诈广告且在官方商店下载正规应用时推荐归因令牌被静默篡改。"
---

# [事件] CopyCat重打包热门应用借第三方商店诱装感染一千四百万安卓设备注入Zygote劫持Play归因案

## 0. §四.4 界面诱骗一句话自检
> 受害者在第三方应用市场或钓鱼链接下载重打包的热门游戏工具并开启未知来源侧载后，手机频繁弹出全屏欺诈广告且在官方商店下载正规应用时推荐归因令牌被静默篡改。

## 1. 事件摘要与核心载体
Check Point披露感染全球1400万台安卓终端的CopyCat大规模战役：攻击者将恶意代码重打包进热门实用工具与游戏，通过第三方应用市场与钓鱼页面诱导用户开启未知来源安装；落地后静默提权Root近800万台设备并向Android核心应用孵化守护进程Zygote注入代码，全局接管界面活动弹出欺诈安装窗并窃取Google Play referrer归因ID非法获利150万美元。

## 2. 端侧交互行为链（4 阶段）
1. 在第三方应用商店与钓鱼网页分发捆绑CopyCat载荷的热门重打包安卓应用 → 2. 诱导用户在系统安全设置开启未知来源侧载并正常启动前台宿主应用掩护 → 3. 收集设备状态后拉取多款提权模块静默Root系统并将恶意组件注入Zygote核心进程 → 4. 全面监控界面启动事件弹出虚假应用安装推荐窗并替换Google Play下载归因窃取佣金

## 3. 权威披露原话与界面诱骗信号
> CopyCat spread via popular apps repackaged with malware on third-party stores and phishing scams, infecting 14 million Android devices, injecting code into Zygote to control device activity, and displaying fraudulent ads and apps.

## 4. 3B Agent 端侧防御与检测要点
结合SG校验第三方渠道安装包的重打包签名篡改特征，并通过HSDR监控针对系统Zygote进程的内存注入与INSTALL_REFERRER广播劫持行为。

## 5. 权威一手信源
- [How the CopyCat Malware Infected 14 Million Android Devices Around the World](https://blog.checkpoint.com/2017/07/06/how-the-copycat-malware-infected-android-devices-around-the-world/)
