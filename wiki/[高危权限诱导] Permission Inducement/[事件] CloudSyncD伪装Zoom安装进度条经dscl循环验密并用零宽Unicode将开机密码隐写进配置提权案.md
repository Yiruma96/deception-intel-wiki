---
title: "[事件] CloudSyncD伪装Zoom安装进度条经dscl循环验密并用零宽Unicode将开机密码隐写进配置提权案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-97B"
ui_self_check: "Mac用户挂载Zoom磁盘映像双击app_installer看到“Downloading Zoom...”进度条走动并弹出要求输入密码允许操作的对话框，输对本机密码后木马并不外传钥匙串，而是用零宽字符把密码藏进本地JSON随时调用sudo提权驻留后门。"
---

# [事件] CloudSyncD伪装Zoom安装进度条经dscl循环验密并用零宽Unicode将开机密码隐写进配置提权案

## 0. §四.4 界面诱骗一句话自检
> Mac用户挂载Zoom磁盘映像双击app_installer看到“Downloading Zoom...”进度条走动并弹出要求输入密码允许操作的对话框，输对本机密码后木马并不外传钥匙串，而是用零宽字符把密码藏进本地JSON随时调用sudo提权驻留后门。

## 1. 事件摘要与核心载体
Jamf Threat Labs于2026年9月30日披露手法极为隐蔽的双阶段macOS后门CloudSyncD：受害者挂载伪装Zoom视频会议软件的DMG磁盘映像运行`app_installer`，界面先弹出无真实网络流量的虚假“Downloading Zoom...”动态进度窗营造安装假象，紧接着由Objective-C类`AuthDialog`弹出“Enter your password to allow this.”伪造系统授权框；木马调用`dscl`本地校验直至用户输入正确开机密码，随后既不外传密码也不碰浏览器钥匙串以规避窃密器行为查杀，而是将Base64密码混入随机填充串写入`~/.config/zoom/data.json`的`cache`字段，并用一串零宽Unicode字符编码真实偏移量与长度，供后续阶段随时解码通过`sudo`拉起高频信标后门。

## 2. 端侧交互行为链（4 阶段）
1. 挂载伪装Zoom客户端的磁盘映像运行`app_installer`，展示自行推进的虚假“Downloading Zoom...”进度条麻痹用户 → 2. 弹出`AuthDialog`自绘系统风格授权提示框，调用本机`dscl`接口死循环校验直至捕获真实有效的Mac账户密码 → 3. 生成看似良性的`~/.config/zoom/data.json`配置文件，利用零宽Unicode字符隐写编码随机偏移量将密码藏入`cache`乱码串中 → 4. 当SIP阻断`/dev/fd`无文件内存加载时，读取隐写密码调用`sudo`以root特权落地启动二阶段后门，每8至16秒轮询C2

## 3. 权威披露原话与界面诱骗信号
> Jamf Threat Labs分析指出，伪装Zoom安装器的CloudSyncD通过虚假下载进度窗与AuthDialog弹窗配合dscl死循环骗取真实登录密码后，不向远端外传凭据，而是利用零宽Unicode字符记录随机偏移将密码隐写进本地JSON配置以驱动sudo提权运行后门。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截未获Zoom官方Team ID签名的磁盘映像安装器派生`dscl`验密进程，并检测紧随自绘密码框之后向隐藏点目录写入含零宽Unicode编码字段且随后调用`sudo -S`的本地提权链。

## 5. 权威一手信源
- [CloudSyncD: Two-Stage macOS Backdoor Hidden in Fake Zoom Installer Using Zero-Width Unicode - Jamf Threat Labs](https://www.jamf.com/blog/cloudsyncd-macos-backdoor-fake-zoom-installer/)
