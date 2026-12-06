---
title: "[事件] SuperVPN与GeckoVPN及ChatVPN以免费隐私加速诱导批准VpnService暗中采集两千一百万用户设备标识泄露案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-03"
hop: "Hop-89A"
ui_self_check: "受害者在应用商店下载主打免费匿名不记录日志的SuperVPN、GeckoVPN或ChatVPN并点击确定授予系统VpnService隧道权限后，个人邮箱、支付信息与手机IMEI序列号被后台采集并泄露暗网。"
---

# [事件] SuperVPN与GeckoVPN及ChatVPN以免费隐私加速诱导批准VpnService暗中采集两千一百万用户设备标识泄露案

## 0. §四.4 界面诱骗一句话自检
> 受害者在应用商店下载主打免费匿名不记录日志的SuperVPN、GeckoVPN或ChatVPN并点击确定授予系统VpnService隧道权限后，个人邮箱、支付信息与手机IMEI序列号被后台采集并泄露暗网。

## 1. 事件摘要与核心载体
卡巴斯基与安全研究人员披露拥有数千万下载量的免费安卓虚拟专网应用SuperVPN、GeckoVPN与ChatVPN以“零日志匿名加速”界面诱导用户点击批准系统BIND_VPN_SERVICE连接请求，后台却违背隐私承诺大举搜集并存储逾2100万名用户的姓名、电子邮箱、设备唯一序列号IMEI/UUID及账单凭证，且因服务端保留默认弱口令导致全量隐私库在黑客论坛公开售卖。

## 2. 端侧交互行为链（4 阶段）
1. 在应用商店以免费高速无日志保护隐私为卖点推广SuperVPN、GeckoVPN与ChatVPN → 2. 首屏连接按钮诱导用户点击确认Android系统VpnService全局流量接管弹窗 → 3. 后台超范围采集设备硬件序列号、账号密码哈希与账单信息上传远端数据库 → 4. 服务端默认凭据配置失误致2100万用户全套身份与终端硬件指纹在暗网遭打包兜售

## 3. 权威披露原话与界面诱骗信号
> Data from 21 million users of free Android VPN apps SuperVPN, GeckoVPN, and ChatVPN—including email addresses, payment data, and device serial numbers and IDs—was collected and put up for sale on a hacker forum.

## 4. 3B Agent 端侧防御与检测要点
结合SG + page-tagger对宣称无日志隐私保护却在请求VpnService同时调用系统接口读取设备硬件序列号与账户信息的免费VPN客户端发出隐私欺诈告警。

## 5. 权威一手信源
- [SuperVPN, GeckoVPN, and ChatVPN Free Android Apps Leak 21 Million Users' Device Data](https://www.kaspersky.com/blog/supervpn-geckovpn-chatvopn-leak/39029/)
