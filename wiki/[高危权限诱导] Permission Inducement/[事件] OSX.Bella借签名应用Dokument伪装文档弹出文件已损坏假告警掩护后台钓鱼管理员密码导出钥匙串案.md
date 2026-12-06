---
title: "[事件] OSX.Bella借签名应用Dokument伪装文档弹出文件已损坏假告警掩护后台钓鱼管理员密码导出钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2017-05"
hop: "Hop-90B"
ui_self_check: "受害者双击带有效开发者签名的Dokument应用包后弹出应用程序已损坏无法打开的假提示框随后自动消失，后台却已植入Bella远控弹出密码钓鱼框窃取钥匙串、iMessage记录与定位。"
---

# [事件] OSX.Bella借签名应用Dokument伪装文档弹出文件已损坏假告警掩护后台钓鱼管理员密码导出钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 受害者双击带有效开发者签名的Dokument应用包后弹出应用程序已损坏无法打开的假提示框随后自动消失，后台却已植入Bella远控弹出密码钓鱼框窃取钥匙串、iMessage记录与定位。

## 1. 事件摘要与核心载体
Malwarebytes披露与OSX.Dok同源证书签名的姊妹投放行动OSX.Bella：攻击者发送伪装成文档且带有效Apple开发者签名的Dokument.app压缩包绕过Gatekeeper，用户双击后程序将自身复制到/Users/Shared/AppStore.app并弹出“应用已损坏”假警告框麻痹用户后自毁外层；后台静默部署开源Python远控Bella，弹出高仿管理员密码框提权，全量导出Keychain钥匙串、iMessage聊天记录、摄像头录音及Find My设备定位。

## 2. 端侧交互行为链（4 阶段）
1. 邮件投递带有效开发者证书签名且伪装成文档的Dokument应用包直接绕过Gatekeeper → 2. 用户双击后弹出伪造“应用程序已损坏”错误提示框并在一分钟后自动关闭删除外层掩护 → 3. 后台在共享目录驻留伪装AppStore组件拉取部署全功能Python远控后门Bella → 4. 弹出高仿系统管理员密码钓鱼窗获取明文密码，解密导出Keychain、iMessage记录与开启音视频监控

## 3. 权威披露原话与界面诱骗信号
> Signed with a developer certificate and masquerading as Dokument.app, the dropper displays a fake alert claiming the app is damaged before deleting itself and installing the Bella macOS backdoor to phish admin passwords and exfiltrate Keychain and iMessage chats.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR识别首次打开即弹出自绘“文件已损坏”假报错后删除自身却在/Users/Shared释放持久化脚本并弹窗索密导出iMessage与钥匙串的欺骗链。

## 5. 权威一手信源
- [OSX.Bella: Signed Dokument.app Dropper Deploys Bella RAT to Phish Passwords and Keychain](https://www.darkreading.com/application-security/osx-bella-mac-malware-strikes-again)
