---
title: "[APT] Stealth Mango与Tangelo借社交蜜罐诱装伪装通讯工具首屏骗取全套管理员与音视频权限案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "南亚与中东"
date: "2018-05"
hop: "Hop-85B"
ui_self_check: "军政目标在社交软件蜜罐私聊中被诱导点击第三方链接侧载伪装加密聊天与常用工具包，启动首屏连续点击批准设备管理员、相机、录音与定位权限。"
---

# [APT] Stealth Mango与Tangelo借社交蜜罐诱装伪装通讯工具首屏骗取全套管理员与音视频权限案

## 0. §四.4 界面诱骗一句话自检
> 军政目标在社交软件蜜罐私聊中被诱导点击第三方链接侧载伪装加密聊天与常用工具包，启动首屏连续点击批准设备管理员、相机、录音与定位权限。

## 1. 事件摘要与核心载体
Lookout披露Stealth Mango（Android）与Tangelo行动无需使用任何系统漏洞，完全依赖Facebook社交蜜罐账号诱导巴基斯坦、阿富汗、印度及阿联酋军政外交人员从钓鱼站侧载伪装聊天与系统工具应用，在启动首屏诱导授予设备管理员、短信、通话录音、摄像头抓拍与GPS定位等高危权限，累计窃取逾30GB政府公文、护照与闭门会议照片。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者运营虚假社交蜜罐账号私聊目标发送伪装私密聊天与实用工具下载链接 → 2. 目标手动开启未知来源侧载并启动应用触发设备管理器与多项高危运行时权限框 → 3. 用户批准相机、麦克风、短信、通讯录及精确定位权限后应用隐藏后台持久运行 → 4. 静默监听通话环境录音并搜刮设备内涉密公文、护照扫描件与军政闭门会议照片外传

## 3. 权威披露原话与界面诱骗信号
> As was the case with previous actors we've reported on, the actor behind Stealth Mango has stolen a significant amount of sensitive data from compromised devices without the need to resort to exploits of any kind.

## 4. 3B Agent 端侧防御与检测要点
针对政企终端结合SG + HSDR强制审计非商店侧载通讯工具一次性请求设备管理器、环境录音、相机与外部存储全量读取的高危索权簇。

## 5. 权威一手信源
- [Stealth Mango and Tangelo: Surveillanceware Stealing Data](https://www.lookout.com/threat-intelligence/article/stealth-mango)
