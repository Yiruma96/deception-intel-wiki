---
title: "[事件] DAAM安卓僵尸网络捆绑跨境代理应用Psiphon诱导批准VpnService连接与无障碍权限窃密勒索"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（主攻亚洲）"
date: "2023-04"
hop: "Hop-81A"
ui_self_check: "受害者在运行第三方渠道下载的捆绑版Psiphon跨境加速应用时，被突破网络限制与服务运行提示诱导批准系统VpnService连接请求并开启无障碍服务。"
---

# [事件] DAAM安卓僵尸网络捆绑跨境代理应用Psiphon诱导批准VpnService连接与无障碍权限窃密勒索

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行第三方渠道下载的捆绑版Psiphon跨境加速应用时，被突破网络限制与服务运行提示诱导批准系统VpnService连接请求并开启无障碍服务。

## 1. 事件摘要与核心载体
黑产将DAAM木马注入Psiphon安卓安装包，借代理功能诱导批准VpnService连接弹窗与无障碍L2权限，后台录制通话并记录按键。

## 2. 端侧交互行为链（4 阶段）
1. 第三方渠道分发捆绑DAAM恶意代码的木马化Psiphon安卓安装包 → 2. 启动真实代理界面诱导批准系统VpnService网络连接请求降低戒心 → 3. 引导进入系统设置开启无障碍服务并授予录音与存储读写权限 → 4. 监听社交应用网络通话活动自动录音并执行键盘记录与文件加密勒索

## 3. 权威披露原话与界面诱骗信号
> The mentioned malicious sample is the Trojanized version of the Psiphon application and identified as DAAM Android Botnet

## 4. 3B Agent 端侧防御与检测要点
校验主流代理客户端签名一致性，阻断同时申请VpnService与无障碍监听及动态类加载的篡改包。

## 5. 权威一手信源
- [DAAM Botnet Spread Via Trojanized Android Apps - Cyble](https://cyble.com/blog/daam-android-botnet-being-distributed-through-trojanized-applications/)
