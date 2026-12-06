---
title: "[事件] Marcher与Exobot银行木马伪装Netflix及运动应用图文引导关停未知来源限制并索取设备管理员投射覆盖层案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与澳洲"
date: "2017-06"
hop: "Hop-93A"
ui_self_check: "受害者收到彩信或网页弹窗引导下载伪装Netflix、Runtastic或Flash更新的安装包，按落地页配图关掉未知来源安全拦截并在首屏批准设备管理员权限后，打开大通、花旗或Coinbase时被JSON动态钓鱼页无缝覆盖。"
---

# [事件] Marcher与Exobot银行木马伪装Netflix及运动应用图文引导关停未知来源限制并索取设备管理员投射覆盖层案

## 0. §四.4 界面诱骗一句话自检
> 受害者收到彩信或网页弹窗引导下载伪装Netflix、Runtastic或Flash更新的安装包，按落地页配图关掉未知来源安全拦截并在首屏批准设备管理员权限后，打开大通、花旗或Coinbase时被JSON动态钓鱼页无缝覆盖。

## 1. 事件摘要与核心载体
ThreatFabric与Zscaler持续追踪高度活跃的安卓银行木马Marcher（又名Exobot）：通过短信/彩信钓鱼链接或广告弹窗分发冒充Netflix、WhatsApp、Runtastic运动软件或Adobe Flash的APK，配套专属引导画面手把手教用户进入安全设置允许未知来源安装；启动后强索Device Admin设备管理员与短信权限并迅速抹除桌面图标，依托内置JSON配置表实时监测40余款美澳欧银行、PayPal与Coinbase启动事件，瞬时加载远端托管的高仿真登录与信用卡覆盖窗并转发全部短信OTP。

## 2. 端侧交互行为链（4 阶段）
1. 短信彩信与弹窗广告以Netflix、运动应用或Flash升级为诱饵展示分步图解引导开启未知来源侧载 → 2. 安装启动时要求授予Device Admin设备管理员与短信读写权限，随即移除桌面应用图标潜伏 → 3. 上报本机已安装应用清单并根据内置JSON映射表轮询监测40余款国际银行与加密交易所启动 → 4. 在目标金融应用或Play商店前台瞬间覆盖云端拉取的同款登录绑卡页并实时转发验证短信

## 3. 权威披露原话与界面诱骗信号
> ThreatFabric与Zscaler分析指出，Marcher（Exobot）借假冒Netflix、Runtastic与Flash升级页面指导用户放开第三方安装安全限制，安装时索取设备管理员与短信权限后隐标驻留，按JSON配置对数十家银行及Coinbase实施动态网页覆盖窃密。

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger拦截网页端假冒流媒体与播放器升级的未知来源开启向导，并由HSDR阻断无桌面图标且持有Device Admin的后台进程在金融应用切至前台瞬间拉起全屏WebView。

## 5. 权威一手信源
- [Exobot (Marcher): Android Banking Trojan Requesting Device Admin and Dynamic Overlays - ThreatFabric](https://www.threatfabric.com/blogs/exobot_android_banking_trojan_on_the_rise)
- [New Wave of Android Marcher Malware Posing as Flash & Popular Apps - Zscaler](https://www.zscaler.com/blogs/security-research/new-android-marcher-variant-posing-adobe-flash-player-update)
