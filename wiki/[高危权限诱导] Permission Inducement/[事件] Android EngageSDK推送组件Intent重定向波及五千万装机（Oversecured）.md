# [事件] Android EngageSDK推送组件Intent重定向波及五千万装机（Oversecured）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 EngageSDK 推送组件 Intent 重定向波及 5,000 万装机与 3,000 万加密钱包  
> **漏洞/事件标识**：`Oversecured / Microsoft — EngageSDK Intent Redirection` ｜ **公开日期**：2026-06-01 ｜ **采集批次**：`Hop 234A`（`v9.4.0`）

## 1. 核心机制与权限边界绕过分析
Oversecured 复盘微软 2026 年 4 月披露的 **EngageLab EngageSDK**（`< 5.2.1`）高危 Intent 重定向供应链漏洞：该推送 SDK 集成于超 5,000 万装机量的 Android 应用（含超 3,000 万加密钱包装机），同机低权限恶意应用可伪造被 SDK 误信为内部来源的 Intent，突破沙箱窃取宿主私有数据、认证令牌与钱包凭据。

## 2. 界面诱骗与交互利用面（§0）
借由用户早已信任并授权的头部加密钱包及商业 App 内部推送组件完成跨应用权限代理，全程无新增系统弹窗。

## 3. 端侧行为序列
1. 低权限恶意应用驻留终端后探测同机已安装且集成旧版 EngageSDK 的钱包或商业应用。
2. 向目标应用暴露的 SDK 组件投递构造的外部 Intent，诱导 SDK 将其作为内部可信意图转发。
3. 借宿主钱包应用上下文越权读取私有配置、认证令牌或敏感资产数据。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 应用自身零敏感权限索取，完全借同机正规加密钱包与大厂 App 的供应链 SDK 缺口静默窃密。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 升级 EngageSDK 至 `5.2.1+`，对所有第三方 SDK 引入的导出组件实施最小暴露审计与来源签名校验。 |
| **HSDR（端侧检测响应）** | 监测低权限应用高频向同机加密钱包及金融应用内嵌推送 SDK 组件发送异常跨进程 Intent。 |
| **page-tagger（界面识别）** | 对表面零权限但持续枚举本机加密钱包包名并发起异常跨应用调用的可疑工具进行风险预警。 |
| **3B Agent（端侧智能体）** | 拦截非同源应用借第三方推送 SDK 代理访问高敏钱包应用内部私有组件与文件句柄。 |

## 6. 一手来源与溯源证据
- [Oversecured (2026-06-01) — SDK Security in Mobile Apps: EngageSDK Intent Redirection Across 50M Installs](https://oversecured.com/blog/blog-sdk-security-mobile-apps)
