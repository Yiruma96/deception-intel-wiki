---
title: "[事件] MaliBot伪装加密货币挖矿工具诱开无障碍并弹银行覆盖层窃密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-52A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "西班牙/意大利"
date: "2022-06"
ui_self_check: "受害者在伪装成加密货币挖矿与行情工具（Mining X / TheCryptoApp）的界面及随后弹出的网银与谷歌登录浮层中，被权限开启通知及屏蔽返回键的强制登录页诱导，授予无障碍权限并输入银行凭证与账户密码。"
tags:
  - "Hop-52A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] MaliBot伪装加密货币挖矿工具诱开无障碍并弹银行覆盖层窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成加密货币挖矿与行情工具（Mining X / TheCryptoApp）的界面及随后弹出的网银与谷歌登录浮层中，被权限开启通知及屏蔽返回键的强制登录页诱导，授予无障碍权限并输入银行凭证与账户密码。

## 1. 事件摘要与核心载体
F5 Labs 披露针对西班牙与意大利网银用户的 MaliBot 木马：利用钓鱼站散播伪装成 Mining X 与百万下载量行情软件的 APK，诱导授予无障碍与默认桌面启动器权限，随后覆盖禁用返回键的网银及 Google 钓鱼页窃取凭证与钱包助记词。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼短信与扫码网页识别安卓 UA 定向下发伪装 Mining X 的恶意 APK → 2. 推送常驻通知跳转系统设置诱导开启无障碍与默认启动器权限 → 3. 监听网银或 Google 应用启动并覆盖禁用返回键的全屏 HTML 登录 WebView → 4. 截取账密并自动点击翻页抓取加密钱包助记词与双因素验证码。

## 3. 权威披露原话与界面诱骗信号
> When the victim opens a Google app from the list below, MaliBot opens a WebView to a Google sign-in page. The victim is forced to sign in, as they cannot use the back button to exit the WebView.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 识别禁用返回键的强制重登录 WebView 浮层与非桌面应用申请默认 Launcher 行为；3B Agent 捕获金融应用启动瞬间被异源 WebView 劫持栈顶的异常序列。

## 5. 权威一手信源
- [F5 Labs: Investigates MaliBot Banking Trojan](https://www.f5.com/labs/articles/f5-labs-investigates-malibot)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] MaliBot_AmazonPixelLauncher_3eb7efa7]] — Pool-02 实测 **MaliBot** 银行/MFA 窃密样本（`Amazon App`），外层沿用卡车停车游戏 Application 存根解密 819 KB 加密载荷，不仅盗用“Android 无障碍问题扫描服务”话术诱权，还罕见夹带 `Launcher3` 资源并将 `PixelLauncher` 声明为 `HOME` 桌面接管入口。
