---
title: "[APT] Lazarus组织伪装两步验证工具TinkaOTP磁盘映像重打包开源认证器植入Dacls跨平台后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-05"
hop: "Hop-88A"
ui_self_check: "受害者下载挂载名为TinkaOTP的苹果磁盘映像拖入运行双因素动态口令生成器，前台展示与开源工具MinaOTP一致的双因素验证码界面而后台已驻留Dacls模块化远控。"
---

# [APT] Lazarus组织伪装两步验证工具TinkaOTP磁盘映像重打包开源认证器植入Dacls跨平台后门案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载挂载名为TinkaOTP的苹果磁盘映像拖入运行双因素动态口令生成器，前台展示与开源工具MinaOTP一致的双因素验证码界面而后台已驻留Dacls模块化远控。

## 1. 事件摘要与核心载体
趋势科技披露朝鲜Lazarus组织将Dacls远程访问木马扩展至macOS平台，通过重打包GitHub开源macOS双因素身份验证应用MinaOTP，制作伪装成安全令牌工具的TinkaOTP磁盘映像诱导目标安装；用户启动TinkaOTP正常管理2FA验证码的同时，主程序自动将包内伪装界面资源文件SubMenu.nib复制为隐藏点文件写入LaunchAgents，按需加载Bash反向Shell、文件搜刮与SOCKS代理插件。

## 2. 端侧交互行为链（4 阶段）
1. 将开源macOS双因素认证器MinaOTP重打包制作为伪装安全工具TinkaOTP磁盘映像分发 → 2. 目标用户挂载映像启动应用，前台正常渲染两步验证动态码管理界面掩护后台操作 → 3. 主程序调用Shell命令将捆绑包内伪装成SubMenu.nib界面资源的Mach-O后门复制为隐藏文件 → 4. 注册LaunchAgents自启并动态加载远程命令执行、全盘文件读写与SOCKS5内网代理插件

## 3. 权威披露原话与界面诱骗信号
> Lazarus' macOS Dacls RAT was distributed via TinkaOTP.dmg, a repackaged version of the open-source authentication tool MinaOTP on GitHub that drops a hidden backdoor disguised as SubMenu.nib and persists via LaunchAgents.

## 4. 3B Agent 端侧防御与检测要点
通过SG检验应用捆绑包Base.lproj界面资源目录中后缀为.nib却实为可执行Mach-O二进制文件的畸形伪装，结合HSDR阻断2FA工具派生反向Shell。

## 5. 权威一手信源
- [Lazarus' MacOS Dacls RAT Disguised as TinkaOTP Authenticator App](https://www.trendmicro.com/en/research/20/e/new-macos-dacls-rat-backdoor-show-lazarus-multi-platform-attack-capability.html)
