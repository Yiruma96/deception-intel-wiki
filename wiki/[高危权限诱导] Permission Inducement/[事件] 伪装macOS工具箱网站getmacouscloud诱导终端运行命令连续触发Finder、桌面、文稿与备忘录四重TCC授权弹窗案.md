---
title: "[事件] 伪装macOS工具箱网站getmacouscloud诱导终端运行命令连续触发Finder、桌面、文稿与备忘录四重TCC授权弹窗案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS用户（季度窃密器检出激增101%）"
date: "2026-09"
hop: "Hop-106B"
ui_self_check: "Mac用户访问宣传一键快速配置“macOS toolkit（系统工具箱）”的网站getmacouscloud.com在终端执行安装指令后，Terminal接连弹出请求“控制Finder”、“访问桌面文件夹”、“访问文稿文件夹”以及“控制Notes备忘录应用”四个系统TCC授权框，用户在安装工具箱预期下连点四次好即被打包导出out.zip。"
---

# [事件] 伪装macOS工具箱网站getmacouscloud诱导终端运行命令连续触发Finder、桌面、文稿与备忘录四重TCC授权弹窗案

## 0. §四.4 界面诱骗一句话自检
> Mac用户访问宣传一键快速配置“macOS toolkit（系统工具箱）”的网站getmacouscloud.com在终端执行安装指令后，Terminal接连弹出请求“控制Finder”、“访问桌面文件夹”、“访问文稿文件夹”以及“控制Notes备忘录应用”四个系统TCC授权框，用户在安装工具箱预期下连点四次好即被打包导出out.zip。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42在《Stealers on the Rise》（单季度macOS窃密木马检出激增101%）与2026年9月最新实验室复现报告中，完整记录了伪装成实用开发与系统增强套件**“macOS toolkit”**（托管于`getmacouscloud[.]com`）诱导用户连闯四道原生TCC防线的交互细节：受害者受网页“快速配置macOS工具箱”教程诱导在Terminal运行初始命令后，无需赋予难以一键开启的Full Disk Access，脚本直接在`Terminal`进程名下精准顺序触发四项细粒度系统原生TCC授权弹窗——（1）请求控制`Finder`应用（`kTCCServiceAppleEvents`）；（2）请求访问用户`Desktop`桌面目录；（3）请求访问用户`Documents`文稿目录；（4）请求控制`Notes`苹果备忘录应用；由于用户正处于“安装系统工具箱”的强心理预期中，极易惯性连续点击允许，导致桌面文稿与备忘录私密内容连同数十款预设目标应用数据被迅速压缩为`out.zip`外传。

## 2. 端侧交互行为链（4 阶段）
1. 架设宣传一键部署“macOS toolkit”的诱导教程站`getmacouscloud[.]com`吸引Mac用户复制运行终端配置命令 → 2. 恶意脚本在受信任的`Terminal`宿主上下文中依次发起AppleEvents自动化与受保护目录读取请求 → 3. 屏幕连续弹出“允许Terminal控制Finder”、“访问桌面”、“访问文稿”与“控制Notes备忘录”四枚真实macOS TCC确认框诱导用户顺手连点允许 → 4. 遍历搜刮获批目录、导出备忘录敏感文本并按内置清单检索钱包与浏览器数据，打包生成`out.zip`回传轮换C2服务器

## 3. 权威披露原话与界面诱骗信号
> Unit 42在2026年9月发布的实验室取证报告显示，伪装安装“macOS toolkit”的恶意站点getmacouscloud[.]com诱导用户在Terminal运行命令后，连续触发控制Finder、访问Desktop文件夹、访问Documents文件夹及控制Notes备忘录四项TCC权限请求并将数据打包为out.zip外传。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR + 3B Agent建立“TCC弹窗风暴熔断器（TCC Prompt Burst Guard）”：当监测到`Terminal`或脚本解释器在短短数秒内连续跨类别触发3个及以上目录/AppleEvents（尤其是同时指向`Desktop` + `Documents` + `Notes.app`）TCC弹窗时，立即挂起子进程并弹出防诈骗拆解提示。

## 5. 权威一手信源
- [Stealers on the Rise: A Closer Look at 101% Surge in Poseidon, Atomic & Cthulhu macOS Threats - Unit 42](https://unit42.paloaltonetworks.com/macos-stealers-growing/)
- [Atomic macOS Stealer Activity: 'macOS Toolkit' Lure Triggering Finder, Desktop, Documents & Notes TCC Prompts - Unit 42](https://unit42.paloaltonetworks.com/atomic-macos-amos-stealer-activity/)
