---
title: "[事件] CYFIRMA披露安卓金融木马安装首屏立即强求默认短信处理程序角色并联动无障碍与常驻前台服务防卸载案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Android移动金融受攻击面"
date: "2026-03"
hop: "Hop-107A"
ui_self_check: "受害者刚装完伪装金融或便民服务的侧载APK点开第一屏，应用立刻弹出系统“将此应用设为默认短信应用”确认框，紧接着诱导开启无障碍服务并挂起无法划掉的常驻通知前台服务，每当用户进入系统设置想卸载时无障碍都会自动点返回将其弹开。"
---

# [事件] CYFIRMA披露安卓金融木马安装首屏立即强求默认短信处理程序角色并联动无障碍与常驻前台服务防卸载案

## 0. §四.4 界面诱骗一句话自检
> 受害者刚装完伪装金融或便民服务的侧载APK点开第一屏，应用立刻弹出系统“将此应用设为默认短信应用”确认框，紧接着诱导开启无障碍服务并挂起无法划掉的常驻通知前台服务，每当用户进入系统设置想卸载时无障碍都会自动点返回将其弹开。

## 1. 事件摘要与核心载体
CYFIRMA在2026年3月周度威胁情报报告中拆解了一起典型的“默认短信独占 + 无障碍防卸载 + 多重唤醒持久化”复合型Android金融窃密行动：恶意APK一旦在受害者设备完成安装启动，第一动作便直接请求将自身注册为系统的**默认短信处理程序（Default SMS Handler）**——只要用户在弹窗中误点同意，木马即合法接管全机短信收发与OTP验证码截取特权；紧接着应用进一步诱导开启**无障碍服务（Accessibility Service）**用于实时窥探屏幕活动、捕获按键输入并主动干扰拦截用户在设置界面发起的任何卸载尝试，最后通过注册开机广播（`BOOT_COMPLETED`）、系统定时任务（Alarms & Background Jobs）与常驻前台服务实现跨重启长期驻留。

## 2. 端侧交互行为链（4 阶段）
1. 通过社工钓鱼链接诱导用户下载安装伪装便民或金融工具的APK，首次打开立即触发默认短信角色（`ROLE_SMS`）切换弹窗 → 2. 用户点击同意后，木马独占接管系统入站短信接收、外发短信与银行一次性密码（OTP）静默截流权 → 3. 弹出二阶段引导界面诱导开启无障碍服务，实时记录屏幕输入并在监测到用户进入应用详情页点击“卸载/停用”时自动模拟返回阻断移除 → 4. 组合注册开机广播、精准后台调度任务与持久前台服务确保全天候在线回传凭据

## 3. 权威披露原话与界面诱骗信号
> CYFIRMA 2026年3月威胁情报周报指出，该Android恶意应用在安装后立即请求设为默认短信处理程序以全面控制短信收发与拦截OTP，并进一步滥用无障碍服务监控屏幕输入、自动化操控及阻碍用户卸载，配合开机广播与前台服务持久驻留。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层建立“反卸载自卫熔断机制”：当监测到持有`ROLE_SMS`与`BIND_ACCESSIBILITY_SERVICE`的第三方应用在用户处于`com.android.settings`应用卸载/权限管理页面期间连续注入`GLOBAL_ACTION_BACK`或`GLOBAL_ACTION_HOME`事件时，立即由系统安全服务强制挂起其无障碍绑定并弹出直达卸载框。

## 5. 权威一手信源
- [CYFIRMA Weekly Intelligence Report (March 2026): Android Malware Immediately Requesting Default SMS Handler & Abusing Accessibility to Hinder Removal](https://www.cyfirma.com/news/weekly-intelligence-report-05-march-2026/)
