# [事件] Group-IB 深度披露 GoldFactory 亚太欺诈矩阵（2025-12）：篡改银行 App、Gigaflower 新变种与跨端收割链

- **追踪批次**：`Hop-188A`
- **涉及地区**：亚太地区（APAC，跨 Android 与 iOS 移动银行生态）
- **披露/更新时间**：2025-12-03
- **§0 准入自检**：符合 §0：Group-IB 深度追踪 GoldFactory 团伙在亚太地区同时瞄准 Android 与 iOS 的演进体系，涵盖篡改版银行 App（modified banking apps）、新变种 Gigaflower、SkyHook 与共享黑产基础设施，并系统输出 Group-IB Fraud Matrix 端侧战术图谱。

## 1. 机制与诱骗面综述

2025 年 12 月 3 日，Group-IB 发布《Hook for Gold》深度欺诈情报报告，全景复盘 GoldFactory 团伙在亚太地区（APAC）横跨 Android 与 iOS 的持续演进。报告指出，该单一幕后团伙在传统 Gigabud/GoldDigger 远控木马基础上，进一步衍生出新变种 `Gigaflower`、重打包篡改版正版银行客户端以及多家族共享的诈骗基础设施，将社会工程诱骗、端侧高危权限接管与定制金融欺诈工具深度整合，并据此提炼出面向银行与终端安全团队的 Group-IB Fraud Matrix 战术框架。

## 2. 端侧四阶段交互链

1. **入口诱骗（跨 Android/iOS 仿冒与篡改银行包分发）**：团伙借区域共享钓鱼基础设施分发高仿政务/金融应用及被二次篡改植入恶意逻辑的银行客户端。
2. **高危权限与会话接管（Gigabud / Gigaflower / SkyHook）**：Android 端诱导开启无障碍服务与覆盖层权限控制真机；iOS 端同步配合描述文件或企业签名诱导落地窃取生物与账户数据。
3. **篡改银行客户端与多家族协同窃密**：直接借重打包篡改的银行 App 或动态注入覆盖页收集网银凭据、OTP 验证码与面部/身份核验信息。
4. **共享基础设施规模化变现**：多款木马变种共用后端控制面与资金洗白网络，实现跨国多银行高效收割。

## 3. 核心要点提炼

- **单一团伙（GoldFactory）工业化运营多家族跨端木马矩阵**：同时维护 Gigabud、Gigaflower、GoldDigger 与篡改银行 App，显著摊薄研发与运维成本。
- **重打包篡改银行客户端（Modified Banking Apps）与传统覆盖木马并轨**：既可诱导开启无障碍远控，也可直接诱导安装被篡改的银行 APK 零门槛截获交易。
- **Group-IB Fraud Matrix 为端云联防提供标准化 TTP 映射**：打通诱骗入口、端侧权限滥用与后端欺诈资金链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立亚太主流银行客户端官方签名证书白名单，严厉拦截重打包篡改版银行 APK，并纳入 `Gigaflower` 与 GoldFactory 共享基础设施特征。
- **HSDR（高危行为动态审计）**：在端侧运行时检测银行 App 签名完整性异常、异常无障碍事件注入及与 GoldFactory 已知 C2 家族特征匹配的出站连接。
- **page-tagger（端侧界面意图分类）**：在下载落地页识别仿冒银行与政务官方更新诱导页，拦截引导侧载重打包银行 APK 的社工话术。
- **3B Agent（端侧多模态语义研判）**：结合应用签名非官方银行颁发与请求高危无障碍/覆盖权限的强冲突特征，即时判定为 GoldFactory 家族木马并阻断安装。

## 5. 一手验证来源

- [Hook for Gold: Inside GoldFactory's Campaign That Turns Apps Into Goldmines - Group-IB](https://www.group-ib.com/blog/turning-apps-into-gold/)
