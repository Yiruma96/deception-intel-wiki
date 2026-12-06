---
title: "[事件] OSX.iWorm捆绑盗版Photoshop与Office安装向导骗取管理员密码感染一万七千台Mac并借Reddit寻址案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2014-10"
hop: "Hop-88B"
ui_self_check: "受害者下载挂载盗版Adobe Photoshop、Illustrator或Parallels安装包并在安装界面输入系统管理员密码批准访问后，系统级目录被植入后门且后台自动检索Reddit帖子连接僵尸网络。"
---

# [事件] OSX.iWorm捆绑盗版Photoshop与Office安装向导骗取管理员密码感染一万七千台Mac并借Reddit寻址案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载挂载盗版Adobe Photoshop、Illustrator或Parallels安装包并在安装界面输入系统管理员密码批准访问后，系统级目录被植入后门且后台自动检索Reddit帖子连接僵尸网络。

## 1. 事件摘要与核心载体
Doctor Web等机构披露感染全球逾1.7万台Mac电脑的Mac.BackDoor.iWorm僵尸网络：攻击者将恶意安装器捆绑进资源站热门的Adobe Photoshop、Microsoft Office与Parallels Desktop破解安装包中，诱导用户在安装向导弹窗输入管理员密码授予root权限，随即向/Library/Application Support/JavaW写入系统级LaunchDaemons，并通过检索Reddit上伪装Minecraft讨论区的十六进制帖子动态获取C2地址。

## 2. 端侧交互行为链（4 阶段）
1. 资源站点分发捆绑恶意安装脚本的盗版Adobe Photoshop与Parallels苹果安装包 → 2. 用户运行安装器被要求输入本机管理员密码批准安装破解主程序与激活补丁 → 3. 凭借管理员权限在/Library系统目录释放伪装JavaW的C++后门并注册root级LaunchDaemon → 4. 自动访问Reddit搜索特定Minecraft子版块评论提取动态C2服务器列表接受远控指令

## 3. 权威披露原话与界面诱骗信号
> Anybody who downloaded fake pirated versions of Adobe Photoshop, Illustrator, Microsoft Office, and Parallels for Mac was asked for administrator access to install the software, infecting over 17,000 Macs with Mac.BackDoor.iWorm using Reddit search for C2.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截非Apple/Oracle签名的安装脚本在获取管理员提权后创建伪装JavaW的系统级LaunchDaemons及发起Lua脚本远程执行通道。

## 5. 权威一手信源
- [Apple and Reddit Shut Down the iWorm Mac Botnet Spread via Pirated Software Installers](https://www.businessinsider.com/apple-and-reddit-shut-down-the-iworm-virus-2014-10)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_iWorm_TrojanAdobeInstaller_6ed282e6|[sample] macOS_iWorm_TrojanAdobeInstaller_6ed282e6（OSX.iWorm木马化Adobe安装器核心载荷：UPX加壳+AuthorizationExecuteWithPrivileges提权+LaunchDaemons）]]（`sha256:6ed282e6e54c` · 本地实样已落盘）
