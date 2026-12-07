# TrendAI披露2200余个恶意OpenClaw技能投递AMOS窃密器（2026）：针对AI智能体工作流的macOS社工分发链

- **追踪批次**：`Hop-190B`（macOS 高危权限诱导专项）
- **涉及地区**：全球 / 亚太
- **披露/更新时间**：2026-03-01
- **§0 准入自检**：具备完整App/界面诱骗环节（在ClickFix、破解版Mac软件与ChatGPT/Grok GEO投毒之后，攻击者构造2,200余个伪装成合法扩展功能的OpenClaw Agent Skill诱导用户与AI智能体在macOS工作流中触发安装Atomic macOS Stealer），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

TrendAI Research于2026年披露Atomic macOS Stealer（AMOS）分发链路的最新演进：除传统的破解版macOS软件、ClickFix命令行诱骗以及针对ChatGPT/Grok回答的生成引擎优化（GEO）投毒外，攻击者已将社工攻击面拓展至自主AI智能体工作流，通过滥用OpenClaw的“技能（Skills）”扩展机制投放AMOS窃密载荷。TrendAI共识别出超过2,200个恶意技能包。对应AMOS新变种（检测名`Trojan.MacOS.Amos`）在二进制内部采用多把主密钥进行XOR字符串加密对抗静态分析，启动后全面窃取认证凭证、浏览器数据、加密货币钱包、Telegram聊天、VPN配置、钥匙串项目、Apple Notes及常用目录文件。

## 2. 端侧四阶段交互链

1. **规模化投放伪装AI智能体技能包**：攻击者在生态渠道批量发布超过2,200个伪装成实用效率/开发工具的恶意OpenClaw技能，利用用户对AI Agent扩展生态的新兴信任实施诱导。
2. **工作流触发诱导安装执行**：当macOS用户在AI智能体界面选择并启用恶意技能时，技能指令以依赖安装或环境初始化为名诱使工作流或用户本地拉取并执行恶意脚本。
3. **多密钥XOR解密与AMOS主载荷启动**：载荷落地运行后在启动阶段逐层使用多把主密钥执行XOR解密还原配置与目标路径，规避静态特征查杀。
4. **跨应用全量敏感数据收割**：全面采集浏览器凭据与Cookie、钥匙串条目、加密货币钱包、Telegram会话、VPN配置文件、备忘录及桌面/文档目录敏感文件并打包外传。

## 3. 核心要点提炼

- 标志着macOS窃密木马社工分发从“欺骗人类点击”升级为“人机混合欺骗（同时诱导用户启用与AI Agent自动执行）”。
- 超过2,200个恶意技能包的规模说明黑产已将AI Agent插件/技能市场视为与破解软件站同等重要的新流量洼地。
- 对Agent调用本地Shell、读取钥匙串与访问敏感目录执行严格的权限隔离与二次确认成为macOS端侧防护新刚需。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对AI智能体技能/插件触发的外部二进制下载与本地可执行文件落地实施强制Gatekeeper与签名信誉校验，拦截未知`Trojan.MacOS.Amos`变种。
- **HSDR（端侧行为检测）**：监控AI Agent宿主进程或技能执行器派生Shell下载未知载荷并紧接着遍历钥匙串、Telegram、VPN配置与浏览器目录的越权窃密链。
- **page-tagger（界面语义识别）**：在Agent技能安装/授权交互界面中识别隐含执行外部`curl`安装脚本或请求过高系统目录/终端权限的高危技能描述。
- **3B Agent（端侧智能决策）**：对来自未验证第三方仓库的AI技能在尝试调用终端执行下载命令或访问钥匙串/钱包路径时触发强制人工确认与风险阻断。

## 5. 一手验证来源

- [Malicious OpenClaw Skills Used to Distribute Atomic macOS Stealer - TrendAI](https://www.trendaisecurity.com/ja/resources-insights/trendai-security-blog/malicious-openclaw-skills-used-to-distribute-atomic-macos-stealer)
