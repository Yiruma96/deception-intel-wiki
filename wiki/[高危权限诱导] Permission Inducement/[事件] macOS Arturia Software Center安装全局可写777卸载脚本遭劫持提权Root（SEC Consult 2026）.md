# [事件] macOS Arturia Software Center安装全局可写777卸载脚本遭劫持提权Root（SEC Consult 2026）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M4 Arturia 全局可写 777 卸载脚本 Root 劫持  
> **漏洞/事件标识**：`SEC-Consult-Arturia-777` ｜ **公开日期**：2026-01-27 ｜ **采集批次**：`Hop 226B`（`v9.0.0`）

## 1. 核心机制与权限边界绕过分析
SEC Consult 披露 macOS 版 Arturia Software Center（`2.12.0.3157`，厂商无响应未修复）在安装插件时会向磁盘写入权限为 **`777`（全局任意用户可写）** 的 `uninstall.sh` 卸载脚本；当用户在界面点击卸载或攻击者通过 `com.Arturia.InstallHelper` 触发卸载时，特权 Helper 将以 **Root** 权限直接执行被篡改的 `uninstall.sh`。

## 2. 界面诱骗与交互利用面（§0）
即便不走 XPC 漏洞，低权限恶意载荷只需静默改写 `777` 权限的 `uninstall.sh`，随后等待用户或在界面诱导用户点击正常的“卸载插件”按钮，即可借合法卸载交互静默完成 Root 提权。

## 3. 端侧行为序列
1. 本地低权限恶意载荷定位 Arturia Software Center 写入的 `777` 权限 `uninstall.sh` 脚本。
2. 向该全局可写脚本注入恶意 Root 持久化与钥匙串窃取命令。
3. 通过界面诱导用户点击卸载或经 `com.Arturia.InstallHelper` 触发卸载，系统以 Root 权限执行被投毒的 `uninstall.sh`。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 可与假排障提示联动：“检测到旧版插件冲突，请在 Arturia Software Center 中点击『卸载』后重新安装。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 利用 Endpoint Security 阻断特权 Helper 以 Root 身份执行非 Root 独占写权限（world-writable `0777`）的 Shell 脚本。 |
| **HSDR（端侧检测响应）** | 定期扫描 `/Applications`、`/Library` 及 `/tmp` 下被特权 Helper 引用的 `777` 权限脚本并收紧至 `0755 root:wheel`。 |
| **page-tagger（界面识别）** | 对伪装“音频插件冲突修复工具”的诱导页面进行风险提示。 |
| **3B Agent（端侧智能体）** | 发现低权限进程修改 `uninstall.sh` 后短时间内由特权 Helper 以 Root 执行该脚本时立即熔断。 |

## 6. 一手来源与溯源证据
- [SEC Consult — Multiple Privilege Escalation Vulnerabilities in Arturia Software Center macOS (World-Writable 777 uninstall.sh)](https://sec-consult.com/vulnerability-lab/advisory/multiple-privilege-escalation-vulnerabilities-in-arturia-software-center-macos/)
