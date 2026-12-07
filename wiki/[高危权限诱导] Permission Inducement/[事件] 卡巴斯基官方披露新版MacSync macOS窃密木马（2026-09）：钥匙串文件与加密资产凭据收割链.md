# [事件] 卡巴斯基官方披露新版 MacSync macOS 窃密木马（2026-09）：钥匙串文件与加密资产凭据收割链

- **追踪批次**：`Hop-181B`
- **涉及地区**：全球（macOS 桌面与加密货币用户）
- **披露/更新时间**：2026-09-16
- **§0 准入自检**：符合 §0：卡巴斯基官方通告披露持续迭代的新版 MacSync macOS 窃密木马，通过桌面端诱骗落地后针对性收割用户凭据、macOS Keychain 文件与加密货币钱包资产。

## 1. 机制与诱骗面综述

2026 年 9 月 16 日，卡巴斯基（Kaspersky）发布官方安全通告，披露针对 macOS 用户的新版 MacSync 信息窃取木马。作为 2025–2026 年在 ClickFix、伪装工具与签名应用投递渠道中高度活跃的商业化 macOS 窃密家族，新版 MacSync 持续强化对端侧核心凭据库的收割能力，重点瞄准受害者本机 macOS Keychain 钥匙串文件、浏览器账户凭据及加密货币钱包资产，反映出 macOS 窃密生态正以高频迭代对抗系统门卫与终端杀软检测。

## 2. 端侧四阶段交互链

1. **入口诱骗（伪装安装器 / ClickFix 落地）**：攻击者借助仿冒 macOS 效率工具、假支持指南或恶意广告诱导受害者在桌面端触发 MacSync 新版载荷执行。
2. **绕过门卫与假弹窗套密**：载荷通过终端执行或滥用签名载体绕过 Gatekeeper 常规拦截，并常配合仿冒系统授权密码弹窗诱导用户输入登录口令。
3. **核心凭据库收割（Keychain + 加密钱包）**：取得执行上下文与口令后，新版 MacSync 精准定位并提取本地 Keychain 钥匙串文件、浏览器保存凭据与多款加密货币钱包敏感数据。
4. **打包加密回传与快速变现**：窃取的钥匙串与加密资产私钥被迅速压缩外传至攻击者基础设施，用于批量盗转链上资产与接管云端账户。

## 3. 核心要点提炼

- **MacSync 家族进入高频版本迭代周期**：卡巴斯基 2026 年 9 月确认的新变种印证该 MaaS 窃密木马持续更新以规避既定静态特征。
- **Keychain 文件与加密钱包仍是 macOS 窃密首要目标**：单次失守即意味着全机保存密码与数字资产私钥同步沦陷。
- **需结合行为监控而非单一静态哈希防御**：针对频繁翻新的 MacSync 变种，必须重点盯防非系统进程读取 Keychain 与钱包目录的行为。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：及时同步新版 MacSync 载荷特征与关联 C2 基础设施指标，强化对仿冒工具安装包与异常签名二进制的静态审查。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 严密监控非系统认证进程访问 `~/Library/Keychains/` 数据库文件、浏览器凭据目录及桌面加密货币钱包配置路径。
- **page-tagger（端侧界面意图分类）**：在浏览器侧拦截伪装 Mac 工具下载页与 ClickFix 终端粘贴诱骗页；在桌面侧识别非 `SecurityAgent` 弹出的假系统密码窗。
- **3B Agent（端侧多模态语义研判）**：关联未知新进程落地、假密码弹窗交互与集中打包读取 Keychain/钱包文件的行为序列，即时判定为 MacSync 窃密并阻断外传。

## 5. 一手验证来源

- [Kaspersky discovers a new version of MacSync malware stealing credentials and crypto from macOS users](https://www.kaspersky.co.uk/about/press-releases/kaspersky-discovers-a-new-version-of-macsync-malware-stealing-credentials-and-crypto-from-macos-users)
