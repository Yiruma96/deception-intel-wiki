# Rapid7披露Operation ASTERIX语音社工加密盗币链（2026-08）：电话诱导安装仿冒Trezor与Ledger macOS假钱包App

- **追踪批次**：`Hop-196B`（macOS 高危权限诱导专项）
- **涉及地区**：全球（加密货币持有者）
- **披露/更新时间**：2026-08-17
- **§0 准入自检**：具备完整App/界面诱骗环节（Operation ASTERIX将电话语音社工Vishing与仿冒硬件/桌面钱包应用结合，诱导目标在macOS与Windows上下载安装高仿Trezor Suite、Ledger Live与Exodus假钱包App窃取助记词与资金），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Rapid7于2026年8月披露代号为“Operation ASTERIX”的工业化加密货币欺诈流水线。该行动将精准电话语音社工（Vishing）、高仿钓鱼站点与定制假桌面钱包应用深度串联：诈骗分子冒充交易所或硬件钱包官方客服致电目标，以“账户异常/固件安全升级/资产迁移”为由制造恐慌，手把手引导受害者在macOS（及Windows）设备上下载安装高度逼真的仿冒`Trezor Suite`、`Ledger Live`或`Exodus`客户端。假钱包应用打开后精准复刻官方资产同步与恢复流程，诱导用户输入12/24位助记词或执行恶意签名，瞬时清空链上资产。

## 2. 端侧四阶段交互链

1. **精准Vishing电话社工制造安全恐慌**：诈骗分子致电加密资产持有者，冒充交易所或硬件钱包风控人员宣称账户遭未授权访问，需立即升级客户端保护资产。
2. **通话指导下载仿冒macOS钱包安装包**：在电话全程催促下，受害者访问攻击者提供的钓鱼下载链接，获取伪装成`Trezor Suite`、`Ledger Live`或`Exodus`的macOS假App。
3. **语音诱导绕过Gatekeeper安装并启动**：若系统弹出未识别开发者提示，假客服以“官方紧急修复版未及同步商店签名”为由指导受害者手动放行运行。
4. **高仿钱包恢复界面收割助记词并清账**：假钱包界面弹出“钱包数据同步异常，请输入助记词恢复访问”提示，受害者录入助记词后攻击者立即异地导入钱包转空资产。

## 3. 核心要点提炼

- “实时Vishing电话催促 + 定制macOS高仿桌面钱包App（Trezor/Ledger/Exodus）”是绕过硬件钱包物理隔离防线的最致命社工组合。
- 覆盖三大主流硬件与软件钱包品牌，且假App本身外观与真品几乎一致，受害者在通话压力下极难核对数字签名。
- 端侧对非官方Apple Developer ID签名的钱包品牌App实施启动前强阻断，并向用户高亮提示“硬件钱包客户端绝不会在电脑端索要助记词”。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：建立主流加密钱包（Ledger Live、Trezor Suite、Exodus）官方Developer Team ID白名单，对应用名/图标命中上述品牌但签名不匹配的macOS包强制阻断运行。
- **HSDR（端侧行为检测）**：监控非官方签名钱包进程启动后向非常规域名POST外发文本数据或覆盖替换`/Applications/`下正版钱包App的异常行为。
- **page-tagger（界面语义识别）**：识别桌面端假钱包界面中弹出“恢复/同步钱包请输入12或24词助记词（Seed Phrase）”的高危盗币表单。
- **3B Agent（端侧智能决策）**：一旦检测到未验证签名的钱包应用启动或界面索要助记词，立即弹出红色全屏防诈拦截提醒并阻断输入提交。

## 5. 一手验证来源

- [Operation ASTERIX: Anatomy of a Crypto Fraud Pipeline - Rapid7](https://www.rapid7.com/blog/post/tr-operation-asterix-crypto-fraud-vishing-phishing/)
