# [事件] macOS Intego Log Reporter Root诊断脚本tmp符号链接TOCTOU提权Root（VulnCheck 2026）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M4 Intego Log Reporter Root 诊断脚本 `/tmp` TOCTOU 提权 Root  
> **漏洞/事件标识**：`VulnCheck-Intego-TOCTOU` ｜ **公开日期**：2026-06-01 ｜ **采集批次**：`Hop 227B`（`v9.0.5`）

## 1. 核心机制与权限边界绕过分析
macOS 安全套件附带的诊断日志收集工具 **Intego Log Reporter** 在以 Root 权限执行诊断脚本时，在全局可写 `/tmp` 目录中未强制安全目录处理便创建和写入文件，引发 TOCTOU 符号链接竞态条件，本地非特权用户可通过符号链接劫持将任意内容写入系统特权位置并提权至 **Root**。

## 2. 界面诱骗与交互利用面（§0）
利用用户对内置安全软件诊断工具的绝对信任，可在用户点击“生成支持日志”或恶意载荷主动触发诊断流程时，免密码弹窗完成 Root 提权甚至反杀端侧安全软件。

## 3. 端侧行为序列
1. 本地低权限恶意载荷监控或触发 Intego Log Reporter Root 诊断脚本执行。
2. 在 `/tmp` 目录抢先布置指向系统敏感位置（如 `/etc/sudoers` 或 LaunchDaemon）的符号链接完成 TOCTOU 竞态。
3. Root 诊断脚本跟随符号链接覆写特权文件，实现免密码弹窗 Root 提权。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 可与假安全支持引导结合：“请运行 Intego 日志诊断工具导出系统报告。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止 Root 特权脚本在 `/tmp` 等全局可写目录使用可预测文件名且不带 `O_NOFOLLOW`/`mktemp -d` 独占权限写文件。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 监控 Root 进程在 `/tmp` 目录跟随符号链接写向 `/etc/` 或 `/Library/LaunchDaemons/` 的行为。 |
| **page-tagger（界面识别）** | 提醒用户仅从官方渠道升级安全套件，警惕第三方诱导运行旧版诊断工具。 |
| **3B Agent（端侧智能体）** | 发现安全软件诊断脚本在 `/tmp` 发生符号链接跨目录重定向写系统文件时立即熔断。 |

## 6. 一手来源与溯源证据
- [VulnCheck — Intego Log Reporter macOS TOCTOU Local Privilege Escalation](https://www.vulncheck.com/advisories/intego-log-reporter-toctou-local-privilege-escalation)
