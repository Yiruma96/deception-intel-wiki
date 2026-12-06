---
title: "[事件] Triout间谍框架捆绑重打包成人社交应用诱导授予通话相机短信权限并隐藏图标全量监控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "以色列与俄罗斯及全球"
date: "2018-08"
hop: "Hop-89B"
ui_self_check: "受害者从第三方市场下载正常可用的重打包成人社交应用并点击同意通话、短信、相机与定位权限后，不仅每次正常拍照时照片被同步偷传黑客，所有双向电话录音也被静默上传。"
---

# [事件] Triout间谍框架捆绑重打包成人社交应用诱导授予通话相机短信权限并隐藏图标全量监控案

## 0. §四.4 界面诱骗一句话自检
> 受害者从第三方市场下载正常可用的重打包成人社交应用并点击同意通话、短信、相机与定位权限后，不仅每次正常拍照时照片被同步偷传黑客，所有双向电话录音也被静默上传。

## 1. 事件摘要与核心载体
Bitdefender披露将完整商业级监控框架无缝注入重打包正常应用的安卓间谍木马Triout：受害者在第三方应用商店下载功能完全正常的社交娱乐应用并按首屏运行时提示授予电话、短信、摄像头与GPS权限后，木马不仅支持随时隐藏自身桌面图标，还会全程录制每一通来去电音频文件连同主被叫号码上传，并在用户每次使用前后摄像头拍照瞬间静默将照片副本同步回传C2。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将无混淆Triout监控框架重打包捆绑进功能完整的第三方社交娱乐安卓应用 → 2. 用户侧载启动正常浏览前台应用内容时点击允许通话、短信、相机与定位授权框 → 3. 支持远控指令一键隐藏应用桌面图标使受害者无法察觉后台监控组件运行 → 4. 自动录制每一通双向电话音频、实时上传所有收发短信并在用户拍照时同步窃走原图

## 3. 权威披露原话与界面诱骗信号
> Found bundled within a functionally legitimate repackaged Android app, the Triout spyware framework hides its presence on the device while recording every phone call as a media file, logging incoming SMS, and uploading every camera picture taken by the user.

## 4. 3B Agent 端侧防御与检测要点
结合SG检测第三方重打包应用篡改原始签名证书注入incall/outcall录音上传服务的特征，并由HSDR阻断社交娱乐应用监听通话状态全程静默录音外传。

## 5. 权威一手信源
- [Triout: Spyware Framework Bundled in Repackaged Android Apps with Extensive Surveillance](https://www.bitdefender.com/en-us/blog/labs/triout-spyware-framework-for-android-with-extensive-surveillance-capabilities)
