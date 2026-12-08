# [事件] macOS osquery集成EndpointSecurity框架监测权限与进程事件（TrailOfBits）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M3 macOS EndpointSecurity 框架替代传统内核扩展实现进程与权限遥测（osquery 5）  
> **漏洞/事件标识**：`Trail of Bits — osquery 5 EndpointSecurity on macOS` ｜ **公开日期**：2021-11-10 ｜ **采集批次**：`Hop 238B`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
Trail of Bits 详解 macOS 安全架构从高危内核扩展（kext）与 OpenBSM 向用户态 **EndpointSecurity（ES）** 框架的演进，并通过开源端侧代理 `osquery 5` 接入 ES 实时进程与授权事件表，为大规模监测 Gatekeeper 绕过、未公证载荷落地、权限声明滥用与隐蔽持久化提供统一遥测基线。

## 2. 界面诱骗与交互利用面（§0）
支撑企业与端侧安全代理在不依赖易遭绕过的传统界面提示前提下，从内核事件流实时捕获假安装器与权限滥用链。

## 3. 端侧行为序列
1. 恶意载荷经由假 DMG、ClickFix 或提权漏洞在 macOS 终端触发进程创建、挂载或权限变更。
2. 内核态向具备合法 Entitlements 的用户态 EndpointSecurity 客户端实时推送事件流。
3. 端侧安全代理基于进程父子链与签名属性精准识别异常提权或绕过行为并触发响应。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 作为针对 macOS 各类无弹窗绕过与社工诱导执行链的核心端侧检测基座。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 全面采用 Apple 官方 EndpointSecurity API 替代遗留内核扩展，确保安全代理自身具备完整公证签名与防篡改保护。 |
| **HSDR（端侧检测响应）** | 在端侧部署基于 EndpointSecurity 的进程、挂载与 TCC 变更实时订阅规则，消除传统轮询盲区。 |
| **page-tagger（界面识别）** | 将界面侧识别出的高危下载/假弹窗事件与 EndpointSecurity 进程事件流关联定性。 |
| **3B Agent（端侧智能体）** | 依托 EndpointSecurity 实时遥测对未公证父子进程链的敏感目录访问实施毫秒级联动阻断。 |

## 6. 一手来源与溯源证据
- [Trail of Bits (2021-11-10) — Announcing osquery 5: Now with EndpointSecurity on macOS](https://blog.trailofbits.com/2021/11/10/announcing-osquery-5-now-with-endpointsecurity-on-macos/)
