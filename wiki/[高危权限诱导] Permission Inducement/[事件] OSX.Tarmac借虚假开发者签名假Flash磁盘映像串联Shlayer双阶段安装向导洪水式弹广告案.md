---
title: "[事件] OSX.Tarmac借虚假开发者签名假Flash磁盘映像串联Shlayer双阶段安装向导洪水式弹广告案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-10"
hop: "Hop-88A"
ui_self_check: "受害者被网页恶意广告自动跳转至软件升级页下载带Apple开发者签名的假Adobe Flash更新器，双击运行完成安装向导后被连续植入两套持久化流量劫持木马。"
---

# [事件] OSX.Tarmac借虚假开发者签名假Flash磁盘映像串联Shlayer双阶段安装向导洪水式弹广告案

## 0. §四.4 界面诱骗一句话自检
> 受害者被网页恶意广告自动跳转至软件升级页下载带Apple开发者签名的假Adobe Flash更新器，双击运行完成安装向导后被连续植入两套持久化流量劫持木马。

## 1. 事件摘要与核心载体
Confiant披露恶意广告战役将Mac访客重定向至伪造软件升级弹窗页面，自动下发冒用开发者身份（Fajar Budiarto）签名的假Adobe Flash Player磁盘映像以规避macOS默认拦截；用户受骗打开安装器完成向导交互后，一阶段OSX/Shlayer率先落地并静默拉取二阶段OSX/Tarmac协同驻留，全面劫持浏览器会话注入垃圾推广弹窗。

## 2. 端侧交互行为链（4 阶段）
1. 网页恶意广告代码检测macOS环境重定向弹出紧急Adobe Flash软件更新提示框 → 2. 自动下载携带冒名Apple开发者证书签名的伪造Flash安装向导包绕过基础门禁 → 3. 用户双击运行假安装向导并按提示完成授权触发一阶段OSX/Shlayer下载器执行 → 4. 后台串联拉取二阶段载荷OSX/Tarmac双重持久化驻留并高频劫持网页注入欺诈广告

## 3. 权威披露原话与界面诱骗信号
> Tarmac malware is distributed through malvertising redirecting Mac users to popups peddling fake Adobe Flash Player updates signed using an Apple developer certificate, introducing OSX/Shlayer first and OSX/Tarmac as a second-stage payload.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger阻断网页端自动触发下载的Flash/播放器更新磁盘映像，并通过SG + HSDR拦截安装器子进程链式拉取多阶段未公证Mach-O载荷。

## 5. 权威一手信源
- ['Tarmac' malware hits Mac computers through malvertising and signed fake Flash installer](https://www.confiant.com/news/tarmac-malware-hits-mac-computers-through-malvertising)
