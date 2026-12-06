---
title: "[事件] OSX EvilQuest捆绑盗版防火墙与混音软件安装向导骗取管理员密码提权窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-06"
hop: "Hop-82A"
ui_self_check: "受害者在盗版软件标准安装包向导及脚本提权认证窗口界面，被完成防火墙或混音软件安装需管理员授权的流程误导，诱导输入管理员密码授予最高root权限。"
---

# [事件] OSX EvilQuest捆绑盗版防火墙与混音软件安装向导骗取管理员密码提权窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在盗版软件标准安装包向导及脚本提权认证窗口界面，被完成防火墙或混音软件安装需管理员授权的流程误导，诱导输入管理员密码授予最高root权限。

## 1. 事件摘要与核心载体
EvilQuest捆绑在盗版Little Snitch与混音软件安装包中，借正规安装向导骗取管理员密码提权，部署守护进程并实施键盘记录与密钥勒索。

## 2. 端侧交互行为链（4 阶段）
1. 在种子站点散布捆绑恶意补丁程序的盗版防火墙与混音软件安装包 → 2. 诱导用户绕过未签名警告并在标准安装器向导界面输入管理员密码 → 3. 借安装后置脚本以最高权限释放伪装崩溃报告服务的持久化守护进程 → 4. 终止安全软件进程并启动全局键盘记录、私钥证书窃取与文件加密

## 3. 权威披露原话与界面诱骗信号
> As the installer requests root privileges during the install, this script (and thus the toolroomd binary) will also run with root privileges

## 4. 3B Agent 端侧防御与检测要点
监控安装包后置脚本向系统库目录释放未签名可执行文件、注册守护进程及寄生篡改用户二进制的行为。

## 5. 权威一手信源
- [OSX.EvilQuest Uncovered: part i: infection, persistence, and more! - Objective-See](https://objective-see.org/blog/blog_0x59.html)
- [Detecting, Preventing, and Remediating EvilQuest Ransomware - Jamf](https://www.jamf.com/blog/detecting-preventing-and-remediating-evilquest-ransomware/)
