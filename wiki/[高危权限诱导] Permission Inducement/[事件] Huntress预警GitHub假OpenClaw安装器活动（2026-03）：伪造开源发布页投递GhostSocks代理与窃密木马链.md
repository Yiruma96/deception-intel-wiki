# Huntress预警GitHub假OpenClaw安装器活动（2026-03）：伪造开源发布页投递GhostSocks代理与窃密木马链

- **追踪批次**：`Hop-192B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-03-04
- **§0 准入自检**：具备完整App/界面诱骗环节（攻击者在GitHub托管高仿OpenClaw开源项目发布页与假安装器，利用开发者对GitHub可信域名的信任诱导下载运行，部署GhostSocks代理与信息窃取木马并定向收割OpenClaw配置文件中的密码与API密钥），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Huntress于2026年3月发布预警，披露攻击者在GitHub平台上批量搭建仿冒热门AI工具`OpenClaw`的虚假开源仓库与假安装器发布页，借GitHub官方域名的天然信誉诱导开发者与Mac/跨平台用户下载运行。假安装器在受害终端同时部署住宅代理木马`GhostSocks`与信息窃取木马；除窃取常规浏览器凭证与加密钱包外，窃密载荷还专门瞄准受害者本地合法OpenClaw配置文件中存储的账号密码、API令牌等高价值机密信息，警示“托管在GitHub上的发行包绝不等于可信软件”。

## 2. 端侧四阶段交互链

1. **GitHub高仿开源仓库与Release页伪装**：攻击者利用搜索引擎与社媒引流，将受害者导向托管在真实`github.com`域名下的假OpenClaw仓库与安装器下载页。
2. **开发者信任背书诱导下载执行**：受害者看到熟悉的GitHub Releases界面与安装指引，放松警惕下载并执行伪装安装器（或按README运行安装脚本）。
3. **静默植入GhostSocks与信息窃取木马**：假安装器在后台同时释放并持久化运行`GhostSocks`代理模块（将受害主机变为恶意代理出口）与窃密组件。
4. **定向收割OpenClaw配置与API密钥**：除浏览器与凭据外，专项搜刮本地OpenClaw配置目录中的明文密码、API密钥及云端令牌并回传攻击者。

## 3. 核心要点提炼

- 精准利用AI开发者生态热潮，形成“仿冒热门AI工具安装器 + 反向窃取该工具自身敏感API配置”的双重打击。
- 依托GitHub等合法代码托管平台绕过企业域名信誉拦截，大幅提升端侧下载与运行的转化率。
- 同时捆绑`GhostSocks`代理木马与窃密器，实现“凭据盗取 + 设备网络出口变现”的复合利用。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对从GitHub非官方认证组织下载的未公证安装器与二进制包强制执行Gatekeeper与签名组织核验，阻断假OpenClaw载荷落地。
- **HSDR（端侧行为检测）**：监控新装第三方应用在后台建立长连SOCKS代理隧道（`GhostSocks`特征）并同步读取`~/.openclaw`、浏览器凭据与API密钥配置文件的复合行为。
- **page-tagger（界面语义识别）**：识别仿冒开源项目仓库（新注册账号、星标异常、下载外链指向非官方Release或可疑安装命令）的风险特征并向开发者预警。
- **3B Agent（端侧智能决策）**：在用户运行来自非官方GitHub仓库的安装器前提示核对官方组织签名与SHA-256校验和，发现进程读取AI工具API配置文件时实时阻断。

## 5. 一手验证来源

- [How Fake OpenClaw Installers Spread GhostSocks Malware - Huntress](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer)
