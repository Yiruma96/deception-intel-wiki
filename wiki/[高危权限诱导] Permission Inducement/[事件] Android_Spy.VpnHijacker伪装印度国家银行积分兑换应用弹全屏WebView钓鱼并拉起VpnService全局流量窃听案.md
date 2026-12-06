---
title: "[事件] Android_Spy.VpnHijacker伪装印度国家银行积分兑换应用弹全屏WebView钓鱼并拉起VpnService全局流量窃听案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2025-10"
hop: "Hop-101A"
ui_self_check: "受害者安装伪装银行积分兑换的APK后立即看到高仿SBI积分登录WebView输入账号密码与手机号，并在点击允许VPN网络连接请求弹窗后被木马建立全局隧道拦截整机所有应用的通信流量。"
---

# [事件] Android_Spy.VpnHijacker伪装印度国家银行积分兑换应用弹全屏WebView钓鱼并拉起VpnService全局流量窃听案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装银行积分兑换的APK后立即看到高仿SBI积分登录WebView输入账号密码与手机号，并在点击允许VPN网络连接请求弹窗后被木马建立全局隧道拦截整机所有应用的通信流量。

## 1. 事件摘要与核心载体
安全研究人员剖析兼具前台主动钓鱼与后台全流量窃听能力的双层木马`Android/Spy.VpnHijacker`：攻击者以兑换印度国家银行（SBI）奖励积分为诱饵诱导用户侧载APK；应用启动后首先校验真机环境（识别动态沙箱即保持休眠隐藏C2），确认真机后立即全屏加载像素级复刻的SBI Reward Points登录WebView骗取网银用户名、密码与手机号，同时在混淆线程中调用`VpnService`请求建立VPN连接——一旦用户点击系统弹窗放行，整机所有App的网络数据包均被路由进攻击者隧道实施设备级中间人监听。

## 2. 端侧交互行为链（4 阶段）
1. 以银行卡积分逾期清零兑换话术诱导受害者侧载伪装SBI积分客户端的混淆APK → 2. 执行反沙箱探测避开云端动态分析，在真机首屏立刻弹出高仿SBI Reward Points全屏WebView钓鱼页窃取网银凭据 → 3. 后台线程调用Android原生`VpnService`触发系统级VPN连接授权对话框诱导用户在业务核验语境下点击确定 → 4. 将整机全量应用外发网络流量劫持至恶意虚拟网卡隧道实施持续性设备级中间人窃听

## 3. 权威披露原话与界面诱骗信号
> 样本逆向分析显示，Android/Spy.VpnHijacker在弹出高仿SBI积分兑换WebView窃取网银凭据的同时，编程调用VpnService建立覆盖整机全部应用流量的中间人窃听隧道，并具备沙箱环境休眠逃逸机制。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger + SG阻断非官方签名的银行积分侧载应用内嵌网银登录WebView，并对金融积分工具异常申请`BIND_VPN_SERVICE`配置全局默认路由的行为实施HSDR实时熔断。

## 5. 权威一手信源
- [Deconstructing a Stealthy Android Trojan Android/Spy.VpnHijacker: Phishing WebView and VpnService Wiretap - Medium](https://medium.com/@sohankanna/deconstructing-a-stealthy-android-trojan-a-case-study-in-phishing-and-evasion-3b8a00ed18d3)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Veltrix_MparivahanNextGen_SDK35_VpnService_InMemoryDex_202612_6c7ef8fc|Android 2026-12 Veltrix 仿印度交通政务 Mparivahan NextGen（SDK 35 + 零无障碍 VpnService + 内存 DEX 加载实样）]]（`6c7ef8fcfa14`，`Android`，永久落盘验证）
