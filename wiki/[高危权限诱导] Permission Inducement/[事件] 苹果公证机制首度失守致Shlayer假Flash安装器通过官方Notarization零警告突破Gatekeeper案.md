---
title: "[事件] 苹果公证机制首度失守致Shlayer假Flash安装器通过官方Notarization零警告突破Gatekeeper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-08"
hop: "Hop-88A"
ui_self_check: "受害者在网页点击伪造Adobe Flash更新下载磁盘映像双击打开时，因恶意样本已获Apple官方公证（Notarized）而未触发Gatekeeper未验证拦截，直接顺畅打开安装界面劫持HTTPS流量。"
---

# [事件] 苹果公证机制首度失守致Shlayer假Flash安装器通过官方Notarization零警告突破Gatekeeper案

## 0. §四.4 界面诱骗一句话自检
> 受害者在网页点击伪造Adobe Flash更新下载磁盘映像双击打开时，因恶意样本已获Apple官方公证（Notarized）而未触发Gatekeeper未验证拦截，直接顺畅打开安装界面劫持HTTPS流量。

## 1. 事件摘要与核心载体
安全研究员Peter Dantini与Patrick Wardle披露首例恶意软件骗过Apple官方自动化公证（Notarization）审查在野分发的重大事件：头号macOS威胁家族Shlayer伪装成Adobe Flash Player安装器提交并通过了苹果公证签名，使得最新macOS Catalina系统内置的Gatekeeper完全放行该恶意磁盘映像应用，用户双击后无需右键绕过即可执行脚本植入本地HTTPS流量拦截与搜索广告替换载荷。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者使用虚假开发者账号将伪装Adobe Flash更新包的Shlayer加载器提交通过Apple公证 → 2. 恶意广告与过期域名重定向诱导Mac用户下载携带有效公证票据的假Flash磁盘映像 → 3. 用户双击安装图标时Gatekeeper验证公证通过而零阻拦放行伪装更新向导界面 → 4. 脚本诱导输入密码部署本地中间人代理证书解密篡改HTTPS网页搜索结果谋取广告暴利

## 3. 权威披露原话与界面诱骗信号
> Peter Dantini and Patrick Wardle found a malware campaign disguised as an Adobe Flash installer whose Shlayer code was inadvertently notarized by Apple, allowing it to bypass Gatekeeper and run unhindered on the latest versions of macOS.

## 4. 3B Agent 端侧防御与检测要点
不能将Gatekeeper公证通过等同于无害软件，必须结合SG + page-tagger拦截任何伪装Flash更新向导的磁盘映像及启动后调用curl拉取二阶段加密脚本的行为。

## 5. 权威一手信源
- [Apple mistakenly notarized widely used Shlayer fake Flash malware to run on Macs](https://techcrunch.com/2020/08/31/apple-notarized-mac-malware/)
