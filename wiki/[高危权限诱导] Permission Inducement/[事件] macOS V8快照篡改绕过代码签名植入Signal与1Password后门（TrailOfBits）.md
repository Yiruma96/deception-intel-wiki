# [事件] macOS V8快照篡改绕过代码签名植入Signal与1Password后门（TrailOfBits）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M3 V8 快照文件篡改绕过 macOS 代码签名与 Electron 完整性校验植入 Signal/1Password/Slack 后门  
> **漏洞/事件标识**：`Trail of Bits — Subverting Electron Code Integrity via V8 Snapshots` ｜ **公开日期**：2025-09-03 ｜ **采集批次**：`Hop 238B`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
Trail of Bits 披露针对 Signal、1Password、Slack 等高安全 Electron 桌面应用的隐蔽持久化后门技术：即便应用已启用 ASAR 完整性校验与 macOS 代码签名，其随包分发的 Chromium V8 堆快照文件并不被操作系统视为可执行文件，也不在常规代码签名与 Electron 完整性校验覆盖范围内，攻击者篡改该快照即可在不破坏签名的情况下持久劫持应用并免弹窗继承其所有 TCC 与密码库权限。

## 2. 界面诱骗与交互利用面（§0）
用户照常打开官方原版 Signal、1Password 或 Slack 客户端，零异常弹窗、零签名报错，后台已被持久化后门接管。

## 3. 端侧行为序列
1. 本地低权限载荷定位终端已安装的 Signal、1Password、Slack 等高敏 Electron 桌面应用。
2. 篡改目标应用包内未受签名与 ASAR 完整性保护的 V8 快照文件，植入恶意初始化逻辑。
3. 待用户下次正常启动目标应用时，恶意逻辑在合法进程上下文自动运行，免弹窗窃取消息、密码库与 TCC 权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 完全寄生于用户日常高频使用的顶级安全通讯与密码管理客户端，零新增权限弹窗与视觉异常。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 推动 Chromium/Electron 生态将 V8 快照文件纳入强制完整性哈希校验范围，并对 `/Applications` 高敏应用目录实施严格写保护。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控非官方更新器进程修改 Electron 应用包内的 `v8_context_snapshot.bin` 等运行时快照文件。 |
| **page-tagger（界面识别）** | 对诱导运行未知清理工具、插件或系统优化脚本的钓鱼页面进行前置拦截。 |
| **3B Agent（端侧智能体）** | 检测到陌生进程写入或替换 Signal、1Password、Slack 等高敏客户端内部资源快照时立即阻断并告警。 |

## 6. 一手来源与溯源证据
- [Trail of Bits (2025-09-03) — Subverting Code Integrity Checks to Locally Backdoor Signal, 1Password, Slack, and More](https://blog.trailofbits.com/2025/09/03/subverting-code-integrity-checks-to-locally-backdoor-signal-1password-slack-and-more/)
