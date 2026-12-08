# [事件] macOS ElectroNG开源静态审计引擎识别Electron权限与沙箱缺陷（Doyensec）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M3 ElectroNG 开源静态审计引擎针对 macOS Electron 权限与沙箱配置缺陷的系统化治理  
> **漏洞/事件标识**：`Doyensec — ElectroNG Open-Source Electron SAST` ｜ **公开日期**：2026-10-27 ｜ **采集批次**：`Hop 237B`（`v9.5.5`）

## 1. 核心机制与权限边界绕过分析
Doyensec 于 2026 年 10 月正式以 Apache 2.0 协议开源其核心 Electron 静态安全审计平台 **ElectroNG**，系统化覆盖 macOS 桌面应用高频权限与沙箱误配检测（包括默认权限自动放行、上下文隔离关闭、不安全预加载脚本与更新器校验薄弱环节），为识别“合法 Electron 宿主被借壳滥用 TCC 权限”提供自动化治理基线。

## 2. 界面诱骗与交互利用面（§0）
聚焦治理桌面会议、协同与钱包类 Electron 应用因配置失当导致渲染层免弹窗继承宿主 TCC 授权的系统性隐患。

## 3. 端侧行为序列
1. 安全团队或端侧审计流水线提取目标 macOS 桌面应用的 Electron 封装资源与配置清单。
2. 利用开源静态分析规则自动化扫描默认权限回调缺失、沙箱关闭及不安全 IPC 桥接暴露。
3. 在攻击者借渲染注入或旧版降级复用宿主 TCC 权限前完成配置加固与风险闭环。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 针对黑产高频借壳滥用正规 Electron 客户端既有 TCC 权限（摄像头/麦克风/录屏）的防御前置检测。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 将 Electron 安全配置基线校验纳入 macOS 桌面软件准入与 CI/CD 审计，强制启用熔断开关与权限回调白名单。 |
| **HSDR（端侧检测响应）** | 结合静态配置风险标签与运行期 Endpoint Security 遥测，对存在高危配置缺陷的 Electron 客户端提升监控等级。 |
| **page-tagger（界面识别）** | 对检出存在严重渲染层权限暴露的桌面应用在加载外部网页内容时加强钓鱼与脚本风险提示。 |
| **3B Agent（端侧智能体）** | 对未通过安全基线审计的高风险 Electron 客户端收紧运行期子进程派生与高危 TCC 资源访问策略。 |

## 6. 一手来源与溯源证据
- [Doyensec (2026-10-27) — ElectroNG Is Now Open Source!](https://blog.doyensec.com/2026/10/27/electrong-oss.html)
