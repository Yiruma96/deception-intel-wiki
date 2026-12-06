---
title: "[事件] OSX_Shlayer.F将AES加密C2配置直接藏入苹果专有DMG文件头结构保持正常挂载诱导安装绕过静态查杀案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（广告网络大规模分发）"
date: "2022-12"
hop: "Hop-103B"
ui_self_check: "Mac用户点击网页广告下载的DMG安装器在系统双击挂载与显示引导界面时完全正常流畅，静态杀软扫描挂载卷内所有文件也找不到任何远端C2域名，实则木马已将AES加密的C2配置偷藏进DMG外层容器文件头结构中。"
---

# [事件] OSX_Shlayer.F将AES加密C2配置直接藏入苹果专有DMG文件头结构保持正常挂载诱导安装绕过静态查杀案

## 0. §四.4 界面诱骗一句话自检
> Mac用户点击网页广告下载的DMG安装器在系统双击挂载与显示引导界面时完全正常流畅，静态杀软扫描挂载卷内所有文件也找不到任何远端C2域名，实则木马已将AES加密的C2配置偷藏进DMG外层容器文件头结构中。

## 1. 事件摘要与核心载体
Confiant安全研究员Taha Karim在Objective-See发表针对广告网络捕获的特殊变种`OSX/Shlayer.F`深度逆向报告，披露一种效仿CIA `Achilles`工具思想但更进一步的文件结构级隐匿诱骗技术：传统DMG假安装器将C2地址硬编码于卷内的Shell脚本或Mach-O中极易被静态特征提取；`OSX/Shlayer.F`则在不破坏苹果专有UDIF（`.dmg`）磁盘映像格式合法性、确保macOS原生`diskimages-helper`可毫无报错正常双击挂载并弹出诱导安装窗口的前提下，将经过AES加密的C2配置信息直接塞入外层**DMG文件头（DMG File Header）**特定偏移区——运行时由卷内挂载的加载脚本反向读取宿主机`~/Downloads`下原始`.dmg`容器自身的头部字节解密获取C2拉取二阶段载荷。

## 2. 端侧交互行为链（4 阶段）
1. 通过在线广告网络重定向诱导Mac用户下载经过头部字节精巧篡改但符合UDIF规范的`OSX/Shlayer.F`恶意DMG映像 → 2. macOS系统正常校验挂载该DMG并向用户呈现常规安装向导界面（卷内脚本自身不含任何明文或密文C2域名逃避静态扫描） → 3. 用户按DMG窗口图文引导（如右键打开或终端运行）启动卷内极简加载器 → 4. 加载器反向定位并读取原始`.dmg`镜像文件头部的隐藏偏移段，用AES密钥解密提取C2配置拉取后续恶意组件落地

## 3. 权威披露原话与界面诱骗信号
> Objective-See技术报告披露，OSX/Shlayer.F变种首次在macOS在野恶意软件中将AES加密的C2配置直接隐藏于苹果专有DMG文件头结构内部，且丝毫不损坏DMG正常挂载与用户安装界面交互，从而彻底规避针对挂载卷内文件的常规静态检测。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG文件扫描器中升级UDIF（`.dmg`）容器格式结构解析：不能仅扫描挂载后`/Volumes/`下的子文件，必须同步校验原始`.dmg`头部与尾部`koly`块之间的未分配填充间隙（Padding/Header Slack）高熵异常数据及挂载进程反向回读源`.dmg`字节的行为。

## 5. 权威一手信源
- [How OSX/Shlayer.F Hides AES-Encrypted C2 Configuration Inside Apple Proprietary DMG File Headers - Objective-See](https://objective-see.org/blog/blog_0x70.html)
