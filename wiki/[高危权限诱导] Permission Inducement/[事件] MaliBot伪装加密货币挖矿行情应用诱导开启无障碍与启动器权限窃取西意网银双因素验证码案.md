---
title: "[事件] MaliBot伪装加密货币挖矿行情应用诱导开启无障碍与启动器权限窃取西意网银双因素验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "西班牙与意大利"
date: "2022-06"
hop: "Hop-83B"
ui_self_check: "受害者在运行伪装加密货币行情挖矿应用与社保网银工具的首屏及通知栏界面时，被开启辅助服务与默认桌面权限以实时同步算力收益及安全校验的持续通知跳转话术诱导，授予了无障碍服务、桌面启动器与屏幕截取权限。"
---

# [事件] MaliBot伪装加密货币挖矿行情应用诱导开启无障碍与启动器权限窃取西意网银双因素验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装加密货币行情挖矿应用与社保网银工具的首屏及通知栏界面时，被开启辅助服务与默认桌面权限以实时同步算力收益及安全校验的持续通知跳转话术诱导，授予了无障碍服务、桌面启动器与屏幕截取权限。

## 1. 事件摘要与核心载体
银行木马MaliBot伪装加密行情挖矿应用与网银工具，持续弹窗诱导开启无障碍与启动器权限，利用不可退出的网页覆盖层窃取双因素验证码与西意网银凭据。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒加密挖矿行情网站与钓鱼短信诱导下载伪装挖矿行情的安卓应用 → 2. 注册受控端后利用通知服务反复拉起设置页诱导开启无障碍与启动器权限 → 3. 监听目标金融与谷歌应用启动事件并弹出禁用返回键的网页登录覆盖层 → 4. 借助无障碍接口自动点击读取加密钱包助记词、双因素验证码与网银凭据

## 3. 权威披露原话与界面诱骗信号
> Once loaded, MaliBot contacts the C2 server to register the infected device, then asks the victim to grant accessibility and launcher permissions.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应审计非桌面类应用请求启动器与无障碍权限的越权行为，拦截锁定返回键的全屏网页登录覆盖层。

## 5. 权威一手信源
- [F5 Labs Investigates MaliBot - F5 Labs](https://www.f5.com/labs/articles/f5-labs-investigates-malibot)
