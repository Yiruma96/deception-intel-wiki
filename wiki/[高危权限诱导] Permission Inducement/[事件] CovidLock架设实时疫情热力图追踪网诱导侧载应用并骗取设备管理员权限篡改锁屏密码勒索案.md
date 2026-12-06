---
title: "[事件] CovidLock架设实时疫情热力图追踪网诱导侧载应用并骗取设备管理员权限篡改锁屏密码勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-03"
hop: "Hop-93A"
ui_self_check: "公众访问号称提供实时新冠疫情统计与热力图的网站下载专用追踪App，启动后按系统弹窗批准激活设备管理员权限，手机屏幕瞬间被强制重设解锁密码锁死并弹出四十八小时比特币勒索信。"
---

# [事件] CovidLock架设实时疫情热力图追踪网诱导侧载应用并骗取设备管理员权限篡改锁屏密码勒索案

## 0. §四.4 界面诱骗一句话自检
> 公众访问号称提供实时新冠疫情统计与热力图的网站下载专用追踪App，启动后按系统弹窗批准激活设备管理员权限，手机屏幕瞬间被强制重设解锁密码锁死并弹出四十八小时比特币勒索信。

## 1. 事件摘要与核心载体
DomainTools安全研究团队披露借公共卫生恐慌实施界面诱骗的安卓锁屏勒索战役CovidLock：攻击者注册coronavirusapp.site网站展示逼真的全球疫情统计与热力图预览，诱导访客下载安装官方商店外的“COVID-19 Tracker”安卓客户端；应用启动时检查是否持有管理员身份并弹出激活设备管理器（BIND_DEVICE_ADMIN）请求框，一旦用户点击激活，木马立即调用resetPassword篡改无锁屏密码机型的解锁凭据锁死整机，从Pastebin拉取比特币地址勒索100美元并威胁清空相册与公开社交账号。

## 2. 端侧交互行为链（4 阶段）
1. 搭建展示实时疫情地图与感染统计的诱饵网站诱导恐慌用户侧载专属追踪APK → 2. 应用注册开机自启广播并在启动首屏检测权限，弹窗诱导用户点击激活设备管理员特权 → 3. 滥用DevicePolicyManager锁屏控制接口强行篡改或锁定设备屏幕访问密码 → 4. 置顶渲染动态拉取自Pastebin的比特币收款勒索信威胁48小时内不付款即擦除通讯录照片

## 3. 权威披露原话与界面诱骗信号
> DomainTools逆向报告显示，CovidLock以实时疫情热力图应用为诱饵引导侧载，启动时检查并请求设备管理员权限，获批后立即强制篡改解锁密码执行锁屏攻击并弹出限时48小时比特币勒索界面。

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR严禁非企业MDM类侧载应用（如资讯、地图查询工具）申请BIND_DEVICE_ADMIN中的resetPassword与force-lock策略声明，在激活弹窗前直接触发勒索高危阻断。

## 5. 权威一手信源
- [CovidLock: Mobile Coronavirus Tracking App Coughs Up Screen-Lock Ransomware - DomainTools](https://www.domaintools.com/blog/covidlock-mobile-coronavirus-tracking-app-coughs-up-ransomware)
- [CovidLock Update: Deeper Manifest & Device Admin Analysis - DomainTools](https://www.domaintools.com/blog/covidlock-update-coronavirus-ransomware)
