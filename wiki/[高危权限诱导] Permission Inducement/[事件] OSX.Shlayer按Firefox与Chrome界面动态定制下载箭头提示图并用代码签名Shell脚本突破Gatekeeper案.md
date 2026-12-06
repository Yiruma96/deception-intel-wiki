---
title: "[事件] OSX.Shlayer按Firefox与Chrome界面动态定制下载箭头提示图并用代码签名Shell脚本突破Gatekeeper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-02"
hop: "Hop-90B"
ui_self_check: "受害者在网站点击链接时弹出动态适配当前浏览器的假Flash更新指引（Firefox指向右上角下载工具栏箭头、Chrome指向左下角下载条），双击挂载后代码签名的Shell脚本直接通过Gatekeeper拉取Bundlore广告木马。"
---

# [事件] OSX.Shlayer按Firefox与Chrome界面动态定制下载箭头提示图并用代码签名Shell脚本突破Gatekeeper案

## 0. §四.4 界面诱骗一句话自检
> 受害者在网站点击链接时弹出动态适配当前浏览器的假Flash更新指引（Firefox指向右上角下载工具栏箭头、Chrome指向左下角下载条），双击挂载后代码签名的Shell脚本直接通过Gatekeeper拉取Bundlore广告木马。

## 1. 事件摘要与核心载体
Intego披露头号Mac投放家族OSX/Shlayer发迹初期的核心界面诱骗与免杀设计：当用户在资源站点击磁力链或视频时，网页识别浏览器类型动态渲染精准位置箭头提示图引导打开刚下载的假Flash更新包（针对Firefox画右上角向上箭头，针对Chrome画左下角弹窗指引）；更关键的是其安装包内直接使用Apple开发者证书对Shell脚本进行代码签名，无需编译复杂原生界面即突破Gatekeeper静默在后台执行终端命令安装MacOffers与Bundlore。

## 2. 端侧交互行为链（4 阶段）
1. 劫持网页点击事件识别Mac访客当前使用的Firefox或Chrome浏览器渲染专属位置下载引导箭头 → 2. 诱导用户点击浏览器下载栏刚落地的伪造Adobe Flash Player更新磁盘映像 → 3. 双击内部经Apple开发者证书直接代码签名的Shell脚本捆绑包顺畅通过Gatekeeper拦截 → 4. 无需打开可见Terminal窗口即在后台静默拉取解压安装OSX/MacOffers或Bundlore持久劫持组件

## 3. 权威披露原话与界面诱骗信号
> OSX/Shlayer customizes fake Flash Player alerts to the user's browser—pointing upward to Firefox's toolbar or bottom-left in Chrome—and uses Apple Developer code-signed shell scripts to bypass Gatekeeper and silently install OSX/MacOffers or Bundlore in the background.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别网页端指向浏览器下载栏的动态箭头假更新诱导图，并由SG + HSDR拦截携带开发者签名却在启动瞬间调用curl加openssl解密执行远程脚本的Shell封装包。

## 5. 权威一手信源
- [OSX/Shlayer: Browser-Customized Fake Flash Alerts and Code-Signed Shell Scripts Bypassing Gatekeeper](https://www.intego.com/mac-security-blog/osxshlayer-new-mac-malware-comes-out-of-its-shell/)
