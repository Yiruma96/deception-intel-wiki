---
title: "[事件] OSX.CoinTicker提供真实顶部菜单栏加密货币实时看盘界面掩护后台静默安装双远控后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-10"
hop: "Hop-86A"
ui_self_check: "受害者下载启动CoinTicker看盘应用后顶部菜单栏正常显示比特币与以太坊实时价格且全程无任何密码异常弹窗，后台却已建立两个开源远控反向Shell。"
---

# [事件] OSX.CoinTicker提供真实顶部菜单栏加密货币实时看盘界面掩护后台静默安装双远控后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载启动CoinTicker看盘应用后顶部菜单栏正常显示比特币与以太坊实时价格且全程无任何密码异常弹窗，后台却已建立两个开源远控反向Shell。

## 1. 事件摘要与核心载体
Malwarebytes披露伪装成macOS加密货币行情小工具的CoinTicker提供完整可用的菜单栏币价展示与多币种偏好配置界面吸引持币者安装运行；由于其在普通用户权限下即可完成驻留，全程不弹任何root密码框引起警觉，但在启动瞬间静默执行nohup curl从托管库下载解密定制编译的EggShell与EvilOSX双远控后门并写入用户LaunchAgents持久控制。

## 2. 端侧交互行为链（4 阶段）
1. 加密货币网站分发提供比特币与门罗币实时行情展示的macOS工具应用CoinTicker → 2. 用户下载启动后顶部状态栏正常渲染可交互的实时币价组件且不触发密码弹窗 → 3. 应用后台静默调用curl与openssl解密执行隐藏Python脚本打开bash反向TCP连接 → 4. 同时拉取部署定制版EvilOSX与EggShell两个macOS后门并注册用户级启动代理持续窃密

## 3. 权威披露原话与界面诱骗信号
> The CoinTicker app, on the surface, appears to be a legitimate application that displays an icon in the menu bar giving information about the current price of Bitcoin, while covertly downloading and installing components of two different open-source backdoors: EvilOSX and EggShell.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控轻量菜单栏行情小工具启动时派生shell执行curl下载加密载荷及重定向/dev/tcp建立反向Shell的高危行为链。

## 5. 权威一手信源
- [Mac cryptocurrency ticker app installs backdoors](https://www.malwarebytes.com/blog/news/2018/10/mac-cryptocurrency-ticker-app-installs-backdoors)
