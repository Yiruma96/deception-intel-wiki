---
title: "[事件] OSX.Proton克隆赛门铁克官方安全博客谎报木马疫情诱导下载签名假专杀工具骗取明文root密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-11"
hop: "Hop-90B"
ui_self_check: "受害者在社交平台点击看似赛门铁克官方安全博客的深度预警文章链接，按文末建议下载带Apple开发者签名的Symantec Malware Detector专杀工具并输入管理员密码扫描，瞬间被篡改sudoers盗空1Password与钥匙串。"
---

# [事件] OSX.Proton克隆赛门铁克官方安全博客谎报木马疫情诱导下载签名假专杀工具骗取明文root密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在社交平台点击看似赛门铁克官方安全博客的深度预警文章链接，按文末建议下载带Apple开发者签名的Symantec Malware Detector专杀工具并输入管理员密码扫描，瞬间被篡改sudoers盗空1Password与钥匙串。

## 1. 事件摘要与核心载体
Malwarebytes（Thomas Reed）披露极具迷惑性的OSX.Proton反向心理社工战役：攻击者像素级克隆知名安全厂商Symantec官方技术博客，撰文警告所谓新版CoinThief苹果木马爆发，并在文中推荐读者立即下载“Symantec Malware Detector”免费专杀工具自查；由于该假专杀工具携带有效Apple开发者证书签名通过Gatekeeper，用户在启动扫描时毫无戒心输入管理员密码，导致明文密码被记录、/etc/sudoers被篡改且Keychain与1Password密码库全数失窃。

## 2. 端侧交互行为链（4 阶段）
1. 推特账号矩阵转发像素级克隆的假赛门铁克安全博客文章制造Mac木马恐慌 → 2. 文章诱导读者点击下载携带有效Apple开发者签名的虚构专杀工具Symantec Malware Detector → 3. 用户双击启动假专杀工具通过Gatekeeper校验并在深度查杀提权框中输入本机管理员密码 → 4. 木马明文记录root密码、修改/private/etc/sudoers驻留com.apple.xpcd并打包窃走钥匙串与1Password保险库

## 3. 权威披露原话与界面诱骗信号
> Spoofing Symantec's security blog with a fake post about CoinThief, attackers promoted a nonexistent signed app called Symantec Malware Detector that phished the Mac user's admin password in clear text, modified /private/etc/sudoers, and stole Keychain and 1Password vaults.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger校验安全厂商博客域名真伪，并通过SG + HSDR严禁任何第三方程序修改/private/etc/sudoers禁用tty_tickets及批量导出1Password与Keychain数据。

## 5. 权威一手信源
- [OSX.Proton Spreading Through Fake Symantec Blog Promoting Fake Malware Detector](https://www.malwarebytes.com/blog/news/2017/11/osx-proton-spreading-through-fake-symantec-blog)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Proton_HandBrake_061f0563]] — 真实 Objective-See `Proton.zip` 实测样本集（含 `Proton.B` `activity_agent.app` 与 `Proton.C` `Updater.app`），劫持开源转码器标识 `fr.handbrake.activity_agent` 并置 `LSUIElement=True`，诱骗管理员密码后以 `sudo -S` 提权转储钥匙串，并内附 `mozilla.sh` 脚本批量提取 Firefox 凭据配置。
