---
title: "[事件] Asacub银行木马借彩信与语音留言短信诱装后每数秒重弹默认短信与无障碍及管理员三连弹窗案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与东欧及北美"
date: "2018-08"
hop: "Hop-87B"
ui_self_check: "受害者点击未读彩信或语音留言短信链接侧载应用后，若点击取消则每隔几秒死循环重弹设为默认短信应用、激活设备管理器与开启无障碍服务三道系统弹窗，确认后图标立即消失。"
---

# [事件] Asacub银行木马借彩信与语音留言短信诱装后每数秒重弹默认短信与无障碍及管理员三连弹窗案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击未读彩信或语音留言短信链接侧载应用后，若点击取消则每隔几秒死循环重弹设为默认短信应用、激活设备管理器与开启无障碍服务三道系统弹窗，确认后图标立即消失。

## 1. 事件摘要与核心载体
卡巴斯基披露跃升为头号移动银行威胁之一的Asacub演进手法：攻击者发送“您收到一张新彩信照片/语音留言”短链诱导侧载安装，启动后若用户拒绝授权，木马每隔数秒死循环重弹系统“设为默认短信应用（ROLE_SMS）”、“激活设备管理器（BIND_DEVICE_ADMIN）”与“无障碍服务”请求直至全部获批，随后隐藏桌面图标实施网银覆盖与短信代发盗转。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪装亲友彩信照片或运营商语音留言的钓鱼短信诱导点击链接侧载安装包 → 2. 启动后以数秒级死循环重弹系统设为默认短信应用、设备管理器与无障碍授权框 → 3. 逼迫用户逐一点击允许后立即隐藏应用桌面图标并回传SIM卡与机型画像 → 4. 接管全部双因素认证短信、执行USSD余额查询并在目标打开手机银行时叠加钓鱼窗口

## 3. 权威披露原话与界面诱骗信号
> After receiving the rights, Asacub sets itself as the default SMS app and disappears from the device screen; if the user ignores or rejects the request, the window reopens every few seconds alongside Device Administrator and AccessibilityService requests.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR对短时间内连续跨类拉起ROLE_SMS、BIND_DEVICE_ADMIN与AccessibilityService三项最高危系统弹窗且拒绝即重弹的死循环逼迫行为实施自动熔断。

## 5. 权威一手信源
- [The rise of mobile banker Asacub: Default SMS and Admin Inducement](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Asacub_FullFlowOCREvadeHomoglyph_df61a75b|[sample] Android_Asacub_FullFlowOCREvadeHomoglyph_df61a75b（Asacub全链路西里尔/拉丁同形字抗OCR样本：Пoсланиe/Cистемный прoцесс+9.7秒故障循环）]]（`sha256:df61a75b7cfa` · 本地APK与审计目录已落盘）
