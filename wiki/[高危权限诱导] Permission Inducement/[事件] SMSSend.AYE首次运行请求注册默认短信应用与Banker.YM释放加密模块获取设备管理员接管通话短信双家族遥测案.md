---
title: "[事件] SMSSend.AYE首次运行请求注册默认短信应用与Banker.YM释放加密模块获取设备管理员接管通话短信双家族遥测案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Android移动威胁遥测前十榜单"
date: "2023-12"
hop: "Hop-105A"
ui_self_check: "受害者运行伪装应用瞬间即被SMSSend.AYE弹窗请求点击同意将其设为系统“默认短信应用”从而双向截流全部收发信件，或被Banker.YM静默解包安装加密子模块并诱导激活设备管理员（Device Admin）全面接管电话与短信。"
---

# [事件] SMSSend.AYE首次运行请求注册默认短信应用与Banker.YM释放加密模块获取设备管理员接管通话短信双家族遥测案

## 0. §四.4 界面诱骗一句话自检
> 受害者运行伪装应用瞬间即被SMSSend.AYE弹窗请求点击同意将其设为系统“默认短信应用”从而双向截流全部收发信件，或被Banker.YM静默解包安装加密子模块并诱导激活设备管理员（Device Admin）全面接管电话与短信。

## 1. 事件摘要与核心载体
Bitdefender在移动威胁遥测月度简报（Top 10 Android Trojans）中披露两类分别围绕“默认短信角色抢占”与“设备管理员加密子包驻留”跻身全球感染量前十的代表性家族：位列榜单第四的`SMSSend.AYE`摒弃容易受限的普通运行时短信权限，在**首次启动（First Run）第一帧即调用系统角色弹窗请求用户同意将其注册为默认短信应用（Default SMS application）**——一旦获批即合法接管整机全部入站与出站短信流并实时镜像转发至C2；同登前十榜单的`Banker.YM`则采用双层Dropper结构释放安装加密子模块，诱导激活**设备管理员特权（Device Admin privileges）**抗卸载，同步夺取电话呼叫管理与短信读写权持久潜伏（同期榜单亦记录伪装Play商店索取无障碍与VNC录屏的`Marcher.AR`）。

## 2. 端侧交互行为链（4 阶段）
1. 通过重打包热门工具与仿冒快递/社交应用（如Sagawa Express、Google服务等）将木马投递至目标手机 → 2. 模式A（`SMSSend.AYE`）：首次启动立即触发系统默认应用变更对话框，诱导用户一键同意将其设为默认短信处理程序 → 3. 模式B（`Banker.YM`）：主壳解密并引导安装内部加密载荷模块，弹窗诱导激活`Device Admin`设备管理员防卸载特权 → 4. 独占写入系统SMS数据库（`SMS_DELIVER`）双向窃取收发短信或接管语音通话管理，维持长连接C2通道执行盗刷与增值扣费

## 3. 权威披露原话与界面诱骗信号
> Bitdefender全球Android木马遥测十强报告指出，高频爆发的SMSSend.AYE在首次运行时即请求用户同意注册为系统默认短信应用以双向窃取收发信息，而Banker.YM则通过释放安装加密模块获取Device Admin设备管理员特权并接管通话与短信。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层重点设防“冷启动首屏零消息列表UI支撑即拉起`ROLE_SMS`默认短信变更请求”的空壳应用，并对释放二次加密APK且紧跟请求`BIND_DEVICE_ADMIN`的链式安装流实施联动阻断。

## 5. 权威一手信源
- [Bitdefender Threat Debrief Top 10 Android Trojans: SMSSend.AYE Default SMS Request & Banker.YM Device Admin Dropper](https://www.bitdefender.com/en-gb/blog/businessinsights/bitdefender-threat-debrief-december-2023)
