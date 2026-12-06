---
title: "[事件] OSX.Pintsized伪装安全辅助脚本诱导运行并将篡改OpenSSH后门藏入系统打印机目录掩护通信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2013-02"
hop: "Hop-88B"
ui_self_check: "受害者运行伪装Perl配置脚本后界面无异常告警，活动监视器中仅显示名为cupsd的看似正常网络打印机后台进程，实为抹除历史日志的定制OpenSSH加密反向后门。"
---

# [事件] OSX.Pintsized伪装安全辅助脚本诱导运行并将篡改OpenSSH后门藏入系统打印机目录掩护通信案

## 0. §四.4 界面诱骗一句话自检
> 受害者运行伪装Perl配置脚本后界面无异常告警，活动监视器中仅显示名为cupsd的看似正常网络打印机后台进程，实为抹除历史日志的定制OpenSSH加密反向后门。

## 1. 事件摘要与核心载体
Intego披露高度隐蔽的macOS后门OSX/Pintsized.A：一阶段采用明文Perl诱饵脚本降低初步排查怀疑，一旦在终端诱骗执行即释放篡改编译的OpenSSH 6.0p1二进制文件，将其重命名为cupsd并放入macOS常规打印服务目录且注册com.apple.cupsd.plist与com.apple.cocoa.plist启动项，使管理员在检查网络连接时误以为电脑正在连接网络打印机，实则建立无日志RSA加密反向控制隧道。

## 2. 端侧交互行为链（4 阶段）
1. 通过定向诱导使macOS用户运行一阶段伪装配置用途的Perl引导脚本 → 2. 脚本在后台释放深度篡改且禁用命令历史记录功能的OpenSSH二进制客户端 → 3. 将后门文件命名为cupsd藏入打印相关目录并注册com.apple.cupsd.plist持久化项 → 4. 伪装成正常网络打印服务向仿冒苹果股票代码的C2域名发起RSA加密反向SSH连接

## 3. 权威披露原话与界面诱骗信号
> OSX/Pintsized.A uses clear text Perl scripts to drop a modified version of OpenSSH named cupsd placed in a printing directory with com.apple.cupsd.plist so network activity appears as if the Mac is simply printing from a networked printer.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR核验所有以cupsd及com.apple.*命名的进程路径与Apple系统原生二进制代码签名，立即阻断位于用户目录却冒充打印守护进程的外联SSH隧道。

## 5. 权威一手信源
- [Pint-Sized Backdoor for OS X Discovered Hiding as Printer Daemon](https://www.intego.com/mac-security-blog/pint-sized-backdoor-for-os-x-discovered/)
