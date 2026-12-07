# Cleafy披露土耳其DroidBot银行木马MaaS（2024-12）：B4A框架仿冒安全与谷歌服务App诱导无障碍截获TAN链

- **追踪批次**：`Hop-195A`（Android 高危权限诱导专项）
- **涉及地区**：欧洲（德/法/意/英/西/葡）、土耳其与拉美
- **披露/更新时间**：2024-12-04
- **§0 准入自检**：具备完整App/界面诱骗环节（DroidBot基于B4A框架开发，仿冒通用安全软件、Google服务或主流银行App通过社工侧载分发，在安装初始阶段即诱导开启Android无障碍服务并截获银行TAN交易验证码实施端侧欺诈），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Cleafy Labs于2024年12月披露由土耳其背景团伙以商业化MaaS模式运营的Android银行木马家族`DroidBot`（自2024年中起活跃，定向覆盖德国、法国、意大利、土耳其、英国、西班牙、葡萄牙，并向拉丁美洲扩张）。该木马采用在巴西银行木马（如Brata、CopyBara）中常见的`B4A`（Basic4Android）框架编写，借社工侧载伪装成安全防护工具、Google系统服务或知名零售银行App。安装初期即重点诱导用户授予Android无障碍服务（Accessibility Service）权限，随后开启双通道C2通信、实时截获银行交易认证码（TAN）短信并实施端侧金融欺诈（ODF）。

## 2. 端侧四阶段交互链

1. **伪装安全软件与Google服务侧载分发**：攻击者通过钓鱼站点与社工链接将伪装成杀毒安全工具、Google服务组件或主流银行App的`DroidBot` APK诱骗侧载至受害者手机。
2. **安装初期引导开启无障碍服务**：首次启动后立即弹出仿冒系统配置引导框，以“启用安全防护/同步银行服务”为名诱导用户授予Accessibility Service权限。
3. **实时截获TAN交易验证码与敏感信息**：获权后全面监控短信收件箱中的银行交易认证码（TAN）与通知内容，同时结合无障碍采集前台金融操作数据。
4. **双通道远控与端侧欺诈转账**：通过双通道C2回传窃密信息并在受感染设备上直接执行端侧欺诈（On-Device Fraud）完成资金转移。

## 3. 核心要点提炼

- 横跨欧洲七国（德/法/意/土/英/西/葡）及拉美零售银行生态，印证土耳其背景MaaS跨区域扩张趋势。
- 复用`B4A`跨框架开发特征与CopyBara/Brata一脉相承，在静态特征与打包结构上区别于常规Java/Kotlin木马。
- 仿冒“安全软件/Google服务”并在启动第一时间索取无障碍权限是该家族最典型的端侧识别锚点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非官方应用商店下载、采用`B4A`框架封装却伪装成Google系统服务或知名安全/银行应用的侧载APK直接拦截。
- **HSDR（端侧行为检测）**：建立“侧载`B4A`特征App -> 首次启动即跳转无障碍设置页 -> 获权后读取含TAN字样银行短信并外传双通道C2”的联动告警。
- **page-tagger（界面语义识别）**：识别仿冒Google Play Services或手机安全管家界面中强制引导开启无障碍开关的社工提示页。
- **3B Agent（端侧智能决策）**：发现宣称为“Google服务”或“银行安全组件”的侧载App索取无障碍权限时强制阻断并向用户揭示仿冒风险。

## 5. 一手验证来源

- [DroidBot: Insights from a new Turkish MaaS fraud operation - Cleafy Labs](https://www.cleafy.com/cleafy-labs/droidbot-insights-from-a-new-turkish-maas-fraud-operation)
