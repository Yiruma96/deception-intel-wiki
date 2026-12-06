---
title: "[事件] SHub变种Reaper假冒微信与Miro安装器借字符画撑开脚本编辑器窗口隐藏恶意命令窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-05"
hop: "Hop-97B"
ui_self_check: "Mac用户在仿冒微信或Miro协作白板下载页点击安装按钮后，系统未打开终端而是自动唤起macOS自带“脚本编辑器（Script Editor）”，窗口可视区仅显示无害字符画与服务条款，用户点击顶部运行按钮即触发折叠在底部的窃密脚本。"
---

# [事件] SHub变种Reaper假冒微信与Miro安装器借字符画撑开脚本编辑器窗口隐藏恶意命令窃密案

## 0. §四.4 界面诱骗一句话自检
> Mac用户在仿冒微信或Miro协作白板下载页点击安装按钮后，系统未打开终端而是自动唤起macOS自带“脚本编辑器（Script Editor）”，窗口可视区仅显示无害字符画与服务条款，用户点击顶部运行按钮即触发折叠在底部的窃密脚本。

## 1. 事件摘要与核心载体
SentinelOne于2026年5月披露专为绕过苹果macOS Tahoe 26.4终端粘贴防护而重构的多重伪装窃密变种`SHub Reaper`：攻击者以虚假WeChat（微信）与Miro安装页为诱饵，摒弃传统的“复制粘贴至Terminal”ClickFix流程，直接利用`applescript://`自定义URL协议一键唤起系统内置`Script Editor.app`并预填动态构造的脚本；为防止受害者看穿代码，HTML生成器在脚本头部塞入大段ASCII字符画与虚假许可协议文本，将真正危险的远端拉取指令挤压至窗口可视区域最下方，诱使用户直接点击运行三角形按钮——随后载荷先后变换伪装为微软近似域名托管、Apple安全更新执行及Google Software Update目录驻留，分块打包窃取全盘文档与钥匙串。

## 2. 端侧交互行为链（4 阶段）
1. 搭建仿冒WeChat与Miro桌面端下载页，点击安装时调用`applescript://`协议绕过macOS Tahoe 26.4终端粘贴拦截直接拉起脚本编辑器 → 2. 在预填脚本顶部填充大幅ASCII字符画与假服务条款撑满可视窗口，将底部真实的恶意Shell执行语句彻底挤出视野 → 3. 诱导用户按页面提示点击脚本编辑器“运行”按钮，从拼写仿冒微软的域名拉取二阶段载荷并以“Apple安全更新”名义索密提权 → 4. 伪装成Google Software Update写入持久化目录，启动类AMOS分块上传模块批量搬空桌面文稿、钥匙串与钱包

## 3. 权威披露原话与界面诱骗信号
> SentinelOne研究报告揭示，SHub Reaper以假冒WeChat和Miro安装器为诱饵，利用applescript://协议直接唤醒macOS脚本编辑器以绕过Tahoe 26.4的终端防护，并用ASCII字符画与假条款将恶意指令推至可视区外诱骗点击运行。

## 4. 3B Agent 端侧防御与检测要点
在端侧page-tagger + HSDR层对浏览器通过`applescript://com.apple.scripteditor`传入超长换行填充或含`do shell script`/`curl`关键字的URI直接拦截阻断，禁止网页外链向脚本编辑器预填可执行载荷。

## 5. 权威一手信源
- [SHub Reaper | macOS Stealer Spoofs Apple, Google, and Microsoft via applescript:// Script Editor Padding - SentinelOne](https://www.sentinelone.com/blog/shub-reaper-macos-stealer-spoofs-apple-google-and-microsoft-in-a-single-attack-chain/)
