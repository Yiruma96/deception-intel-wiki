# [事件] macOS Intego X9 netupdated XPC PID复用与安装包TOCTOU掉包提权Root（Quarkslab 2026）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M4 Intego X9 `netupdated` XPC PID 复用与 `.pkg` TOCTOU 掉包提权  
> **漏洞/事件标识**：`Quarkslab-IntegoX9-2026` ｜ **公开日期**：2026-03-20 ｜ **采集批次**：`Hop 228B`（`v9.1.0`）

## 1. 核心机制与权限边界绕过分析
Quarkslab 披露 macOS 安全产品 Intego X9 的特权更新守护进程 `intego.netupdated` 存在双阶段链式提权漏洞：首先其 XPC 监听器依赖易受 PID 复用攻击的进程 ID 校验客户端，攻击者绕过 XPC 信任检查修改更新器配置使其接受本地更新源；随后在 `.pkg` 安装包签名验证与实际安装之间利用第二处 TOCTOU 竞态将已验签合法包替换为恶意包，免密码框以 **Root** 执行。

## 2. 界面诱骗与交互利用面（§0）
利用安全软件自身“后台静默检查更新”机制，将恶意 `.pkg` 包装在合法签名更新流中无弹窗以 Root 落地，连端侧安全产品自身也被反转为提权通道。

## 3. 端侧行为序列
1. 本地低权限恶意载荷对 `intego.netupdated` XPC 服务发起 PID 复用竞态攻击绕过调用方信任校验。
2. 调用暴露的特权配置方法，将更新器指向本地可控的合法已签名更新包路径。
3. 在更新器完成签名校验后的毫秒级时间窗内触发 TOCTOU 掉包为恶意 `.pkg`，免密码弹窗以 Root 权限安装执行。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 利用合法安全更新器“静默自动升级”心智盲区完成无交互 Root 提权。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 淘汰 PID XPC 鉴权（改用 `audit_token_t`），并在验签与安装间将 `.pkg` 拷贝至仅 Root 可写的隔离目录锁定文件描述符。 |
| **HSDR（端侧检测响应）** | 监控安全软件更新守护进程 `netupdated` 被本地非官方进程频繁连接或读取本地临时目录更新包。 |
| **page-tagger（界面识别）** | 提醒用户仅通过官方在线通道升级安全套件，警惕诱导关闭更新校验的教程。 |
| **3B Agent（端侧智能体）** | 检测到更新守护进程在验签后安装包哈希/inode 发生突变时立即终止安装并高危告警。 |

## 6. 一手来源与溯源证据
- [Quarkslab — Intego X9: Never Trust My Updates (netupdated XPC PID Reuse + Package TOCTOU Root LPE)](https://blog.quarkslab.com/intego_lpe_macos_3.html)
