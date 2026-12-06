---
title: "[事件] OSX.Genieo伪装视频解码器更新安装向导骗取管理员密码驻留系统框架并自动化点击钥匙串弹窗案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-08"
hop: "Hop-86B"
ui_self_check: "受害者在视频网站点击缺失解码器更新提示下载安装器，输入系统管理员密码完成安装后浏览器主页被篡改且钥匙串访问确认框被程序瞬间自动点击允许。"
---

# [事件] OSX.Genieo伪装视频解码器更新安装向导骗取管理员密码驻留系统框架并自动化点击钥匙串弹窗案

## 0. §四.4 界面诱骗一句话自检
> 受害者在视频网站点击缺失解码器更新提示下载安装器，输入系统管理员密码完成安装后浏览器主页被篡改且钥匙串访问确认框被程序瞬间自动点击允许。

## 1. 事件摘要与核心载体
OSX.Genieo（及InstallMac）长期伪装成Adobe Flash更新或高清视频解码器安装向导分发，诱导macOS用户在安装界面输入管理员密码提权，向系统级LaunchAgents与动态库目录写入持久化守护进程劫持Safari、Chrome和Firefox全局搜索流量；其进阶变种甚至通过模拟界面交互自动点击macOS Keychain钥匙串权限确认弹窗窃取敏感配置。

## 2. 端侧交互行为链（4 阶段）
1. 视频播放网页提示缺失专用视频解码器插件诱导用户下载伪装更新磁盘映像 → 2. 双击启动仿冒解码器安装向导并在提权弹窗中诱导用户输入本机管理员密码 → 3. 写入系统级LaunchAgents与全局框架强制接管三大浏览器主页、新标签页与搜索结果注入广告 → 4. 高阶变种触发并自动化模拟点击macOS Keychain权限授权提示框在用户无感知下越权访问凭据

## 3. 权威披露原话与界面诱骗信号
> Genieo is often delivered through fake updates or bundled applications, such as installers posing as Adobe Flash updates or video codecs, and more advanced variants have been observed interacting with macOS Keychain data by automating user permission prompts.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严禁任何用户态或第三方守护进程向macOS SecurityAgent钥匙串与TCC授权对话框注入合成点击事件，并审计未授权浏览器扩展与LaunchAgents注入。

## 5. 权威一手信源
- [Genieo macOS Browser Hijacker and Keychain Prompt Automation Technical Breakdown](https://www.iru.com/threats/genieo)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Genieo_SignedAuthKeychain_67279cc2]] — 真实 Objective-See `Genieo (InstallMac).zip` 实测样本（`67279cc27e12`），持有有效苹果开发者证书 `Amir Kanter (N7S5HMZ5Z9)`（`com.amirk.AppAK`），借视频解码器安装向导诱导管理员提权（`AuthorizationExecuteWithPrivileges`），驻留后直接调用钥匙串接口读取凭据并劫持 Gmail/浏览器。
