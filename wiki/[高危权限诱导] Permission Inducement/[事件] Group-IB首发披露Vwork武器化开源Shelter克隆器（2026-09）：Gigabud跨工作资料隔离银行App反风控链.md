# [事件] Group-IB 首发披露 Vwork 武器化开源 Shelter 克隆器（2026-09）：Gigabud 跨工作资料隔离银行 App 反风控链

- **追踪批次**：`Hop-188A`
- **涉及地区**：东南亚、南亚、中东、非洲与拉丁美洲（GoldFactory 跨区域行动）
- **披露/更新时间**：2026-09-09
- **§0 准入自检**：符合 §0：Group-IB 一手首发分析还原 GoldFactory 团伙借仿冒国家航空、税务或政府门户诱导侧载 Gigabud 后，数分钟内追加部署魔改开源克隆工具 Shelter 的 Vwork（将手动管理改造为跨应用 API），将银行 App 克隆进隔离 Android Work Profile 实施实时远控欺诈。

## 1. 机制与诱骗面综述

2026 年 9 月 9 日，Group-IB 首发发布 Vwork 与 Gigabud 协同攻击深度技术报告。研究团队在追踪 GoldFactory 团伙（自 2022 年起活跃于东南亚、南亚、中东、非洲与拉美）期间发现，感染 Gigabud 远控木马的设备往往在短短数分钟内被追加安装一款名为 `Vwork` 的辅助应用。逆向证实 `Vwork` 源自合法开源 Android 工作资料克隆工具 Shelter，但攻击者将其原本仅限机主手动操作的隔离克隆功能改造成可被第三方应用调用的跨进程 API（`Vwork` 本身无独立 C2，完全受 Gigabud 驱动），专门用于把受害者的正版银行 App 克隆到新建 Android Work Profile 中执行盗刷，借系统隔离割裂病毒告警与金融交易关联。

## 2. 端侧四阶段交互链

1. **入口诱骗（区域定制航司/税务/政府门户侧载）**：GoldFactory 按地区定制高仿真国家航空、税务局或政务服务诱饵，诱导受害者侧载安装 Gigabud 远控木马。
2. **核心权限获取与实时远控建立**：安装后诱导授予无障碍与悬浮窗等高危权限，操作员建立真机实时远控会话并窃取网银与设备凭据。
3. **数分钟内追加部署 `Vwork` 并 API 驱动克隆**：Gigabud 远程安装魔改自 Shelter 的 `Vwork`，直接调用其暴露的跨应用 API 自动创建 Android Work Profile 并将目标银行 App 克隆进隔离空间。
4. **跨隔离区隐蔽交易与反风控逃逸**：操作员在新建工作资料的克隆银行 App 中发起转账，使个人资料侧的安全告警与交易风控彻底脱节。

## 3. 核心要点提炼

- **首次证实开源工具 Shelter 被定向武器化为银行木马插件**：通过剥离人工交互约束并暴露跨进程控制 API，将合法隐私隔离软件变为反欺诈绕过利器。
- **感染后分钟级自动衔接暴露自动化编排特征**：Gigabud 落地数分钟内即触发 `Vwork` 安装与银行 App 克隆，提供清晰的时间窗口检测锚点。
- **覆盖五大洲的模块化区域诱饵体系**：从泰国起步持续扩张至东南亚、南亚、中东、非洲与拉美。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：比对开源 Shelter 与 `Vwork` 魔改版差异，重点拦截暴露未鉴权跨应用工作资料克隆接口的衍生 APK 及 Gigabud 关联包。
- **HSDR（高危行为动态审计）**：监测终端感染侧载高危权限应用后的短时间窗口内触发 `ACTION_PROVISION_MANAGED_PROFILE` 创建非企业 MDM 工作资料并克隆金融包名。
- **page-tagger（端侧界面意图分类）**：在下载与首启阶段识别仿冒国家航空/税务/政务侧载页及诱导确认创建“工作资料”的系统弹窗。
- **3B Agent（端侧多模态语义研判）**：结合侧载政务伪装应用与分钟级内新建工作资料克隆银行 App 的异常因果，即时判定为 GoldFactory Vwork 欺诈并阻断。

## 5. 一手验证来源

- [Vwork: Weaponized Open-source Software as an Addon for Gigabud - Group-IB](https://www.group-ib.com/blog/vwork-app-cloning-gigabud-goldfactory/)
