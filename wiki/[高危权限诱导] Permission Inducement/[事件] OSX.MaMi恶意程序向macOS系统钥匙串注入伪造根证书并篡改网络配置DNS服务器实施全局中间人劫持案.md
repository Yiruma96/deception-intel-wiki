---
title: "[事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-01"
hop: "Hop-91B"
ui_self_check: "受害者Mac运行伪装程序并完成提权授权后，系统偏好设置网络面板中的默认DNS地址被静默替换为82.163.143.135等恶意节点，且钥匙串访问的系统根证书列表中多出一枚未知受信任CA证书。"
---

# [事件] OSX.MaMi恶意程序向macOS系统钥匙串注入伪造根证书并篡改网络配置DNS服务器实施全局中间人劫持案

## 0. §四.4 界面诱骗一句话自检
> 受害者Mac运行伪装程序并完成提权授权后，系统偏好设置网络面板中的默认DNS地址被静默替换为82.163.143.135等恶意节点，且钥匙串访问的系统根证书列表中多出一枚未知受信任CA证书。

## 1. 事件摘要与核心载体
Objective-See（Patrick Wardle）剖析macOS端DNS与证书双劫持木马OSX/MaMi：恶意程序在受害终端执行并获取系统配置修改权限后，一方面向macOS“系统钥匙串（System Keychain）”静默添加一枚自签名受信任根证书颁发机构（Root CA），另一方面直接改写/Library/Preferences/SystemConfiguration/preferences.plist将本机DNS服务器锁定为攻击者控制的82.163.143.135与82.163.142.137，并内置屏幕截图与模拟鼠标事件能力，实现无证书告警的HTTPS钓鱼重定向与解密。

## 2. 端侧交互行为链（4 阶段）
1. 诱导macOS终端用户下载运行未受安全软件识别的伪装可执行程序并获取管理级修改权限 → 2. 向macOS系统级钥匙串（System Keychain）导入受信任的攻击者自制Root CA根证书 → 3. 备份并直接覆写SystemConfiguration/preferences.plist将全局DNS指向黑客控制的解析节点 → 4. 将受害者访问主流站点的请求静默解析至高仿中间人服务器且浏览器因信任恶意根证书不弹任何HTTPS警告

## 3. 权威披露原话与界面诱骗信号
> OSX/MaMi installs a rogue root certificate authority into the macOS System keychain and modifies /Library/Preferences/SystemConfiguration/preferences.plist to hijack DNS servers to 82.163.143.135 and 82.163.142.137 alongside screenshot and mouse simulation capabilities.

## 4. 3B Agent 端侧防御与检测要点
通过端侧HSDR实时监控非系统网络配置进程直接覆写SystemConfiguration/preferences.plist修改DNS列表以及向System.keychain新增未知Root CA证书的联动劫持链。

## 5. 权威一手信源
- [Analyzing a New macOS DNS Hijacker and Root CA Installer: OSX/MaMi - Objective-See](https://objective-see.org/blog/blog_0x26.html)
- [Check Point macOS Malware Encyclopedia: OSX/MaMi DNS & Root Certificate MiTM](https://macos.checkpoint.com/families/Mami/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_MaMi_RootCADNS_5586be30]] — 真实 Objective-See `MaMi.zip` 实测二进制（`5586be30d505`，191 KB），无签名 Mach-O 链接 `CoreGraphics`/`ApplicationServices`，通过操控 `System Preferences`、清除隔离属性向 `Keychains/System.keychain` 注入伪造根证书并篡改系统 DNS 实施全局中间人劫持与截屏。
