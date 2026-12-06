---
title: "[事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与韩国及欧洲"
date: "2024-02"
hop: "Hop-81B"
ui_self_check: "受害者在应用前置防骚扰说明窗与随后的系统设为默认短信应用模态框中，被开启反垃圾短信过滤保护的虚假话术诱导，点击确认将该木马设为系统默认短信应用。"
---

# [事件] MoqHao物流短信木马弹出虚假防垃圾短信提示诱导设为默认短信应用拦截验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在应用前置防骚扰说明窗与随后的系统设为默认短信应用模态框中，被开启反垃圾短信过滤保护的虚假话术诱导，点击确认将该木马设为系统默认短信应用。

## 1. 事件摘要与核心载体
McAfee披露RoamingMantis团伙借快递短信传播MoqHao木马，启动后先弹虚假防垃圾短信提示再诱骗设为默认短信应用，静默拦截银行验证短信。

## 2. 端侧交互行为链（4 阶段）
1. RoamingMantis团伙群发包裹派送异常钓鱼短信诱骗受害者下载采用特殊字符伪装Chrome名称的MoqHao安装包 → 2. 新变种在安装完成后免交互自动拉起并首先弹出多语言虚假提示框谎称需配置防垃圾短信拦截保护 → 3. 紧接着调用系统ROLE_SMS角色请求弹窗诱导受害者点击确认将恶意程序设为默认短信应用 → 4. 木马全面接管设备短信收发通道静默窃取银行双因素验证码并伪造运营商通知实施二次钓鱼

## 3. 权威披露原话与界面诱骗信号
> Additionally, they also use social engineering techniques to set malicious apps as the default SMS app. Before the settings window appears, they show a message telling you to set up the app to prevent spam, but this message is fake

## 4. 3B Agent 端侧防御与检测要点
拦截侧载应用借防垃圾短信名义诱导切换默认短信角色的欺骗弹窗，防范异常默认短信客户端静默吞没金融验证码。

## 5. 权威一手信源
- [MoqHao evolution: New variants start automatically right after installation | McAfee Blog](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-evolution-new-variants-start-automatically-right-after-installation/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_MoqHao_2026Apr_SagawaH_SDK36_ZeroA11ySMS_238eeea5|[sample] Android_MoqHao_2026Apr_SagawaH_SDK36_ZeroA11ySMS_238eeea5（2026-04-15 Android 16 SDK 36 日本佐川快递木马MoqHao Sagawa-H：18权限免无障碍短信劫持+单字段C=AR畸形证书）]]（`sha256:238eeea51b2d` · 本地实样已落盘）
