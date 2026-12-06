---
title: "[事件] Mirax仿冒意大利税务局官网强制更新IO政务应用诱导无障碍并由云端实时绑定钓鱼覆盖层案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "意大利与中东非"
date: "2026-11"
hop: "Hop-98A"
ui_self_check: "用户访问高仿意大利税务局网站被弹窗催促下载“IO政务App紧急更新”，或从Google Play安装低分流媒体应用拉起Tiktok 18+二阶段包并开启无障碍后，本地APK静态代码里空无一物，所有银行覆盖层均由C2在运行时动态下发绑定。"
---

# [事件] Mirax仿冒意大利税务局官网强制更新IO政务应用诱导无障碍并由云端实时绑定钓鱼覆盖层案

## 0. §四.4 界面诱骗一句话自检
> 用户访问高仿意大利税务局网站被弹窗催促下载“IO政务App紧急更新”，或从Google Play安装低分流媒体应用拉起Tiktok 18+二阶段包并开启无障碍后，本地APK静态代码里空无一物，所有银行覆盖层均由C2在运行时动态下发绑定。

## 1. 事件摘要与核心载体
Group-IB与欧洲安全团队于2026年11月相继披露造成数百万美元跨境洗钱损失的服务端驱动型安卓接管木马Mirax：攻击者一方面在Google Play上架简陋视频流媒体应用静默投递名为`Tiktok 18+`的二阶段加载器（主攻META中东非20余家银行），另一方面在意大利伪造国家税务局（Agenzia delle Entrate）官网诱导市民侧载国民级政务应用`IO`的“紧急安全更新”；受害者开启AccessibilityService后，安全人员即使静态逆向APK也看不到任何固定目标列表或钓鱼网页——Mirax将全部HTML钓鱼模板与目标包映射置于云端，由C2实时下发`addHtmlInjectionConfig`与`requestPermission`指令按需动态挂载覆盖层、捕获锁屏PIN并在本机正版网银内完成异地盗转。

## 2. 端侧交互行为链（4 阶段）
1. 双轨诱骗分发：借Google Play低信誉流媒体应用暗投`Tiktok 18+`加载器，或克隆意大利税务局官网催促侧载假冒`IO`政务更新包 → 2. 安装后强索核心支点AccessibilityService无障碍服务，并支持由远端`requestPermission`指令随时按需触发附加系统权限弹窗 → 3. 本地安装包保持极简空壳以规避静态特征审计，连接C2后由服务端动态推送`addHtmlInjectionConfig`实时绑定目标银行包名与HTML模板 → 4. 实时监控并远程操控屏幕、截获锁屏图案与短信OTP，直接驱动受害者手机内的合法银行客户端发起跨境骡子账户转账

## 3. 权威披露原话与界面诱骗信号
> Group-IB与意大利威胁通告揭示，Mirax同时利用Google Play流媒体诱饵与高仿意大利税务局IO政务紧急更新页诱导开启无障碍权限，并将钓鱼模板及目标银行映射完全交由服务端通过addHtmlInjectionConfig动态下发绑定，从而规避静态分析实现跨区快速转向。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger阻断冒充国家级税务政务门户（如Agenzia delle Entrate）直接分发APK更新的异常行为，并由HSDR针对持有无障碍服务的空壳应用在运行时接收WebSocket/HTTP下发HTML模板并立即拉起覆盖层的动态注入链实施行为拦截。

## 5. 权威一手信源
- [From Streaming to Stealing: Mirax Server-Side Android Device Takeover (addHtmlInjectionConfig) - Group-IB](https://www.group-ib.com/blog/mirax-android-device-takeover-rat/)
- [Mirax: Fake Agenzia delle Entrate & IO Government App Update Stealing Banking Credentials - IsacChain](https://www.isacchain.com/blog/mirax-the-fake-io-app-stealing-banking-credentials-and-taking-over-your-smartphone/)
