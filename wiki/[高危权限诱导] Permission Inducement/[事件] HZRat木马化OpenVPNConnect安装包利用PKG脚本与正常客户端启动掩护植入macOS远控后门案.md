---
title: "[事件] HZRat木马化OpenVPNConnect安装包利用PKG脚本与正常客户端启动掩护植入macOS远控后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与全球"
date: "2024-09"
hop: "Hop-97B"
ui_self_check: "企业员工从搜索推广或内部转发链接下载安装名为OpenVPNConnect.pkg的macOS标准安装包，按原生安装器向导点击继续输入管理员密码并正常打开VPN客户端后，后台已同步激活潜伏的HZRat远控后门搜集企业通讯与内网凭据。"
---

# [事件] HZRat木马化OpenVPNConnect安装包利用PKG脚本与正常客户端启动掩护植入macOS远控后门案

## 0. §四.4 界面诱骗一句话自检
> 企业员工从搜索推广或内部转发链接下载安装名为OpenVPNConnect.pkg的macOS标准安装包，按原生安装器向导点击继续输入管理员密码并正常打开VPN客户端后，后台已同步激活潜伏的HZRat远控后门搜集企业通讯与内网凭据。

## 1. 事件摘要与核心载体
Kaspersky与多国安全机构披露针对macOS企业办公终端的木马化安装包攻击`OSX/HZRat`：攻击者将恶意Shell加载脚本与HZRat远控二进制捆绑封装进仿冒知名企业远程办公客户端的标准安装包（如`OpenVPNConnect.pkg`及通讯软件安装包）；由于macOS原生`Installer.app`运行`.pkg`时本就会常规请求管理员密码完成系统级网卡驱动部署，企业员工在毫无异样的安装向导中点击继续并授权输入密码后，真实可用的OpenVPN客户端照常完成安装启动掩人耳目，而附加脚本已在后台静默释放并拉起HZRat守护进程，采集本地办公IM账号信息、网络拓扑与目录文件回传C2。

## 2. 端侧交互行为链（4 阶段）
1. 借远程办公VPN工具下载页面或定向投递分发捆绑恶意载荷的`OpenVPNConnect.pkg`标准安装器包 → 2. 借助macOS原生`Installer.app`标准分步向导及VPN驱动安装合理性，诱导员工点击继续并输入管理员密码 → 3. 安装脚本释放真实OpenVPN Connect主程序保障前台连接体验完全正常，同步在后台解包写入HZRat后门组件 → 4. 每次启动应用或系统登录时静默激活HZRat远控信标，执行Shell命令收集企业内网配置、办公软件本地数据与用户隐私

## 3. 权威披露原话与界面诱骗信号
> 安全分析报告指出，OSX/HZRat通过伪装成合法OpenVPNConnect.pkg等标准macOS安装程序包传播，诱导用户在安装并启动看似正常的VPN客户端过程中同步执行捆绑脚本激活后台HZRat远控后门。

## 4. 3B Agent 端侧防御与检测要点
结合SG深度解包校验下载目录`.pkg`归档内的`preinstall/postinstall`脚本与官方发行商苹果签名证书链，凡宣称OpenVPN等知名企业客户端但缺失官方Developer ID Installer签名的PKG包直接阻断打开。

## 5. 权威一手信源
- [OSX/HZRat Distributed via Deceptive OpenVPNConnect.pkg macOS Installers - PCrisk Threat Analysis](https://www.pcrisk.es/guias-de-desinfeccion/12975-hz-rat-mac)
