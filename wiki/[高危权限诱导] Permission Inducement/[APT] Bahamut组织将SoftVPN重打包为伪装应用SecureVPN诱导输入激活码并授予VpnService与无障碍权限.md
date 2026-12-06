---
title: "[APT] Bahamut组织将SoftVPN重打包为伪装应用SecureVPN诱导输入激活码并授予VpnService与无障碍权限"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东与南亚"
date: "2022-11"
hop: "Hop-81A"
ui_self_check: "受害者在伪装虚拟专网应用首屏输入专属激活码解锁界面后，在系统弹出的网络连接请求框与设置页中被加密通信提示诱导授予VpnService隧道与无障碍服务权限。"
---

# [APT] Bahamut组织将SoftVPN重打包为伪装应用SecureVPN诱导输入激活码并授予VpnService与无障碍权限

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装虚拟专网应用首屏输入专属激活码解锁界面后，在系统弹出的网络连接请求框与设置页中被加密通信提示诱导授予VpnService隧道与无障碍服务权限。

## 1. 事件摘要与核心载体
雇佣黑客Bahamut借仿冒站分发篡改版SoftVPN安卓安装包，要求输入激活码后触发VpnService连接请求弹窗与无障碍L2引导窃密。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼渠道定向投递仿冒下载链接与专属激活码诱导侧载安装 → 2. 首屏校验激活码通过后弹出系统VpnService连接请求弹窗建立真实隧道 → 3. 弹出无障碍L2引导窗诱骗手动开启无障碍服务 → 4. 后台键盘记录窃取Signal与Telegram消息并回传本地数据库

## 3. 权威披露原话与界面诱骗信号
> once the Bahamut spyware is launched, it requests an activation key before the VPN and spyware functionality can be enabled

## 4. 3B Agent 端侧防御与检测要点
关联检测侧载虚拟专网应用的激活码门控行为及VpnService与无障碍权限的异常共现。

## 5. 权威一手信源
- [Bahamut cybermercenary group targets Android users with fake VPN apps - ESET Research](https://www.welivesecurity.com/2022/11/23/bahamut-cybermercenary-group-targets-android-users-fake-vpn-apps/)
