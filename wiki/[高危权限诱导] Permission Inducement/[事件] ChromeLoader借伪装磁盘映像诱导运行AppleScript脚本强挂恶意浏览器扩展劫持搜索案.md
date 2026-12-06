---
title: "[事件] ChromeLoader借伪装磁盘映像诱导运行AppleScript脚本强挂恶意浏览器扩展劫持搜索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-06"
hop: "Hop-96B"
ui_self_check: "Mac用户搜索游戏破解或影音资源下载挂载DMG磁盘映像，双击看似正常安装向导的图标后触发后台Shell与AppleScript脚本，重启Chrome或Safari即发现被强行挂载无法常规卸载的搜索劫持扩展。"
---

# [事件] ChromeLoader借伪装磁盘映像诱导运行AppleScript脚本强挂恶意浏览器扩展劫持搜索案

## 0. §四.4 界面诱骗一句话自检
> Mac用户搜索游戏破解或影音资源下载挂载DMG磁盘映像，双击看似正常安装向导的图标后触发后台Shell与AppleScript脚本，重启Chrome或Safari即发现被强行挂载无法常规卸载的搜索劫持扩展。

## 1. 事件摘要与核心载体
Jamf Threat Labs、CrowdStrike与SentinelOne联合追踪跨平台高发浏览器劫持家族ChromeLoader（又名Choziosi Loader / ChromeBack）的macOS攻击链：攻击者通过恶意广告与SEO毒化站点将诱饵资源打包为DMG磁盘映像，受害者挂载DMG后看到伪装成常规安装器应用的可执行Shell脚本；双击运行后脚本联合调用AppleScript与Python自动终止当前浏览器进程、修改Chrome/Safari偏好配置并以开发者加载模式（`--load-extension`）强行植入恶意扩展与LaunchAgent持久化任务，持续拦截所有出站搜索查询并注入广告及钓鱼流量。

## 2. 端侧交互行为链（4 阶段）
1. 借影视种子、破解工具或格式转换诱导页投递伪装成标准Mac软件安装盘的DMG映像 → 2. 挂载后隐藏底层脚本扩展名并套用安装器图标，诱导用户双击或右键打开执行Shell引导脚本 → 3. 脚本联动AppleScript与Python修改系统LaunchAgents及浏览器启动配置，静默挂载本地解压的恶意Chrome/Safari扩展 → 4. 注册请求监听器全面劫持用户地址栏搜索流量重定向至分成推广页，并阻断用户访问`chrome://extensions`管理页移除插件

## 3. 权威披露原话与界面诱骗信号
> Jamf Threat Labs与SentinelOne报告披露，ChromeLoader诱骗macOS用户挂载DMG磁盘映像并运行伪装成合法安装程序的Shell脚本，随后结合AppleScript与Python篡改Chrome及Safari配置强行加载恶意浏览器扩展以劫持搜索流量。

## 4. 3B Agent 端侧防御与检测要点
通过SG检测DMG映像内以`.command`或无签名Shell/AppleScript封装冒充`.app`安装器的捆绑结构，并由HSDR拦截第三方脚本带`--load-extension`参数重启浏览器或写入定时拉起浏览器的LaunchAgent。

## 5. 权威一手信源
- [Jamf Protects Against ChromeLoader macOS DMG & AppleScript Adware Campaign - Jamf Threat Labs](https://www.jamf.com/blog/chromeloader-adware/)
- [7 Ways Threat Actors Deliver macOS Malware in the Enterprise (ChromeLoader DMG Analysis) - SentinelOne](https://www.sentinelone.com/blog/7-ways-threat-actors-deliver-macos-malware-in-the-enterprise/)
