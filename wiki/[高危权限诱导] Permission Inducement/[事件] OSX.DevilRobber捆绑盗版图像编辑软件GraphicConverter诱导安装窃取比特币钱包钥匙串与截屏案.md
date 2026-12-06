---
title: "[事件] OSX.DevilRobber捆绑盗版图像编辑软件GraphicConverter诱导安装窃取比特币钱包钥匙串与截屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2011-11"
hop: "Hop-90B"
ui_self_check: "受害者从种子站下载安装盗版Mac老牌图像编辑软件GraphicConverter启动后，若机内未装Little Snitch防火墙则后台自动驻留，既占满GPU算力挖矿又偷传本地比特币钱包文件、钥匙串与桌面截屏。"
---

# [事件] OSX.DevilRobber捆绑盗版图像编辑软件GraphicConverter诱导安装窃取比特币钱包钥匙串与截屏案

## 0. §四.4 界面诱骗一句话自检
> 受害者从种子站下载安装盗版Mac老牌图像编辑软件GraphicConverter启动后，若机内未装Little Snitch防火墙则后台自动驻留，既占满GPU算力挖矿又偷传本地比特币钱包文件、钥匙串与桌面截屏。

## 1. 事件摘要与核心载体
F-Secure与Intego披露早期兼具加密资产窃取与间谍能力的macOS复合木马OSX/DevilRobber（OSX/Miner）：攻击者将其隐藏在BT种子站传播的正版知名Mac图像编辑工具GraphicConverter重打包副本中诱导用户下载安装；启动时首先检测系统是否安装Little Snitch防火墙以逃避网络监控告警，随后注册开机自启，一方面调用显卡GPU偷挖比特币并直接窃走本地wallet.dat钱包文件，另一方面打包上传Keychain钥匙串、bash历史、Safari记录与定时屏幕截图。

## 2. 端侧交互行为链（4 阶段）
1. 在BT资源站投放捆绑恶意载荷的Mac知名图像处理软件GraphicConverter破解包 → 2. 用户下载拖入安装并正常打开图像编辑界面触发内置间谍与挖矿脚本启动 → 3. 检测未安装Little Snitch出站防火墙后写入LaunchAgents开机自启并开放监听端口 → 4. 驱动GPU后台挖矿同时搜刮窃取本地比特币钱包、Keychain钥匙串文件并定时截取屏幕外传

## 3. 权威披露原话与界面诱骗信号
> Spread hidden inside pirated copies of the legitimate Mac image editor GraphicConverter, OSX/DevilRobber terminates if Little Snitch is installed, otherwise stealing Bitcoin wallets, Keychain files, bash and Safari history, and taking screenshots while GPU mining.

## 4. 3B Agent 端侧防御与检测要点
结合SG校验第三方渠道专业设计软件的代码签名完整性，并通过HSDR拦截图像编辑工具子进程遍历读取比特币钱包目录、login.keychain及执行周期性screencapture截屏。

## 5. 权威一手信源
- [Apple Malware Analysis: OSX/DevilRobber Hidden in GraphicConverter Steals Bitcoin Wallets and Keychains](https://macviruscom.wordpress.com/apple-malware-timeline/)
