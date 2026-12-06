---
title: "[事件] 商业犯罪组织ELVIA INFOTECH租售Android_SmsSpy寄生合法云平台渲染网银钓鱼页并诱导短信权限秒转存款案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2024-03"
hop: "Hop-105A"
ui_self_check: "受害者点击账单或银行提醒链接安装应用并批准短信读取权限后，应用内打开托管在知名合法云平台域名下的高可信网银登录页（甚至在黑产租期届满时还会弹出提示买方续费的通知页），输入的网银凭据与手机收到的OTP被同步窃取洗空存款。"
---

# [事件] 商业犯罪组织ELVIA INFOTECH租售Android_SmsSpy寄生合法云平台渲染网银钓鱼页并诱导短信权限秒转存款案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击账单或银行提醒链接安装应用并批准短信读取权限后，应用内打开托管在知名合法云平台域名下的高可信网银登录页（甚至在黑产租期届满时还会弹出提示买方续费的通知页），输入的网银凭据与手机收到的OTP被同步窃取洗空存款。

## 1. 事件摘要与核心载体
McAfee移动安全团队揭露在Telegram群组公开按期订阅售卖Android钓鱼窃密套件（检出名`Android/SmsSpy`）的职业网络犯罪团伙`ELVIA INFOTECH`：为解决自建钓鱼域名极易被浏览器Safe Browsing与运营商拦截的痛点，该MaaS套件专门滥用受信任的合法云托管平台部署前端银行凭据采集页，使页面URL与SSL证书显得安全可信；受害者被诱导侧载APK并批准核心**短信读取权限（`READ_SMS`/`RECEIVE_SMS`）**后，前端高仿网银页搜刮账户密码与交易资料，后台同步劫持银行下发的OTP短信完成即时盗转（有趣的是当黑产租户订阅到期未续费时，恶意应用链接会自动重定向至写明要求购买者付费恢复木马使用权的催缴通知页，暴露出完整的商业SaaS化架构）。

## 2. 端侧交互行为链（4 阶段）
1. 犯罪分子从ELVIA INFOTECH按月租用定制版`Android/SmsSpy`安装包，通过短信与社媒向储户批量分发 → 2. 诱导受害者安装启动并率先在系统弹窗中点击允许授予短信读取与接收权限 → 3. 应用内加载寄生于合法云托管平台的高仿真网银校验表单，借正规平台信誉降低用户戒心骗取网银账号密码 → 4. 实时拦截并外传银行随后发送的OTP双因素短信（即便开启OTP保护仍被瞬间突破转空资金）

## 3. 权威披露原话与界面诱骗信号
> McAfee Labs披露，职业犯罪组织ELVIA INFOTECH以MaaS订阅模式兜售Android/SmsSpy木马：一边寄生合法云托管平台部署网银钓鱼页规避拦截并骗取信任，一边诱导授予短信权限同步窃取OTP验证码以转空开启双因素保护的银行账户。

## 4. 3B Agent 端侧防御与检测要点
在端侧page-tagger层摒弃单纯基于顶级域名白名单的放行逻辑，对任何混合APK WebView加载外部免费云托管子域名且页面包含银行卡号/网银口令输入框、宿主应用同时持有`RECEIVE_SMS`权限的组合直接实施动态阻断。

## 5. 权威一手信源
- [Android Phishing Scam Using ELVIA INFOTECH Malware-as-a-Service (Android/SmsSpy) on Legitimate Cloud Platforms - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-phishing-scam-using-malware-as-a-service-on-the-rise-in-india/)
