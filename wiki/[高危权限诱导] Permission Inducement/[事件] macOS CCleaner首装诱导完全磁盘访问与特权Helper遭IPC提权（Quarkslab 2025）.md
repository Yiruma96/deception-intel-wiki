# [事件] macOS CCleaner首装诱导完全磁盘访问与特权Helper遭IPC提权（Quarkslab 2025）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M4 CCleaner 首装诱导 FDA 与特权 Helper 遭不安全 IPC 提权  
> **漏洞/事件标识**：`Quarkslab-CCleaner-2025` ｜ **公开日期**：2025-03-25 ｜ **采集批次**：`Hop 228B`（`v9.1.0`）

## 1. 核心机制与权限边界绕过分析
Quarkslab 披露广泛使用的 macOS 清理工具 **CCleaner（`<= v1.18.30`）** 在首次启动时即引导用户授予两项最高敏感权限——**完全磁盘访问权限（Full Disk Access，可绕过 TCC 读取全盘）** 与 **特权辅助工具（Privileged Helper Tool，Root 执行）**；然而其旧版 IPC 通信机制存在严重鉴权缺陷，本地低权限恶意应用可直接利用该 IPC 通道接管特权 Helper 与 FDA 能力，免密码弹窗完成本地提权与全盘隐私窃取。

## 2. 界面诱骗与交互利用面（§0）
典型“高权清理工具沦为提权肉鸡”范式：用户为释放磁盘空间主动在系统设置里给清理软件勾选了 FDA 并输入管理员密码装好了 Helper，随后任意低权限窃密木马落地即可直接白嫖 CCleaner 的 Root + FDA 双重特权。

## 3. 端侧行为序列
1. 用户安装旧版 CCleaner（`<= v1.18.30`），按首装引导勾选完全磁盘访问（FDA）并输入管理员密码安装 Privileged Helper。
2. 本地低权限恶意载荷检测到终端运行受影响版本 CCleaner 及其特权 IPC 入口。
3. 直接向不安全 IPC 发送特权指令，免密码框复用 CCleaner 的 Root 与 FDA 权限读取全盘隐私并持久化。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 首装高权诱导基础：“为彻底清理系统垃圾与浏览器缓存，请授予『完全磁盘访问权限』并输入密码安装辅助工具。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 在 Endpoint Security 监控非同厂商签名进程连接清理工具特权 Helper IPC 并触发越权系统修改。 |
| **HSDR（端侧检测响应）** | 基线巡检企业与个人 Mac 中持有 FDA + 特权 Helper 的老旧清理工具（强制升级 CCleaner 至 v2+ 或卸载）。 |
| **page-tagger（界面识别）** | 对首装即同时索要“完全磁盘访问 + 管理员密码装 Helper”的系统清理软件给出最小权限提示。 |
| **3B Agent（端侧智能体）** | 发现清理软件特权 Helper 在非用户主动点击清理时段访问钥匙串、Mail 或写入 LaunchDaemon 时立即阻断。 |

## 6. 一手来源与溯源证据
- [Quarkslab — CCleaner <= v1.18.30 Local Privilege Escalation Vulnerability on macOS (FDA + Privileged Helper IPC)](https://blog.quarkslab.com/ccleaner_lpe_macos.html)
