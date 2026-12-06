---
title: "[APT] Acronis TRU追踪朝鲜关联BeaverTail窃密木马伪装MiroTalk.dmg视频会议磁盘映像定向狙击求职Mac开发者案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-07"
hop: "Hop-111B"
ui_self_check: "冒充招聘面试官向求职Mac软件工程师发送“MiroTalk.dmg”视频会议客户端安装包，诱导挂载并打开该仿冒正版视频通话工具的磁盘映像，运行后后台静默部署BeaverTail窃取钱包与开发凭据。"
---

# [APT] Acronis TRU追踪朝鲜关联BeaverTail窃密木马伪装MiroTalk.dmg视频会议磁盘映像定向狙击求职Mac开发者案

## 0. §四.4 界面诱骗一句话自检
> 冒充招聘面试官向求职Mac软件工程师发送“MiroTalk.dmg”视频会议客户端安装包，诱导挂载并打开该仿冒正版视频通话工具的磁盘映像，运行后后台静默部署BeaverTail窃取钱包与开发凭据。

## 1. 事件摘要与核心载体
Acronis 威胁研究单元（TRU）在安全情报摘要中追踪披露了朝鲜关联网络间谍组织针对软件开发者与求职者升级后的 macOS 投递手法：此前主要依托恶意代码仓库与脚本传播的 `BeaverTail` 窃密木马，进一步演进出高度拟真的桌面视频会议磁盘映像载体 **`MiroTalk.dmg`**（精准冒充正版开源视频通话平台 `MiroTalk`）。攻击者在虚假技术面试推进至视频沟通环节时，以“网页端连接受限/需使用专属加密会议客户端”为由，诱导使用 Mac 的求职工程师下载并挂载 `MiroTalk.dmg` 绕过安全防线执行，随即在受害者开发机上部署 `BeaverTail` 搜刮浏览器凭据、加密钱包扩展与企业研发密钥并拉取后续后门。

## 2. 端侧交互行为链（4 阶段）
1. **L0 虚假技术岗位面试建立深度社工信任**：朝鲜关联攻击者以高薪研发岗位招聘官身份与目标软件工程师多轮互动，约定时段开展视频面试。
2. **L1 伪造会议客户端MiroTalk.dmg诱导挂载打开**：临近面试前谎称需安装专用视频软件，发送高仿开源会议工具的 `MiroTalk.dmg` 磁盘映像。
3. **L2 面试紧迫感促使用户手动放行未知应用**：求职者因担心迟到或错失机会，按提示双击或右键放行 `.dmg` 内恶意应用包绕过安全警戒。
4. **L4 静默植入BeaverTail窃取研发与钱包资产**：后台启动 `BeaverTail` 扫荡开发者浏览器保存密码、加密资产钱包并下发远控二阶段组件。

## 3. 权威披露原话与界面诱骗信号
> Acronis TRU 追踪表明，朝鲜求职间谍行动已将 BeaverTail 包装进高仿正版视频通话服务的 MiroTalk.dmg 磁盘映像中，借助面试临场紧迫感精准攻破 Mac 开发者的端侧防御心理。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：对命名为 `MiroTalk.dmg`、`ZoomUpdate.dmg` 等视频会议类磁盘映像核验其开发者签名归属与官方发布哈希，拦截未签名或含 `BeaverTail` JS/Node/Mach-O 特征的安装包。
- **page-tagger（页面打标）**：对陌生招聘沟通中临时发来的非主流官方会议软件 `.dmg` 下载链接弹出“高度疑似朝鲜虚假面试木马诱饵”强警告。
- **HSDR + 3B Agent**：监控视频会议类 `.app` 进程异常读取浏览器 `Login Data`、加密钱包目录（如 MetaMask/Phantom）及拉起外部 Python/Node 远控脚本的行为并立即阻断。

## 5. 权威一手信源
- [Acronis TRU Cybersecurity Digest: North Korean Hackers Delivering Updated BeaverTail macOS Stealer via Fake MiroTalk.dmg - Acronis](https://www.acronis.com/en/tru/posts/msp-cybersecurity-news-digest-july-29-2024/)
