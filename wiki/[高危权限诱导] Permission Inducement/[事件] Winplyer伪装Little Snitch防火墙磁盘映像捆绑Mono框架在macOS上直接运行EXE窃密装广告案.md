---
title: "[事件] Winplyer伪装Little Snitch防火墙磁盘映像捆绑Mono框架在macOS上直接运行EXE窃密装广告案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-02"
hop: "Hop-88B"
ui_self_check: "受害者从种子站下载挂载伪装成Little Snitch或Paragon NTFS的macOS磁盘映像双击安装器后，程序调用内置Mono运行时在苹果电脑上静默跑起Windows EXE载荷并弹出流氓软件安装向导。"
---

# [事件] Winplyer伪装Little Snitch防火墙磁盘映像捆绑Mono框架在macOS上直接运行EXE窃密装广告案

## 0. §四.4 界面诱骗一句话自检
> 受害者从种子站下载挂载伪装成Little Snitch或Paragon NTFS的macOS磁盘映像双击安装器后，程序调用内置Mono运行时在苹果电脑上静默跑起Windows EXE载荷并弹出流氓软件安装向导。

## 1. 事件摘要与核心载体
趋势科技与Check Point披露罕见的跨架构伪装木马Winplyer：攻击者在BT种子站分发伪装成知名Mac防火墙Little Snitch与磁盘工具Paragon NTFS的磁盘映像，诱导用户挂载运行安装器；该安装包内嵌完整的跨平台.NET运行环境Mono框架，由外层Mach-O主程序直接在macOS上拉起Windows EXE恶意程序（在真Windows上反而报错不运行），搜刮Mac硬件与应用清单后连续挂载安装多款FlashPlayer与搜索劫持DMG。

## 2. 端侧交互行为链（4 阶段）
1. 种子网站分发伪装成Little Snitch与Paragon NTFS破解版的压缩包与苹果磁盘映像 → 2. 用户挂载映像双击伪装安装器触发外层Mach-O引导程序与内置Mono框架初始化 → 3. 利用Mono环境在macOS系统内隐蔽执行常规杀软忽略的Windows .NET可执行载荷 → 4. 采集上传Mac硬件序列号与已装应用列表并自动下载挂载多款广告劫持磁盘映像弹窗诱装

## 3. 权威披露原话与界面诱骗信号
> Propagating as popular macOS applications such as Little Snitch and Paragon NTFS in disk images, Winplyer bundles the Mono framework so its main Mach-O binary can execute a malicious Windows .NET EXE file directly on Mac to steal system info and mount adware DMGs.

## 4. 3B Agent 端侧防御与检测要点
通过SG扫描macOS磁盘映像应用捆绑包内异常携带Mono运行时与PE格式.exe可执行文件的跨平台畸形结构，并由HSDR拦截其自动挂载hdiutil拉起二阶段DMG安装器。

## 5. 权威一手信源
- [MacでEXEファイルを実行する攻撃Winplyerを確認：Little Snitch偽装DMGとMono悪用](https://www.trendmicro.com/ja_jp/research/19/b/new-attack-confirmed-to-execute-EXE-files-on-Macs-Steals-device-information-and-downloads-adware.html)
