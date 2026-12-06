---
title: "[事件] FakeSpy全球邮政钓鱼波次克隆美英日邮政图标首屏诱导切换默认短信并用真官网掩护案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与日韩"
date: "2020-07"
hop: "Hop-85B"
ui_self_check: "受害者点击包裹未送达短信安装克隆USPS或皇家邮政图标的应用，首次打开连续批准更改默认短信应用与忽略电池优化弹窗后看到真实邮政官网页面。"
---

# [事件] FakeSpy全球邮政钓鱼波次克隆美英日邮政图标首屏诱导切换默认短信并用真官网掩护案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击包裹未送达短信安装克隆USPS或皇家邮政图标的应用，首次打开连续批准更改默认短信应用与忽略电池优化弹窗后看到真实邮政官网页面。

## 1. 事件摘要与核心载体
FakeSpy信息窃密木马在欧美与东亚大规模像素级仿冒美国邮政USPS、英国皇家邮政Royal Mail及日本邮政客户端，用户侧载启动后首屏连续弹出系统“Change SMS app?（ROLE_SMS）”与忽略电池优化两个授权框，用户确认后前台WebView立即加载真实官方邮政网站消除怀疑，后台动态解密DEX窃取全部短信与通讯录并蠕虫扩散。

## 2. 端侧交互行为链（4 阶段）
1. 群发包裹派送异常短信引导访问仿冒邮政门户下载克隆官方图标的安卓应用包 → 2. 首次启动首屏连续弹出系统更改默认短信应用（ROLE_SMS）与忽略电池优化弹窗 → 3. 获权后前台内置WebView直接渲染各国邮政局真实官方网站页面维持正常查询假象 → 4. 后台加载加密原生库全面接管收发短信窃取金融验证码并向通讯录联系人自动群发钓鱼短信

## 3. 权威披露原话与界面诱骗信号
> FakeSpy is an information stealer that exfiltrates and sends SMS messages, steals financial and application data, and once installed on an Android device requests permissions so that it may control SMS messages and steal sensitive data.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger识别WebView套壳真官网掩护页，结合SG + HSDR拦截快递查询类侧载应用首次启动即索取ROLE_SMS默认短信接管权。

## 5. 权威一手信源
- [世界中の郵便サービスアプリを偽装するFakeSpy](https://www.cybereason.co.jp/blog/security_information_explanation/cyberattack/5039/)
- [FakeSpy Software S0509 Technical Profile](https://attack.mitre.org/software/S0509/)
