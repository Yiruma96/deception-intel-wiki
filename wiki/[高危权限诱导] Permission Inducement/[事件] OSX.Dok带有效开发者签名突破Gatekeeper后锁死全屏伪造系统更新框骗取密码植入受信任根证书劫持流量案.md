---
title: "[事件] OSX.Dok带有效开发者签名突破Gatekeeper后锁死全屏伪造系统更新框骗取密码植入受信任根证书劫持流量案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2017-05"
hop: "Hop-91B"
ui_self_check: "Mac用户双击税务邮件附件Dokument应用弹出“文件损坏无法打开”假报错后，屏幕顶层被不可关闭的“OS X系统安全更新”窗口彻底挡住，输入管理员密码后系统钥匙串被静默注入恶意根证书并劫持全部HTTPS流量。"
---

# [事件] OSX.Dok带有效开发者签名突破Gatekeeper后锁死全屏伪造系统更新框骗取密码植入受信任根证书劫持流量案

## 0. §四.4 界面诱骗一句话自检
> Mac用户双击税务邮件附件Dokument应用弹出“文件损坏无法打开”假报错后，屏幕顶层被不可关闭的“OS X系统安全更新”窗口彻底挡住，输入管理员密码后系统钥匙串被静默注入恶意根证书并劫持全部HTTPS流量。

## 1. 事件摘要与核心载体
Check Point与Intego披露首款大规模针对macOS全版本实施全局HTTPS中间人劫持的签名木马OSX/Dok：钓鱼邮件投递持有有效Apple开发者签名（绕过Gatekeeper）且顶着旧版预览图标的Dokument.zip；用户双击后先弹假文件损坏提示并将自身驻留至/Users/Shared/，随即拉起置顶全屏遮挡一切操作的虚假“OS X软件更新”授权框逼迫用户输入管理员密码，获权后向System钥匙串注入受信任Root CA根证书并篡改系统自动代理配置（PAC）解密窃听全部网银HTTPS通信。

## 2. 端侧交互行为链（4 阶段）
1. 税务主题钓鱼邮件投递携带有效Apple开发者证书签名的伪装预览文档应用包绕过Gatekeeper → 2. 双击弹出虚假文件损坏报错消除戒心同时拷贝AppStore.app副本潜伏进共享目录并设登录自启 → 3. 弹出遮挡全部桌面窗口且无法退出的高仿系统更新提权对话框逼迫用户输入Mac管理员密码 → 4. 利用管理员特权向系统钥匙串写入受信任恶意根证书并配置全局代理服务器解密劫持所有HTTPS流量

## 3. 权威披露原话与界面诱骗信号
> Bundled in Dokument.zip with a valid developer signature to get past Gatekeeper, OSX/Dok displays a fake damaged-file error before blocking the screen with a fake OS X update prompt to obtain the admin password, installing a trusted root certificate and system proxy to intercept all HTTPS traffic.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger拦截伪装文档图标的签名App在后台弹出置顶全屏密码窗，并对调用security add-trusted-cert注入系统根证书及networksetup篡改全局PAC代理的操作强制二次告警。

## 5. 权威一手信源
- [OSX/Dok Can Read Encrypted Web Traffic and Open a Backdoor on macOS - Intego](https://www.intego.com/mac-security-blog/osxdok-can-read-encrypted-web-traffic-open-a-backdoor/)
- [OSX.Dok Signed Bundle Gatekeeper Bypass, Root Certificate and Proxy Analysis](https://westoahu.hawaii.edu/cyber/forensics-weekly-executive-summmaries/weekly-executive-summary-for-week-july-21-2017/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Dok_SignedMITM_363d151d]] — 真实 Objective-See `Dok.zip` 实测二进制（`Dokument.app/Contents/MacOS/AppStore`），携有效苹果开发者证书 `Seven Muller (FUP9692NN6)` 与 `LSUIElement=True` 隐藏 Dock 图标，全屏锁死桌面弹出 `'password and click OK'` 假系统更新密码窗，骗取管理员口令后向 `System.keychain` 植入流氓根证书劫持全部 HTTPS 流量。
