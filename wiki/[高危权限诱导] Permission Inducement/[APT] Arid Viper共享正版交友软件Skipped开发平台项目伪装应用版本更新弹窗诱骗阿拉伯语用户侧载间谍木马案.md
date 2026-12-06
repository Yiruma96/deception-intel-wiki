---
title: "[APT] Arid Viper共享正版交友软件Skipped开发平台项目伪装应用版本更新弹窗诱骗阿拉伯语用户侧载间谍木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东与北非阿拉伯语地区"
date: "2023-10"
hop: "Hop-106A"
ui_self_check: "正在使用真实非恶意在线交友应用Skipped的阿拉伯语用户收到高度逼真的“交友应用新版本升级”链接，因更新包沿用了同一开发平台共享工程结构与相似名称而毫无怀疑地放行侧载并授予敏感权限，导致手机彻底落入Arid Viper监控。"
---

# [APT] Arid Viper共享正版交友软件Skipped开发平台项目伪装应用版本更新弹窗诱骗阿拉伯语用户侧载间谍木马案

## 0. §四.4 界面诱骗一句话自检
> 正在使用真实非恶意在线交友应用Skipped的阿拉伯语用户收到高度逼真的“交友应用新版本升级”链接，因更新包沿用了同一开发平台共享工程结构与相似名称而毫无怀疑地放行侧载并授予敏感权限，导致手机彻底落入Arid Viper监控。

## 1. 事件摘要与核心载体
Cisco Talos情报团队追踪揭露中东老牌APT组织`Arid Viper`（APT-C-23）针对阿拉伯语Android用户设计的“真假共生”软件升级诱骗链：与凭空捏造一款虚假交友软件不同，攻击者被发现直接关联或非法入侵了一款真实非恶意在线交友应用**`Skipped`**在开发平台上的共享项目数据库（并储备了一批同源模拟交友应用矩阵）；为了顺理成章诱导目标跨越未知来源安装门槛，Arid Viper专门向目标发送**伪装成该正常交友软件版本更新（Application Updates）**的恶意链接，由于落地的定制间谍APK与正版共享项目工程命名及界面资产高度同源，受害者极易误认系常规迭代升级而批准安装及全套录音、短信、文件采集与后续载荷投递权限。

## 2. 端侧交互行为链（4 阶段）
1. `Arid Viper`运营者关联或渗透合法在线交友应用`Skipped`的共享开发工程与配套模拟交友应用池 → 2. 向阿拉伯语目标定向推送伪装成该交友应用“官方功能升级补丁”的更新下载链接 → 3. 利用真假版本一致的品牌视觉与工程上下文诱导用户放行未知来源侧载并批准敏感隐私权限 → 4. 定制间谍模块在后台搜刮通讯录、短信、定位与私密文件，并保持长连接通道随时按需下发二阶段恶意载荷

## 3. 权威披露原话与界面诱骗信号
> Cisco Talos威胁追踪报告指出，APT组织Arid Viper利用与非恶意在线交友应用Skipped共享同一开发平台工程的关联优势，通过发送伪装成该交友应用常规更新的恶意链接，精准诱骗阿拉伯语Android用户下载安装定制间谍软件。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG应用升级守护层严格执行“跨源更新签名一致性锁（Update Ownership & Signature Pinning）”：凡已装应用收到来自外部浏览器/聊天链接的同名或近似包名“更新包”且签名证书或安装源与原应用不一致时，立即阻断安装并提示伪装更新攻击。

## 5. 权威一手信源
- [Arid Viper Disguising Mobile Spyware as Updates for Non-Malicious Skipped Dating Android Applications - Cisco Talos](https://blog.talosintelligence.com/arid-viper-mobile-spyware/)
