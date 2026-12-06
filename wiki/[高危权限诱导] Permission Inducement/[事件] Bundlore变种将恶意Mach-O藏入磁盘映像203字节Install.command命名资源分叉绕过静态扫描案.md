---
title: "[事件] Bundlore变种将恶意Mach-O藏入磁盘映像203字节Install.command命名资源分叉绕过静态扫描案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-100B"
ui_self_check: "Mac用户从伪装更新网页下载挂载磁盘映像并按引导双击看似仅有203字节的Install.command安装脚本时，常规文件扫描器只看到几行简短Shell壳而放行，真正的完整恶意Mach-O二进制实则隐藏在该脚本的macOS命名资源分叉扩展属性中被直接提取执行。"
---

# [事件] Bundlore变种将恶意Mach-O藏入磁盘映像203字节Install.command命名资源分叉绕过静态扫描案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从伪装更新网页下载挂载磁盘映像并按引导双击看似仅有203字节的Install.command安装脚本时，常规文件扫描器只看到几行简短Shell壳而放行，真正的完整恶意Mach-O二进制实则隐藏在该脚本的macOS命名资源分叉扩展属性中被直接提取执行。

## 1. 事件摘要与核心载体
SentinelLabs（Phil Stokes）披露macOS恶意软件利用苹果古老文件系统遗产——命名资源分叉（Named Resource Fork，`com.apple.ResourceFork`扩展属性）规避现代安全检测与诱导双击的隐蔽手法：受害者中招下载挂载名为`dmg`的磁盘映像后，盘内仅呈现一个大小低至203字节的可双击`Install.command`脚本；传统安全网关与仅读取常规数据分叉（Data Fork）的静态扫描引擎检查这203字节文本难以定性，然而该文件权限位带有`@`扩展属性标记——攻击者将完整的未签名Bundlore恶意Mach-O可执行文件完整塞入`Install.command/..namedfork/rsrc`资源分叉内，用户一旦按安装界面提示打开该脚本，极简命令即从自身资源分叉直接读取落地并拉起恶意二进制。

## 2. 端侧交互行为链（4 阶段）
1. 虚假更新或软件下载页投递DMG磁盘映像，挂载后向用户展示体积仅203字节的`Install.command`安装器入口 → 2. 将完整的恶意Mach-O二进制载荷写入`Install.command`的`com.apple.ResourceFork`命名资源分叉扩展属性中隐藏 → 3. 绕过仅检查常规主数据流（Data Fork）的传统防病毒与文件网关，诱导用户双击或右键打开`Install.command` → 4. 203字节引导脚本直接通过`..namedfork/rsrc`路径提取隐藏Mach-O二进制赋权执行，完成广告劫持与后门驻留

## 3. 权威披露原话与界面诱骗信号
> SentinelLabs逆向分析指出，该macOS Bundlore变种诱导用户挂载DMG运行仅203字节的Install.command脚本，巧妙利用macOS文件系统的命名资源分叉（Named Resource Fork）扩展属性隐藏完整恶意Mach-O载荷，从而逃避仅扫描常规数据流的检测工具。

## 4. 3B Agent 端侧防御与检测要点
端侧SG扫描器在审计挂载的DMG磁盘映像及`.command/.app`文件时，必须强制遍历全部扩展属性（`xattr -l`及`..namedfork/rsrc`字节流）检验是否存在隐匿的`0xfeedfacf` Mach-O魔数头。

## 5. 权威一手信源
- [Resourceful macOS Malware Hides Mach-O Payload in 203-Byte Install.command Named Resource Fork - SentinelLabs](https://www.sentinelone.com/labs/resourceful-macos-malware-hides-in-named-fork/)
