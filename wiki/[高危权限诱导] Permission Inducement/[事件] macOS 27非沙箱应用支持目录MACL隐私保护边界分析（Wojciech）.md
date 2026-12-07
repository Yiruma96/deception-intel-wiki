# [事件] macOS 27非沙箱应用支持目录MACL隐私保护边界分析（Wojciech）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1 macOS 27 非沙箱应用支持目录 MACL 隐私保护边界  
> **漏洞/事件标识**：`Wojciech Reguła — macOS 27 Golden Gate AppData Protection` ｜ **公开日期**：2026-07-16 ｜ **采集批次**：`Hop 230B`（`v9.2.0`）

## 1. 核心机制与权限边界绕过分析
Wojciech Reguła 披露 macOS 27 新增的隐私防护边界：系统除将用户 TCC 数据库迁入受保护系统容器（防止已获 FDA 权限的恶意程序直接篡改 TCC 库）外，还将原本仅用于沙箱容器的 `com.apple.macl` 扩展属性保护延伸至经 XProtect 动态下发规则覆盖的非沙箱应用支持目录（如浏览器与钱包数据），但未入列名单的敏感应用仍面临无弹窗窃取风险。

## 2. 界面诱骗与交互利用面（§0）
揭示窃密类恶意软件为何从直接读取浏览器数据转向诱导用户授予更高级别权限或针对未受保护目录的演化动因。

## 3. 端侧行为序列
1. 恶意窃密载荷在终端尝试枚举用户 `Application Support` 下的浏览器、密码管理器与钱包目录。
2. 受 `macl` 与 XProtect 规则保护的目录被系统拦截，未纳入保护白名单的敏感应用数据仍可能被静默读取。
3. 攻击者据此调整策略，或转向未受保护高敏客户端，或通过假弹窗进一步诱导高危权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 未受保护目录被后台静默窃取，受保护目录受阻后常触发二次伪装系统弹窗诱导用户授出更高权限。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 保持 macOS 与 XProtect 规则持续更新，并推动高敏非沙箱客户端采用系统级数据容器与强密钥保护。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控非预期进程批量探测 `~/Library/Application Support` 与钱包目录的拒绝与访问事件。 |
| **page-tagger（界面识别）** | 识别在首次窃密受阻后弹出仿冒“浏览器数据修复/完全磁盘访问授权”引导界面的恶意程序。 |
| **3B Agent（端侧智能体）** | 对低信誉进程连续枚举多个浏览器及密码管理器数据目录的行为立即判定为窃密并阻断。 |

## 6. 一手来源与溯源证据
- [Wojciech Reguła (2026-07-16) — Crossing the Golden Gate: macOS's New Application Support Protection](https://wojciechregula.blog/post/golden-gate-appdata-protection/)
