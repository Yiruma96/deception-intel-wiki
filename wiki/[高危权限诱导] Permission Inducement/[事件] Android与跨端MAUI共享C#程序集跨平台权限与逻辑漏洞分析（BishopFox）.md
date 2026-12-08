# [事件] Android与跨端MAUI共享C#程序集跨平台权限与逻辑漏洞分析（BishopFox）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 `.NET MAUI` 跨平台共享 C# 程序集在 Android 与 macOS 间的共性权限与逻辑风险  
> **漏洞/事件标识**：`Bishop Fox — .NET MAUI Cross-Platform Security Analysis` ｜ **公开日期**：2026-09-24 ｜ **采集批次**：`Hop 237A`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Bishop Fox 剖析微软跨平台框架 **.NET MAUI** 在 Android、iOS 与 macOS 上的统一攻击面：由于业务逻辑、网络与存储代码全部收敛于共享 C# 中间语言程序集，攻击者可经由打包解包工具一次性逆向提取 Android 端程序集，即可同时定位跨 Android 与 macOS 双端的鉴权绕过、硬编码凭据与不安全权限桥接漏洞。

## 2. 界面诱骗与交互利用面（§0）
使跨端企业或金融客户端在 Android 与 macOS 端暴露完全一致的业务鉴权与本地存储薄弱环节，放大单点漏洞波及面。

## 3. 端侧行为序列
1. 攻击者从 Android 安装包中提取跨平台 MAUI 应用的共享 C# 程序集并分析业务逻辑与本地权限桥接。
2. 定位共享层中的认证绕过、不安全存储或跨组件调用缺陷。
3. 将同一利用路径同时应用于目标应用的 Android 与 macOS 客户端，实现跨双端越权。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 依托企业统一跨端办公/金融客户端，漏洞一旦定位可在 Android 与 macOS 端同步实施无感越权。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止在跨平台共享程序集中硬编码敏感凭据，各端原生桥接层必须独立实施符合本平台最小权限模型的鉴权校验。 |
| **HSDR（端侧检测响应）** | 监测跨平台桌面与移动客户端在发布版本中暴露未受保护的本地调试桥接或敏感配置明文读取行为。 |
| **page-tagger（界面识别）** | 对基于跨平台框架封装、在双端均索取过度本地文件与系统权限的第三方客户端进行重点审计。 |
| **3B Agent（端侧智能体）** | 结合端侧行为策略分别校验跨平台应用在 Android 与 macOS 端的权限边界，阻断越界调用。 |

## 6. 一手来源与溯源证据
- [Bishop Fox (2026-09-24) — Unified Code, Unified Risks: Uncovering Vulnerabilities in .NET MAUI Applications](https://bishopfox.com/blog/unified-code-unified-risks-uncovering-vulnerabilities-net-maui-applications)
