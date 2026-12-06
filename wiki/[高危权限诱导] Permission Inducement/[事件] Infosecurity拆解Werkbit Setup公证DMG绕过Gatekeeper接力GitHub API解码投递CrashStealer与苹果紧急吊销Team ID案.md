---
title: "[事件] Infosecurity拆解Werkbit Setup公证DMG绕过Gatekeeper接力GitHub API解码投递CrashStealer与苹果紧急吊销Team ID案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-112B"
ui_self_check: "受害者下载带真实购买的Developer ID与苹果公证票据的“Werkbit Setup”磁盘映像，因大幅减少系统安全拦截弹窗而轻信运行，随后程序静默调GitHub API解码混淆脚本拉取CrashStealer并伪装CrashReporter套密。"
---

# [事件] Infosecurity拆解Werkbit Setup公证DMG绕过Gatekeeper接力GitHub API解码投递CrashStealer与苹果紧急吊销Team ID案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载带真实购买的Developer ID与苹果公证票据的“Werkbit Setup”磁盘映像，因大幅减少系统安全拦截弹窗而轻信运行，随后程序静默调GitHub API解码混淆脚本拉取CrashStealer并伪装CrashReporter套密。

## 1. 事件摘要与核心载体
Infosecurity Magazine 专访 Jamf Threat Labs 负责人 Jaron Bradley，深入剖析了商业窃密黑产不惜重金购买正规开发者证书并向苹果公证服务器提交审核以打造**“少弹窗高转化”公证投放器（`Werkbit Setup` DMG）**的攻防经济学。正如 Jaron Bradley 所言，绝大多数普通窃密木马会跳过购买 Apple Developer ID 证书与申请公证（Notarization）的成本门槛，而 `CrashStealer` 背后的运营者专门购置有效证书签署并公证外层 `Werkbit Setup` 磁盘映像，换取的最大红利便是**“受害者双击打开时屏幕上的安全警告弹窗数量大幅减少”**；用户一旦被极具说服力的安装器外观说服运行，程序即调用 GitHub API 拉取并解码一段混淆脚本，由该脚本再下载落地仿冒苹果内建崩溃报告工具的 `CrashStealer` 主载荷窃取密码库与钱包；Jamf 确认涉案 Developer Team ID 后第一时间上报 Apple 完成了紧急证书吊销。

## 2. 端侧交互行为链（4 阶段）
1. **L0 重金购证并过苹果公证打造Werkbit Setup DMG**：攻击者购买合法 Apple Developer ID 签名外层磁盘映像并获取官方公证票据，大幅压缩端侧弹窗阻力。
2. **L1 高仿正规安装器零摩擦穿过Gatekeeper**：受害者打开 `Werkbit Setup` 时因具备有效公证签名几乎无异常拦截，顺畅点击运行。
3. **L2 调GitHub API解码混淆下载器脚本**：外层干净投放器向 GitHub API 请求并解码隐藏脚本，利用合法开发者平台流量掩护二阶段加载。
4. **L4 落地仿冒CrashReporter窃密与Apple紧急吊销**：释放 C++ 编写的 `CrashStealer` 索要开机密码洗劫钥匙串与钱包，直至安全厂商联动 Apple 吊销其 Team ID。

## 3. 权威披露原话与界面诱骗信号
> Jamf Threat Labs 负责人直指公证滥用的核心动机：攻击者愿意承担购买开发者证书与提交苹果公证的成本，换取的正是受害者屏幕上安全警告弹窗的大幅减少，从而成倍放大安装诱导转化率。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：建立针对新近注册 Apple Developer Team ID 签发软件的动态信誉降权机制，对公证外层包内含调用 `api.github.com` 解码执行远端脚本的行为实施拦截。
- **page-tagger（页面打标）**：警惕陌生品牌安装器（如 `Werkbit Setup`）在运行后无实质软件界面却立即唤起第三方崩溃报告程序并索要系统密码的异常流程。
- **HSDR + 3B Agent**：实时同步 Apple OCSP / 证书吊销清单（CRL），并对通过公证放行的安装器派生 `curl`/Shell 下载第二个未签名二进制的接力行为实时阻断。

## 5. 权威一手信源
- [New macOS Malware Exploits Legitimate Apple Developer ID & Notarized 'Werkbit Setup' DMG to Deliver CrashStealer via GitHub API - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/macos-malware-apple-crash-reporter/)
