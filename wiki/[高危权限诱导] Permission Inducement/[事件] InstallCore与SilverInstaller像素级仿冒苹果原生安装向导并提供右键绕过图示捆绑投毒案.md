---
title: "[事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-01"
hop: "Hop-86B"
ui_self_check: "受害者下载挂载假Flash升级磁盘映像后看到带Control加点击打开绕过图示的背景板，进入酷似苹果官方Installer向导界面并在弱化跳过按钮诱导下一路点击继续安装流氓全家桶。"
---

# [事件] InstallCore与SilverInstaller像素级仿冒苹果原生安装向导并提供右键绕过图示捆绑投毒案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载挂载假Flash升级磁盘映像后看到带Control加点击打开绕过图示的背景板，进入酷似苹果官方Installer向导界面并在弱化跳过按钮诱导下一路点击继续安装流氓全家桶。

## 1. 事件摘要与核心载体
macOS端高发捆绑投放家族InstallCore与SilverInstaller通过假Flash更新弹窗分发磁盘映像，挂载窗口展示分步图示教用户按住Control键右键点击Open绕过Gatekeeper，随后弹出自绘高仿macOS原生Installer向导界面，利用暗黑界面设计隐藏或弱化拒绝选项，诱导用户输入密码批量装入MacKeeper、ZipCloud与劫持后门并具备反沙箱检测能力。

## 2. 端侧交互行为链（4 阶段）
1. 广告重定向页面提示播放器插件过旧诱导下载挂载InstallCore或SilverInstaller磁盘映像 → 2. 挂载背景图展示按住Control右键点击打开的分步图示诱导用户手动绕过Gatekeeper → 3. 弹出像素级仿冒苹果原生Installer窗口并利用弱化跳过按钮的暗黑UI诱导连续点击继续 → 4. 骗取授权批量静默拉取安装多款流氓清理工具、浏览器劫持插件与持久化驻留模块

## 3. 权威披露原话与界面诱骗信号
> InstallCore and SilverInstaller variants use a fake Flash Player update and custom installer interfaces to bypass Gatekeeper and install potentially unwanted programs and adware while checking for analysis tools to evade detection.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger识别磁盘映像背景中的右键绕过Gatekeeper视觉引导图及自绘仿原生Installer暗黑界面，结合SG + HSDR阻断捆绑下载器静默拉取多阶段载荷。

## 5. 权威一手信源
- [The Year in Mac Security: InstallCore and SilverInstaller Fake Flash Updates](https://www.intego.com/mac-security-blog/the-year-in-mac-security-2016/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_InstallCap_Signed_AppleMacDev_4HZ2C7YSFQ_CrackedApp_73db41f3|macOS InstallCap（持有真实 Apple Mac Developer 证书 4HZ2C7YSFQ 伪装破解版 Little Snitch/Paragon NTFS 实样）]]（`73db41f31814`，`macOS`，永久落盘验证）
- [[samples/[sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65|[sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒application_v1.1.dmg实样：662KB无公证通用安装镜像诱导绕过拦截投放窃密木马）]]（`sha256:08ff8a6500d6` · 本地实样已落盘）
- [[samples/[sample] macOS_Adware_PiratedAdobeIllustrator2022_141KBDMG_60792845|[sample] macOS_Adware_PiratedAdobeIllustrator2022_141KBDMG_60792845（盗版Adobe Illustrator 2022超轻141KB伪装DMG实样：正版数GB却仅141KB诱导绕过拦截植入广告与二阶段木马）]]（`sha256:60792845a108` · 本地实样已落盘）
- [[samples/[sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add|[sample] macOS_Evilcrackz_PlayerSetup_CrackSiteDMG_b46c7add（盗版破解站Evilcrackz投毒PlayerSetup.dmg实样：418KB伪媒体播放器镜像诱导绕过拦截装马）]]（`sha256:b46c7add864f` · 本地实样已落盘）
- [[samples/[sample] macOS_MioLab_2026Nov_MacSetupDMG_2cfa236c|[sample] macOS_MioLab_2026Nov_MacSetupDMG_2cfa236c（2026-11-05 MioLab最新MacSetup.dmg实样：534KB无公证通用安装器磁盘映像诱骗绕过Gatekeeper）]]（`sha256:2cfa236c8668` · 本地实样已落盘）
- [[samples/[sample] macOS_Xamloader_FakeInstallerDMG_11ae97b5|[sample] macOS_Xamloader_FakeInstallerDMG_11ae97b5（Xamloader伪造Mac安装器DMG实样：452KB轻量阶段加载镜像诱骗越权执行与远程投递载荷）]]（`sha256:11ae97b54188` · 本地实样已落盘）
- [[samples/[sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9|[sample] macOS_MacInstaller_FakeSoftwareDMG_6e22a1d9（MacInstaller伪造通用Mac安装器DMG实样：431KB轻量无签名镜像诱导挂载执行与捆绑提权）]]（`sha256:6e22a1d9f931` · 本地实样已落盘）
- [[samples/[sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128|[sample] macOS_InstallCore_PixelCloneWizard_DMG_61c94128（InstallCore像素级仿苹果原生安装向导DMG实样：1.79MB捆绑投毒安装器诱骗管理员授权与静默下发多款流氓载荷）]]（`sha256:61c941280e3f` · 本地实样已落盘）
