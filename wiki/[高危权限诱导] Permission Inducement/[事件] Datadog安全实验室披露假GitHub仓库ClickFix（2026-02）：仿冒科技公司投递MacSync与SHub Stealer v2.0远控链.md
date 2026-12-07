# [事件] Datadog 安全实验室披露假 GitHub 仓库 ClickFix（2026-02）：仿冒科技公司投递 MacSync 与 `SHub Stealer v2.0` 远控链

- **追踪批次**：`Hop-188B`
- **涉及地区**：全球（macOS 研发人员与科技企业终端，正扩展至 Windows）
- **披露/更新时间**：2026-02-21
- **§0 准入自检**：符合 §0：Datadog Security Labs 披露攻击者搭建仿冒知名科技公司的虚假 GitHub 仓库，利用 ClickFix 社工指令诱导 macOS 受害者手动安装并迭代投递 MacSync 与新增持久化及远控能力的 `SHub Stealer v2.0`，全程伴随动态反分析与感染追踪。

## 1. 机制与诱骗面综述

2026 年 2 月，Datadog Security Labs 发布深度研究《Tech impersonators: ClickFix and MacOS infostealers》，揭露一起将 Windows 经典 ClickFix 手法成功跨平台移植至 macOS 研发与科技受众的持续活跃战役。攻击者批量创建仿冒正规科技企业的虚假 GitHub 仓库，以开源工具或官方修复包安装步骤为幌子实施 ClickFix 社工诱骗，诱导受害者在本地终端执行安装命令；除持续迭代投递 MacSync 窃密木马（并显现向 Windows 扩展迹象）外，研究团队还捕获了全新变种 `SHub Stealer v2.0`——在传统浏览器/钥匙串窃密之上大幅新增了持久化驻留与远程访问控制（RAT）能力，并配备动态反分析与感染结果回传追踪。

## 2. 端侧四阶段交互链

1. **入口伪装（仿冒科技公司虚假 GitHub 仓库）**：利用研发人员对 `github.com` 开源托管平台的天然信任，搭建高仿科技公司组织主页与工具仓库。
2. **ClickFix 终端安装指令诱骗**：在仓库 README 或伪造故障排查说明中嵌入 ClickFix 风格单行安装命令，诱使 macOS 访客复制并在 Terminal 执行，绕过 Gatekeeper 下载检查。
3. **动态反分析与双窃密家族落地（MacSync / `SHub Stealer v2.0`）**：载荷执行动态反沙箱与反研究校验并向攻击者回传感染状态，随后部署持续迭代的 MacSync 或升级版 `SHub Stealer v2.0`。
4. **凭据收割叠加持久化与远程访问**：不仅窃取本地浏览器会话、钥匙串与开发凭据，新版 `SHub Stealer v2.0` 更在终端植入持久化与远控模块实现长期控制。

## 3. 核心要点提炼

- **虚假 GitHub 仓库成为狙击 macOS 研发群体的高信任 ClickFix 载体**：合法域名 + 开源 README 语境极大弱化用户对单行 `curl | sh` 安装命令的戒备。
- **`SHub Stealer v2.0` 标志 macOS 窃密木马向“持久化 + RAT 远控”全面演进**：不再是一次性偷完即走，而是转化为长期驻留企业内网的跳板。
- **动态感染追踪与反分析显示高度成熟的商业化运营水平**：同期并出现跨 macOS 与 Windows 双端扩展趋势。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：审计并限制开发机直接从非官方认证 GitHub 组织执行未经审查的一键管道安装脚本，同步更新 MacSync 与 `SHub Stealer v2.0` 静态及网络指标。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控浏览器访问 GitHub 陌生仓库后短时间内 Terminal 执行混淆管道命令、写入 LaunchAgents 持久化或批量读取 Keychain 与浏览器目录。
- **page-tagger（端侧界面意图分类）**：在浏览器渲染 GitHub README 或科技支持页时，精准识别诱导复制 Base64/高熵混淆单行终端命令的 ClickFix 陷阱块。
- **3B Agent（端侧多模态语义研判）**：核验 GitHub 仓库创建年龄、官方认证标识与单行安装命令解码后的真实外联地址，发现假冒科技公司投毒仓库即刻阻断执行。

## 5. 一手验证来源

- [Tech impersonators: ClickFix and MacOS infostealers - Datadog Security Labs](https://securitylabs.datadoghq.com/articles/tech-impersonators-clickfix-and-macos-infostealers/)
