---
title: "[事件] Godfather Tech商业欺诈武器库借77项假权限混淆壳与国产五品牌权限脚本诱导授予设备管理员及通知监听案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球56个国家与地区（仿冒182家银行与38家加密平台）"
date: "2026-11"
hop: "Hop-101A"
ui_self_check: "受害者从钓鱼页安装填充77项随机假权限的Flutter投放器或重打包PicsArt应用，按针对华为、小米、OPPO、vivo和三星定制的分品牌引导开启无障碍、通知监听、设备管理员与录屏权限后，锁屏状态下的手机与182家银行账户被全面接管。"
---

# [事件] Godfather Tech商业欺诈武器库借77项假权限混淆壳与国产五品牌权限脚本诱导授予设备管理员及通知监听案

## 0. §四.4 界面诱骗一句话自检
> 受害者从钓鱼页安装填充77项随机假权限的Flutter投放器或重打包PicsArt应用，按针对华为、小米、OPPO、vivo和三星定制的分品牌引导开启无障碍、通知监听、设备管理员与录屏权限后，锁屏状态下的手机与182家银行账户被全面接管。

## 1. 事件摘要与核心载体
CloudSEK披露覆盖56个国家182家银行及38个加密货币与支付平台的商业级Android远控欺诈工具包Godfather Tech（源自Flying Eagle代码演进）：其投放层包含填充77条随机伪造权限名以掩盖安装权限的Flutter空壳`ghost_template.apk`、篡改伪加密ZIP标志位捆绑56.6 MB高熵载荷的`Pulse`投放器及重打包正版PicsArt的`migrator_full.apk`；397字节配置壳`com.se.lfi`内置针对华为、三星、小米、OPPO、vivo五大厂商ROM定制的分步权限诱导脚本，引导并自动辅助受害者依次开启无障碍服务、通知访问、设备管理员绑定（`BIND_DEVICE_ADMIN`）与`MediaProjection`录屏，配合`libkeepalive_engine`防卸载常驻与182套银行/助记词覆盖层实施锁屏接管。

## 2. 端侧交互行为链（4 阶段）
1. 利用填充77项随机假权限名的Flutter投放壳、伪加密DEX大体积包或重打包PicsArt诱导受害者完成侧载启动 → 2. 读取`assets/config.json`按本机ROM品牌调用华为、小米、OPPO、vivo或三星专属权限开启引导脚本 → 3. 串行诱导并联动授予无障碍、通知监听、设备管理员防卸载、关闭锁屏保护（Keyguard）及MediaProjection录屏特权 → 4. 借`QUERY_ALL_PACKAGES`回传已装金融应用清单精准挂载182家银行与38家钱包钓鱼覆盖层窃取口令、OTP与助记词

## 3. 权威披露原话与界面诱骗信号
> CloudSEK逆向分析证实，Godfather Tech武器库在投放器Manifest填充77项伪造权限干扰审查，并通过内置华为、三星、小米、OPPO、vivo专属权限脚本诱导开启无障碍、通知监听、设备管理员与录屏投影以接管锁定手机。

## 4. 3B Agent 端侧防御与检测要点
在SG层对Manifest异常声明数十项未定义随机字符串权限及ZIP伪加密标志位APK直接提级深扫，并在HSDR层拦截按OEM品牌定制跨设置页批量激活`BIND_DEVICE_ADMIN`、通知监听与`MediaProjection`的组合提权链。

## 5. 权威一手信源
- [182 Banks, 38 Crypto Platforms, One Toolkit: The Godfather Tech Android Fraud Arsenal - CloudSEK](https://www.cloudsek.com/blog/182-banks-38-crypto-platforms-one-toolkit-the-godfather-tech-android-fraud-arsenal)
