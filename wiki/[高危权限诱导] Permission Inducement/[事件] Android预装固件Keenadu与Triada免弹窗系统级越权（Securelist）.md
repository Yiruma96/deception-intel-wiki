# [事件] Android预装固件Keenadu与Triada免弹窗系统级越权（Securelist）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 预装固件与系统应用木马（Keenadu/Triada）免弹窗系统级越权  
> **漏洞/事件标识**：`Kaspersky Securelist — Preinstalled Android Malware (Keenadu & Triada)` ｜ **公开日期**：2026-11-25 ｜ **采集批次**：`Hop 233A`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Kaspersky 披露 2026 年 Android 固件及预装系统应用木马检测量同比暴涨 2.5 倍，其中 **Keenadu** 与 **Triada** 两大家族占受感染设备的 88%。恶意代码直接植入出厂或渠道刷机固件，天生持有系统特权，可在零用户权限弹窗下劫持任意应用、窃取银行卡信息与凭据。

## 2. 界面诱骗与交互利用面（§0）
绕过常规应用安装与运行时授权交互，借出厂预装系统服务身份完全隐身于用户权限管理视图之外。

## 3. 端侧行为序列
1. 受篡改的第三方渠道固件在出厂或二次刷机阶段预埋 Keenadu 或 Triada 系统级后门。
2. 设备首次激活联网后，固件后门在后台静默拉取远控模块并注入目标应用进程。
3. 在全程无系统权限确认弹窗的情况下窃取用户凭据、注入欺诈页面或劫持支付流程。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 依托“全新未拆封低价渠道机/预装系统组件”信任预期，全程无显性权限索取弹窗。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 企业与个人采购应核验官方 Verified Boot 签名链，禁止未经认证的第三方渠道固件接入高敏业务。 |
| **HSDR（端侧检测响应）** | 在端侧执行系统分区完整性基线核验，监测预装系统应用发起异常外联或向金融应用注入代码。 |
| **page-tagger（界面识别）** | 对系统预装组件异常弹出的全屏广告、仿冒支付确认框或伪装更新提示进行风险拦截。 |
| **3B Agent（端侧智能体）** | 检测到受信任系统进程出现异常行为外连或跨进程劫持敏感应用时触发高危固件篡改告警。 |

## 6. 一手来源与溯源证据
- [Kaspersky Securelist (2026-11-25) — How to Protect Against Preinstalled Android Malware (Keenadu & Triada)](https://securelist.com/tr/how-to-protect-against-preinstalled-android-malware/122093/)
