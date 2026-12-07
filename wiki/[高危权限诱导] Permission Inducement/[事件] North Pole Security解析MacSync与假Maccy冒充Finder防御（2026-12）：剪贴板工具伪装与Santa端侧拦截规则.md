# [事件] North Pole Security 解析 MacSync 与假 Maccy 冒充 Finder 防御（2026-12）：剪贴板工具伪装与 Santa 端侧拦截规则

- **追踪批次**：`Hop-188B`
- **涉及地区**：全球（macOS 效率工具与企业 Santa 防护生态）
- **披露/更新时间**：2026-12-06
- **§0 准入自检**：符合 §0：North Pole Security Santa Advent 2026 Day 6 专题披露 MacSync 与仿冒热门 macOS 开源剪贴板管理工具 Maccy 的恶意载荷如何伪装为系统原生 Finder（访达）以迷惑用户授权并规避排查，提供针对假 Finder 伪装的 Santa 端侧拦截实践。

## 1. 机制与诱骗面综述

2026 年 12 月 6 日，North Pole Security 在 Santa Advent 2026 Day 6 专栏发布《MacSync and fake Maccy posing as Finder》深度防御笔记。分析揭示，针对 macOS 效率用户的 MacSync 窃密战役及仿冒知名开源剪贴板管理工具 `Maccy` 的恶意安装包，正广泛采用“冒充苹果原生 `Finder`（访达）”的端侧伪装策略——不仅在进程/应用名称与图标上高仿系统最核心的文件管理器以降低用户面对密码弹窗或隐私权限请求时的怀疑，还企图混迹于日常系统进程中躲避安全管理员巡检；通过 Santa 平台二进制校验与执行白名单规则，可精准揭穿所有非苹果官方路径与非 Platform Binary 的假 Finder 伪装体。

## 2. 端侧四阶段交互链

1. **入口诱骗（仿冒热门开源工具 `Maccy` 下载页）**：攻击者瞄准搜索免费开源剪贴板管理工具 `Maccy` 的 macOS 用户，通过 SEO 钓鱼站或恶意广告诱导下载伪装安装包或执行安装命令。
2. **高信任系统伪装（冒充原生 `Finder` 图标与身份）**：载荷落地后将恶意应用或辅助进程伪装为苹果系统原生 `Finder`（使用访达图标与名称），掩盖异常后台运行痕迹。
3. **借“Finder”外衣降低假密码框与 TCC 授权戒心**：当恶意程序触发仿冒系统密码输入窗或请求桌面/文稿/辅助功能等敏感权限时，普通用户极易误以为是系统自带 Finder 的正常需求而放行。
4. **Santa 平台二进制与路径强校验拦截**：真正的 macOS Finder 必位于 `/System/Library/CoreServices/Finder.app` 且为 Apple Platform Binary；任何位于用户目录或 `/tmp`、缺乏苹果平台签名却自称 Finder 的执行体均会被 Santa 即刻拦截。

## 3. 核心要点提炼

- **热门开源小工具（如 Maccy）成为高转化 macOS 窃密新外衣**：紧盯日常高频效率工具搜索流量，精准覆盖研发与办公群体。
- **冒充系统核心组件 `Finder` 极具弹窗欺骗力**：用户在心理上极难拒绝“Finder 请求访问文件或输入系统密码”。
- **“路径 + Platform Binary”双锚点彻底粉碎假系统应用伪装**：非 `/System/Library/CoreServices/` 路径且非平台签名的 Finder 一律判定为恶意仿冒。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：通过 Santa/MDM 策略强制阻断所有非 `/System/Library/CoreServices/Finder.app` 路径且非 `IsPlatformBinary` 却使用 `Finder` 名称或伪造 `com.apple.finder` 标识的二进制执行。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控名称含 `Finder` 或仿冒 `Maccy` 的非平台进程拉起密码弹窗、读取 Keychain 或批量访问浏览器凭据目录。
- **page-tagger（端侧界面意图分类）**：在下载阶段校验开源工具 `Maccy` 等下载页是否为官方 GitHub/官网域名，在桌面端对非官方签名进程冒用 Finder 图标弹窗告警。
- **3B Agent（端侧多模态语义研判）**：核验弹窗发起进程是否为真实苹果平台二进制 `/System/Library/CoreServices/Finder.app`，一旦发现冒牌 Finder 索要密码或权限即刻拦截并提示伪装风险。

## 5. 一手验证来源

- [MacSync and fake Maccy posing as Finder | Santa Advent 2026 Day 6 - North Pole Security](https://northpole.security/advent/2026/6)
