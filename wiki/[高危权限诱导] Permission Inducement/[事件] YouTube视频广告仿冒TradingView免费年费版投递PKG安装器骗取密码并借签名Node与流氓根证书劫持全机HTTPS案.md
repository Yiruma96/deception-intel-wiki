---
title: "[事件] YouTube视频广告仿冒TradingView免费年费版投递PKG安装器骗取密码并借签名Node与流氓根证书劫持全机HTTPS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（付费YouTube视频内嵌广告）"
date: "2026-08"
hop: "Hop-101B"
ui_self_check: "Mac用户点击YouTube视频中“免费领取1年TradingView桌面版会员”广告下载运行原生PKG安装器并按Installer.app系统框输入一次开机密码后，密码被明文落盘且钥匙串被植入流氓根证书与本地代理劫持全机所有HTTPS流量。"
---

# [事件] YouTube视频广告仿冒TradingView免费年费版投递PKG安装器骗取密码并借签名Node与流氓根证书劫持全机HTTPS案

## 0. §四.4 界面诱骗一句话自检
> Mac用户点击YouTube视频中“免费领取1年TradingView桌面版会员”广告下载运行原生PKG安装器并按Installer.app系统框输入一次开机密码后，密码被明文落盘且钥匙串被植入流氓根证书与本地代理劫持全机所有HTTPS流量。

## 1. 事件摘要与核心载体
SafeDep安全团队取证披露一起无需任何终端粘贴技巧即可彻底攻陷macOS工作站的恶意广告攻击链：受害者点击YouTube付费视频内嵌广告『FREE 1 Year TradingView Subscription Claim Now for Installing Desktop App』跳转仿冒站下载macOS原生`.pkg`安装器；用户在高信任度的系统原生`Installer.app`管理员提权弹窗中输入一次密码后，安装脚本即将sudo明文密码缓存至`/Users/Shared/.passwd`获得持久静默root特权，向系统钥匙串（System Keychain）注入受信任的流氓Root CA证书并开启`127.0.0.1:49313`本地代理解密全机HTTPS会话，同时利用合法苹果签名`Node.js`二进制配合`NODE_OPTIONS=--require`加载V8字节码缓存（无明文JS落盘）彻底绕过Gatekeeper、公证与静态查杀，且强杀进程或禁用LaunchAgent均会触发自动重挂载。

## 2. 端侧交互行为链（4 阶段）
1. 在YouTube投放高仿“免费领取1年TradingView会员”视频贴片广告诱导Mac目标访问品牌克隆页下载原生`.pkg`安装器 → 2. 借助macOS系统原生`Installer.app`管理员安装密码框的高信任度骗取用户输入一次开机密码并明文写入`/Users/Shared/.passwd` → 3. 利用root权限向System Keychain静默注入自签流氓根证书并将系统代理指向`127.0.0.1:49313`解密劫持全机HTTPS流量 → 4. 借合法签名`Node.js`通过`NODE_OPTIONS=--require`运行V8字节码缓存载荷窃取浏览器库、钱包扩展、钥匙串、按键与屏幕内容，并以5分钟轮询守护防清除

## 3. 权威披露原话与界面诱骗信号
> SafeDep取证报告指出，攻击者仅凭YouTube付费视频广告与伪装TradingView的原生PKG安装器，便利用Installer.app管理员提示框将明文密码缓存至/Users/Shared/.passwd，结合合法签名Node.js的NODE_OPTIONS加载V8字节码绕过Gatekeeper与公证，并植入流氓根证书实施全机TLS中间人劫持。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR + SG层严密拦截PKG安装脚本向`/Users/Shared/`写入隐藏密码文件、调用`security add-trusted-cert`向System Keychain静默注入未知Root CA并配置本地环回代理，以及合法`node`二进制携带`NODE_OPTIONS=--require`执行非标准路径V8字节码缓存。

## 5. 权威一手信源
- [From YouTube Ad to Root: How a Fake TradingView PKG Installer Delivers a macOS Stealer & Rogue Root CA - SafeDep](https://safedep.io/blog/youtube-ad-fake-tradingview-macos-stealer)
