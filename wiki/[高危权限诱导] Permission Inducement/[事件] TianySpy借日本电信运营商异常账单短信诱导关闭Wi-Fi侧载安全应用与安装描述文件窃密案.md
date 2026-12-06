---
title: "[事件] TianySpy借日本电信运营商异常账单短信诱导关闭Wi-Fi侧载安全应用与安装描述文件窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本"
date: "2022-01"
hop: "Hop-87A"
ui_self_check: "受害者收到冒充日本大型通信运营商的账户异常短信打开伪造网站，按页面图文提示手动关闭手机Wi-Fi切换移动网络安装伪装安全软件或苹果配置描述文件后运营商账密被盗。"
---

# [事件] TianySpy借日本电信运营商异常账单短信诱导关闭Wi-Fi侧载安全应用与安装描述文件窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者收到冒充日本大型通信运营商的账户异常短信打开伪造网站，按页面图文提示手动关闭手机Wi-Fi切换移动网络安装伪装安全软件或苹果配置描述文件后运营商账密被盗。

## 1. 事件摘要与核心载体
趋势科技与日本JC3披露TianySpy跨平台电信钓鱼活动：攻击者群发“您的运营商账户存在异常消费需确认”日文短信，落地页在Android端诱导用户关闭Wi-Fi设置侧载伪装运营商安全防护的应用包，在iOS端诱导批准安装恶意配置描述文件，随后通过内置WebView伪造运营商账单查询页窃取通信门户登录凭据与读取Wi-Fi配置。

## 2. 端侧交互行为链（4 阶段）
1. 群发冒充日本主流电信运营商客服中心的账户盗用预警与账单未缴日文钓鱼短信 → 2. 落地页分步提示用户先关闭手机Wi-Fi连接并诱导Android侧载安全应用或iOS安装描述文件 → 3. 应用启动后索取读取Wi-Fi网络状态与设备权限并在桌面生成运营商账单查询入口 → 4. 通过受控WebView渲染高仿电信运营商账单核验登录框窃取客户ID密码与支付凭据

## 3. 权威披露原话与界面诱骗信号
> TianySpy uses smishing disguised as messages from a telecommunication company, inducing both Android and iPhone users to disable Wi-Fi settings, install fake security apps or configuration profiles, and falsify the carrier usage statement via WebView.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger拦截强制要求用户关闭Wi-Fi切蜂窝网的仿冒运营商安全更新页，结合SG + HSDR阻断外部侧载包与未签名描述文件劫持运营商登录入口。

## 5. 权威一手信源
- [TianySpy Malware Uses Smishing Disguised as Message From Telco](https://www.trendmicro.com/en/research/22/a/tianyspy-malware-uses-smishing-disguised-as-message-from-telco.html)
- [通信事業者を装ったSMSから感染を広めるモバイルマルウェアTianySpyを確認](https://www.trendmicro.com/ja_jp/research/21/k/tianyspy-via-SMS.html)
