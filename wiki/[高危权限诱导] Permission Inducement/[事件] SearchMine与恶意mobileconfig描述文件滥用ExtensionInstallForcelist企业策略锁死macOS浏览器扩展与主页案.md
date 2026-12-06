---
title: "[事件] SearchMine与恶意mobileconfig描述文件滥用ExtensionInstallForcelist企业策略锁死macOS浏览器扩展与主页案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-06"
hop: "Hop-97B"
ui_self_check: "Mac用户在安装伪装清理器或视频插件向导时按提示进入“系统设置 → 设备管理/描述文件”点击批准安装profile.mobileconfig后，Chrome、Safari与Edge即显示“由贵单位管理”，恶意扩展与搜索主页被灰色锁死无法修改。"
---

# [事件] SearchMine与恶意mobileconfig描述文件滥用ExtensionInstallForcelist企业策略锁死macOS浏览器扩展与主页案

## 0. §四.4 界面诱骗一句话自检
> Mac用户在安装伪装清理器或视频插件向导时按提示进入“系统设置 → 设备管理/描述文件”点击批准安装profile.mobileconfig后，Chrome、Safari与Edge即显示“由贵单位管理”，恶意扩展与搜索主页被灰色锁死无法修改。

## 1. 事件摘要与核心载体
VMware威胁分析团队（TAU）、Malwarebytes与Jamf持续剖析macOS广告与浏览器劫持家族（如Bundlore释放`SearchMine`的`profile.mobileconfig`）滥用企业托管策略（Managed Preferences）的高危诱导链：自macOS Big Sur封堵命令行`profiles`工具静默安装描述文件后，攻击者改为在落地页或向导界面通过分步箭头动画引导用户亲自打开“系统设置 → 隐私与安全性 / 通用 → 设备管理（Profiles）”手动双击批准恶意`.mobileconfig`并输入密码；该描述文件向`/Library/Managed Preferences/`写入Chromium系`ExtensionInstallForcelist`强制安装列表与主页锁定键值，无需攻破浏览器沙盒即以“企业IT管理员”最高优先级强装窃密劫持扩展并彻底灰化用户的卸载与设置修改按钮。

## 2. 端侧交互行为链（4 阶段）
1. 捆绑安装器或网页弹窗释放`profile.mobileconfig`，在macOS 11+阻断命令行静默导入后弹出箭头引导图指向系统设置描述文件面板 → 2. 诱导用户误以为是插件必要配置，进入“系统设置 → 设备管理”手动点击“安装”并输入本机管理员密码 → 3. 系统将配置落地为`/Library/Managed Preferences/`最高优先级企业托管策略，注入`ExtensionInstallForcelist`与搜索引擎锁定项 → 4. Chrome、Safari、Edge与Brave重启后显示“由贵单位管理”，静默强挂远端扩展劫持全量网页输入与搜索且禁止用户在浏览器内移除

## 3. 权威披露原话与界面诱骗信号
> VMware TAU、Malwarebytes与macOS持久化研究指出，Bundlore（SearchMine）等威胁在macOS禁止命令行静默安装后诱导用户在系统设置手动批准profile.mobileconfig，借企业托管策略与ExtensionInstallForcelist强制植入浏览器扩展并锁死Safari与Chrome主页设置使其无法被用户更改。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + page-tagger层实时扫描非MDM纳管个人Mac下载或临时目录落地的`.mobileconfig`，凡包含`com.google.Chrome`的`ExtensionInstallForcelist`、`HomepageLocation`或`NewTabPageLocation`策略域者，立即拦截并在3B Agent弹出“伪造企业接管浏览器”强告警。

## 5. 权威一手信源
- [TAU Threat Analysis: Bundlore macOS Dropping SearchMine profile.mobileconfig - VMware Security Blog](https://blogs.vmware.com/security/2020/06/tau-threat-analysis-bundlore-macos-mm-install-macos.html)
- [Mac Adware Uses mobileconfig Profiles and Managed Preferences to Lock Safari & Chrome - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2020/02/mac-adware-is-more-sophisticated-dangerous-than-traditional-mac-malware)
- [macOS Configuration Profiles & ExtensionInstallForcelist Manual Approval Abuse - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-auto-start-locations.html)
