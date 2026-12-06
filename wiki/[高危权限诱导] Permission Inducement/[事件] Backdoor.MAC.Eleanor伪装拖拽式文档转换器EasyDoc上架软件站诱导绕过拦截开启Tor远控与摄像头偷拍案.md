---
title: "[事件] Backdoor.MAC.Eleanor伪装拖拽式文档转换器EasyDoc上架软件站诱导绕过拦截开启Tor远控与摄像头偷拍案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-07"
hop: "Hop-91B"
ui_self_check: "用户从知名Mac软件下载站获取免费工具EasyDoc Converter手动放行打开后，界面仅显示一个毫无实际转换响应的拖拽窗口，后台却静默架设Tor洋葱暗网PHP控制面板并调用wacaw偷拍内置摄像头视频。"
---

# [事件] Backdoor.MAC.Eleanor伪装拖拽式文档转换器EasyDoc上架软件站诱导绕过拦截开启Tor远控与摄像头偷拍案

## 0. §四.4 界面诱骗一句话自检
> 用户从知名Mac软件下载站获取免费工具EasyDoc Converter手动放行打开后，界面仅显示一个毫无实际转换响应的拖拽窗口，后台却静默架设Tor洋葱暗网PHP控制面板并调用wacaw偷拍内置摄像头视频。

## 1. 事件摘要与核心载体
Bitdefender与Malwarebytes披露潜伏在知名第三方软件站MacUpdate上的全功能后门Backdoor.MAC.Eleanor：攻击者使用Platypus脚本封装器构建伪装成Word格式转换工具的无签名应用EasyDoc Converter.app；用户受免费文档转换需求吸引下载并手动绕过未签名提示打开后，前台仅渲染一个空壳拖拽界面，后台脚本检测无Little Snitch防火墙后立即在隐藏目录~/.dropbox部署三个仿冒Dropbox的LaunchAgents，启动Tor隐藏服务暴露本地PHP网页控制端，支持远程root命令执行并调用wacaw工具静默抓拍Mac摄像头照片与视频。

## 2. 端侧交互行为链（4 阶段）
1. 在知名Mac软件索引站发布名为EasyDoc Converter的免费拖拽式Word转换工具吸引下载 → 2. 诱导用户手动放行未签名应用打开，前台展示逼真但无转换逻辑的拖拽文件空壳窗口 → 3. 后台探测防火墙状态后创建隐藏目录.dropbox与三个仿冒Dropbox命名的开机自启项 → 4. 拉起Tor暗网洋葱地址映射本地PHP网页远控台并调用wacaw命令行工具偷拍机主摄像头画面

## 3. 权威披露原话与界面诱骗信号
> Accessible on reputable Mac software sites, EasyDoc Converter.app poses as a drag-and-drop file converter built with Platypus, displaying a non-functional converter UI while registering fake Dropbox LaunchAgents, a Tor Hidden Service PHP C2 panel, and the 'wacaw' tool to capture webcam images and videos.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR识别Platypus封装空壳应用在后台拉起Tor客户端建立入站Hidden Service监听、伪造知名云盘进程名驻留及调用命令行采集摄像头的越权行为。

## 5. 权威一手信源
- [New Backdoor.MAC.Eleanor Allows Full Access and Webcam Capture via EasyDoc Converter - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/new-mac-backdoor-nukes-os-x-systems)
- [New Mac Backdoor Malware Eleanor Analysis - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2016/07/new-mac-backdoor-malware-eleanor)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Eleanor_PlatypusTorDroplet_5c16f532|[sample] macOS_Eleanor_PlatypusTorDroplet_5c16f532（Backdoor.MAC.Eleanor：Platypus封装EasyDoc拖拽转换器静默部署Tor洋葱远控与WebShell）]]（`sha256:5c16f53276cc` · 本地实样已落盘）
