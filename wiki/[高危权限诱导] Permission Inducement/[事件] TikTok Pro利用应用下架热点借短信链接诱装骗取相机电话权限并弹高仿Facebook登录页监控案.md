---
title: "[事件] TikTok Pro利用应用下架热点借短信链接诱装骗取相机电话权限并弹高仿Facebook登录页监控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美与全球"
date: "2020-09"
hop: "Hop-94A"
ui_self_check: "受害者收到“点击短链下载不受下架影响的TikTok Pro最新版”短信或WhatsApp消息，侧载启动按提示批准相机、电话与短信权限后，弹出虚假Facebook登录框窃号并隐藏图标全面监控。"
---

# [事件] TikTok Pro利用应用下架热点借短信链接诱装骗取相机电话权限并弹高仿Facebook登录页监控案

## 0. §四.4 界面诱骗一句话自检
> 受害者收到“点击短链下载不受下架影响的TikTok Pro最新版”短信或WhatsApp消息，侧载启动按提示批准相机、电话与短信权限后，弹出虚假Facebook登录框窃号并隐藏图标全面监控。

## 1. 事件摘要与核心载体
Zscaler威胁实验室剖析紧蹭热门短视频平台下架传闻传播的安卓间谍软件TikTok Pro（包名com.example.dat.a8andoserverx）：攻击者通过短信与WhatsApp群发短链接诱导担心无法继续刷视频的用户侧载所谓“TikTok Pro专业版”；启动后立即索取相机拍照、电话拨打、短信读写与存储等高危权限，随即弹出仿冒Facebook登录页面骗取社交凭据，并隐藏自身桌面图标在后台执行拍照、屏幕截图、发短信及开启指定应用等远控操作。

## 2. 端侧交互行为链（4 阶段）
1. 借热门应用禁令舆情通过短信与WhatsApp散布短链诱导下载所谓免下架版TikTok Pro → 2. 安装启动时以短视频拍摄互动功能为掩护诱导用户批准相机、电话、定位与短信全部权限 → 3. 紧接着弹出伪造Facebook账号关联登录页面窃取用户社交平台用户名与密码 → 4. 抹除启动器图标潜伏后台并监听开机广播，接收远端指令静默抓拍照片、截屏及收发短信

## 3. 权威披露原话与界面诱骗信号
> Zscaler技术分析披露，伪装成TikTok Pro的间谍软件利用应用禁令新闻经短信链接引流侧载，诱导用户授予相机与电话短信等广泛权限并弹出假Facebook登录页窃取凭据。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别利用热门App封禁/地区限制话术引导短链侧载的钓鱼页，并由SG拦截冒用知名短视频品牌却包名为测试模板（com.example.*）的伪装安装包。

## 5. 权威一手信源
- [Detailed Analysis of TikTok Pro Android Spyware & Fake Facebook Login Lure - Zscaler](https://www.zscaler.com/tw/blogs/security-research/tiktok-spyware)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_FantasyHub_TikTok18_Homoglyph_SessionDropper_202602_2a5f808f|Android 2026-02 FantasyHub 西里尔同形字 ТikТоk18.（9 权限零无障碍 PackageInstaller Session 投放器实样）]]（`2a5f808f3053`，`Android`，永久落盘验证）
