# [事件] macOS ControlPlane情景自动化工具权限管理缺陷致本地提权（Quarkslab 2025）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M4 ControlPlane 自动化工具权限管理缺陷本地提权  
> **漏洞/事件标识**：`Quarkslab-ControlPlane-2025` ｜ **公开日期**：2025-07-15 ｜ **采集批次**：`Hop 228B`（`v9.1.0`）

## 1. 核心机制与权限边界绕过分析
Quarkslab 披露开源 macOS 情景自动化工具 **ControlPlane（`1.6.7`，已停止维护/EOL）** 存在权限管理与高权执行缺陷，允许本地低权限攻击者滥用该工具的自动化上下文触发与特权执行路径实现免密码弹窗本地提权。

## 2. 界面诱骗与交互利用面（§0）
利用用户在生产力自动化工具中预设的高信任触发规则（如连接 Wi-Fi、插入设备或切换应用时自动执行动作），攻击载荷借 EOL 自动化工具的特权边界静默提权并持久化。

## 3. 端侧行为序列
1. 本地低权限恶意载荷识别 macOS 终端安装了已停止维护的 ControlPlane（`1.6.7`）。
2. 利用其权限管理缺陷注入或劫持自动化触发执行路径。
3. 无需弹出管理员密码框即在特权上下文内执行攻击载荷。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 借壳已获高信任度的 EOL 生产力自动化工具，绕过管理员密码弹窗与常规监控。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 对自动化类工具派生高权限子进程或写入系统级持久化路径实施 Endpoint Security 强审计。 |
| **HSDR（端侧检测响应）** | 清理企业 Mac 终端中已停止维护（EOL）且持有自动化/特权能力的第三方工具（如 ControlPlane）。 |
| **page-tagger（界面识别）** | 提醒用户避免从非活跃开源仓库下载长期未更新的系统级自动化 DMG 安装包。 |
| **3B Agent（端侧智能体）** | 检测到 EOL 自动化工具在无用户界面交互下执行异常 Shell 或提权操作时立即终止。 |

## 6. 一手来源与溯源证据
- [Quarkslab — ControlPlane 1.6.7 Local Privilege Escalation Vulnerability on macOS](https://blog.quarkslab.com/controlplane_lpe_macos.html)
