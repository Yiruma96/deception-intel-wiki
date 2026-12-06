---
title: "[事件] KELA暗网情报揭示2025–2026企业Mac占比升至27%、Quark Stealer跨平台兴起与被盗美国企业VPN凭据3500美元挂牌交易案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球与美国"
date: "2025-11"
hop: "Hop-112B"
ui_self_check: "随着中小企业Mac终端占比攀升至27%，AMOS（月租3000美元）与新兴跨平台SaaS化木马Quark Stealer通过诱导安装与假密码框窃取员工钥匙串及企业VPN凭据，单条美国工业企业VPN入口在暗网叫价高达3500美元。"
---

# [事件] KELA暗网情报揭示2025–2026企业Mac占比升至27%、Quark Stealer跨平台兴起与被盗美国企业VPN凭据3500美元挂牌交易案

## 0. §四.4 界面诱骗一句话自检
> 随着中小企业Mac终端占比攀升至27%，AMOS（月租3000美元）与新兴跨平台SaaS化木马Quark Stealer通过诱导安装与假密码框窃取员工钥匙串及企业VPN凭据，单条美国工业企业VPN入口在暗网叫价高达3500美元。

## 1. 事件摘要与核心载体
KELA 网络威胁情报团队发布的《2025 年 macOS 信息窃取恶意软件崛起报告》从地下商业生态与企业横向渗透风险量化了 macOS 端侧权限与密码诱导的严峻后果：统计显示，**macOS 已占据中小企业终端的 `27%`**（较 2024 年的 `24%` 持续上升），大型企业占比约 `15%` 且 `73%` 的 IT 负责人确认过去一年苹果机群规模扩大。伴随高价值目标扩容，地下 MaaS 窃密市场彻底告别小众时代——除月租 `$3,000`、覆盖 `100+` 加密钱包与 Keychain 的标杆木马 `AMOS` 外，采用现代 SaaS 化营销、自带 Telegram 客服与更新日志的跨平台窃密器 **`Quark Stealer`**（同时支持 macOS 与 Windows）快速崛起；KELA 研究员更在地下市场直接截获了源于 Mac 窃密日志的**美国工业企业 VPN 访问权限以 `$3,500` 公开挂牌出售**，印证了一台员工 Mac 失陷即可直接打穿企业云控制台与内网边界。

## 2. 端侧交互行为链（4 阶段）
1. **L0 瞄准占比27%的企业办公Mac高价值目标**：黑产将社工投毒与搜索广告重点投向研发、高管与中小企业高频使用的 macOS 办公终端。
2. **L1–L2 AMOS与Quark Stealer诱导运行与钥匙串夺密**：通过假安装器或终端命令诱骗员工放行执行，弹出系统风格密码框提取 Keychain 与浏览器保存的企业登录态。
3. **L3 完整凭据日志自动化回传与暗网分级定价**：将窃取的云控制台、协作工具与企业 VPN 配置文件打包为“Stealer Logs”流向地下初始访问经纪人（IAB）。
4. **L4 3500美元转售企业VPN入口引爆二次勒索入侵**：初始访问买家直接凭盗取的 macOS VPN 凭据潜入工业企业内网开展横向移动与勒索攻击。

## 3. 权威披露原话与界面诱骗信号
> KELA 暗网监测以真实交易标价揭示了 macOS 窃密潮的商业闭环：从月租 3000 美元的 AMOS 到跨平台 SaaS 化的 Quark Stealer，一台被诱骗交出钥匙串的企业 Mac 足以催生标价 3500 美元的内网 VPN 入侵跳板。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：将新兴跨平台 `Quark Stealer` 及 `AMOS` 变种的 Mach-O/脚本特征、Telegram 外传通道与企业 VPN 客户端配置路径（如 OpenVPN/WireGuard/Cisco AnyConnect）访问纳入高敏规则。
- **page-tagger（页面打标）**：对企业办公网内的 Mac 终端实施下载站、盗版工具与假验证页的强阻断，杜绝员工在绑定公司 VPN 的设备上运行未审批安装器。
- **HSDR + 3B Agent**：对企业 VPN 接入强制绑定硬件证书/设备健康态与 FIDO2 MFA，一旦监测到端侧 Keychain 批量异常读取即刻自动吊销对应用户的 VPN 与云会话。

## 5. 权威一手信源
- [The Rise of macOS Infostealers (2025–2026): 27% SMB Adoption, AMOS, Cross-Platform Quark Stealer & $3,500 Stolen Enterprise VPN Access - KELA](https://www.kelacyber.com/ja/blog/the-rise-of-macos-infostealers-in-2025:-tactics,-trends,-defenses/)
