---
title: "[事件] NoReboot欺骗性持久化技术挂钩InCallService与SpringBoard劫持滑动关机界面伪造黑屏断电假象持续偷拍录音案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球高价值移动终端目标"
date: "2022-01"
hop: "Hop-103B"
ui_self_check: "受害者怀疑手机被植入间谍软件后按安全常识长按电源键拖动“滑动来关机”试图重启清除内存木马，亲眼看到旋转菊花关机动画、屏幕彻底变黑且按键毫无反应以为手机已断电，实则系统根本未关机，后台正保持联网静默开启摄像头与麦克风全程偷拍窃听。"
---

# [事件] NoReboot欺骗性持久化技术挂钩InCallService与SpringBoard劫持滑动关机界面伪造黑屏断电假象持续偷拍录音案

## 0. §四.4 界面诱骗一句话自检
> 受害者怀疑手机被植入间谍软件后按安全常识长按电源键拖动“滑动来关机”试图重启清除内存木马，亲眼看到旋转菊花关机动画、屏幕彻底变黑且按键毫无反应以为手机已断电，实则系统根本未关机，后台正保持联网静默开启摄像头与麦克风全程偷拍窃听。

## 1. 事件摘要与核心载体
ZecOps与Malwarebytes披露彻底颠覆“重启手机即可清除非持久化内存间谍软件”安全常识的纯界面欺骗持久化技术`NoReboot`：针对高价值目标通过重启设备排障的习惯，木马无需任何新型系统漏洞，直接向负责通话与关机信号分发的`InCallService`、负责主屏幕UI交互的`SpringBoard`以及管理底层触摸背光硬件的`BackBoardd`三大守护进程注入挂钩逻辑；当受害者手动触发关机滑块时，`InCallService`拦截真实关机信号转而通知`SpringBoard`播放逼真的关机旋转动画后退出停摆，并由`BackBoardd`强制关闭屏幕背光、屏蔽常规触控与触觉反馈（仅保留长按电源键触发同样伪造的“开机苹果Logo动画”），在令机主深信手机已彻底断电关机的完美视觉假象下保持网络在线并持续调用摄像头与麦克风窃密。

## 2. 端侧交互行为链（4 阶段）
1. 已获取设备驻留点的间谍载荷向`InCallService`、`SpringBoard`与`BackBoardd`三大系统交互进程挂载关机事件钩子 → 2. 受害者察觉异常或进入保密会议前手动长按电源键执行“滑动关机”动作试图物理切断监听与清除内存木马 → 3. `InCallService`劫持真实内核`shutdown`指令，协同`SpringBoard`与`BackBoardd`播放关机动画、熄灭屏幕背光并切断触摸响应营造“已彻底断电”假象 → 4. 手机在黑屏假死状态下维持蜂窝/Wi-Fi实时联网，后台静默激活麦克风与摄像头持续回传保密环境音视频（用户再次长按开机时甚至伪造Apple标志启动动画闭环欺骗）

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes与ZecOps研究披露，NoReboot技术通过挂钩InCallService、SpringBoard与BackBoardd劫持用户手动关机事件：屏幕熄灭且交互无响应使受害者深信手机已关机断电，实则设备保持实时联网并持续通过内置摄像头与麦克风实施监听。

## 4. 3B Agent 端侧防御与检测要点
在端侧可信执行环境（TEE/SEP）与硬件指示灯层建立不可由用户态守护进程伪造的物理断电/传感器状态校验，并在HSDR层监测`InCallService`关机信号发出后内核未进入`shutdown`流程反而维持网络套接字与音视频采集句柄存活的欺骗性假关机异常。

## 5. 权威一手信源
- [NoReboot Trojan Hijacks InCallService & SpringBoard Shutdown UI to Spy via Camera and Mic When Device Appears Off - Malwarebytes](https://www.malwarebytes.com/blog/news/2022/01/new-iphone-malware-spies-via-camera-when-device-appears-off)
