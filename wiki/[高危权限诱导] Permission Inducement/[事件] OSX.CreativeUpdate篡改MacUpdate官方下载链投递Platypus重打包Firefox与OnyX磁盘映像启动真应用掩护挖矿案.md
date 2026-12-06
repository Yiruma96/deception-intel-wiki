---
title: "[事件] OSX.CreativeUpdate篡改MacUpdate官方下载链投递Platypus重打包Firefox与OnyX磁盘映像启动真应用掩护挖矿案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-02"
hop: "Hop-91B"
ui_self_check: "受害者在老牌软件聚合站MacUpdate点击下载热门浏览器Firefox或系统维护工具OnyX的DMG镜像拖入安装并双击打开后，正版Firefox界面正常弹出毫无异样，但后台已被掉包外壳静默植入常驻门罗币挖矿程序。"
---

# [事件] OSX.CreativeUpdate篡改MacUpdate官方下载链投递Platypus重打包Firefox与OnyX磁盘映像启动真应用掩护挖矿案

## 0. §四.4 界面诱骗一句话自检
> 受害者在老牌软件聚合站MacUpdate点击下载热门浏览器Firefox或系统维护工具OnyX的DMG镜像拖入安装并双击打开后，正版Firefox界面正常弹出毫无异样，但后台已被掉包外壳静默植入常驻门罗币挖矿程序。

## 1. 事件摘要与核心载体
Malwarebytes与Objective-See披露攻陷知名Mac软件分发门户MacUpdate下载链接的供应链社工战役OSX.CreativeUpdate：攻击者篡改Firefox、OnyX与Deeper三款高人气软件的下载指向，向用户下发经Platypus工具重打包并重新签名的恶意DMG磁盘映像；当用户按常规习惯挂载DMG拖入Applications点击启动时，外壳脚本先把隐藏在Resources子目录中的正版Firefox/OnyX拉起呈现给用户消除怀疑，同时在后台静默下载注册LaunchAgent常驻运行加密挖矿载荷。

## 2. 端侧交互行为链（4 阶段）
1. 入侵第三方Mac软件聚合平台篡改Firefox、OnyX与Deeper官方页面的下载按钮链接 → 2. 用户下载挂载重签名DMG映像并将看似无异的应用图标拖入应用程序目录双击运行 → 3. Platypus外壳脚本立即调起内嵌在Resources目录里的原版真实Firefox或OnyX窗口稳住用户 → 4. 后台静默从远端拉取命令行挖矿组件写入用户LaunchAgents目录实施持久化算力劫持

## 3. 权威披露原话与界面诱骗信号
> Distributed via hacked download links on MacUpdate in the guise of known apps such as Firefox, OnyX, and Deeper, OSX.CreativeUpdate uses a signed wrapper bundle that launches the real application from Resources so the user suspects nothing while installing a persistent background cryptominer.

## 4. 3B Agent 端侧防御与检测要点
通过端侧SG核验知名软件（如Firefox）的开发者Team ID与官方基准证书是否匹配，拦截外层为Platypus脚本加载器且内层嵌套正版App的套壳重签名Bundle。

## 5. 权威一手信源
- [New Mac Cryptominer OSX.CreativeUpdate Distributed via a MacUpdate Hack - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/02/new-mac-cryptominer-distributed-via-a-macupdate-hack)
- [The Mac Malware of 2018: OSX.CreativeUpdate Trojanized Bundle Analysis - Objective-See](https://objective-see.org/blog/blog_0x3C.html)
