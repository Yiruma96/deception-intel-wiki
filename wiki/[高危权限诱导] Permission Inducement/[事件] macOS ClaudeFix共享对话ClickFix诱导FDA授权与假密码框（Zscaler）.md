# [事件] macOS ClaudeFix共享对话ClickFix诱导FDA授权与假密码框（Zscaler）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1/M4 ClaudeFix 共享对话 ClickFix 弹窗诱导完全磁盘访问（FDA）与假密码框  
> **漏洞/事件标识**：`Zscaler ThreatLabz — ClaudeFix / MacSync Stealer` ｜ **公开日期**：2026-07-15 ｜ **采集批次**：`Hop 233B`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Zscaler ThreatLabz 披露 **ClaudeFix** 攻击链（投递 **MacSync Stealer**）：利用共享 AI 对话页面包装 ClickFix 终端命令诱导执行后，脚本主动探测 `~/Library/Cookies/` 访问权限；若缺乏完全磁盘访问（FDA），便写入 `~/.zshrc` 持久化、弹出明确诱导弹窗并直接打开 macOS“安全性与隐私”设置面板催促用户授出 FDA，随后再弹假系统密码框套取登录密码以打包窃取全部钥匙串与浏览器数据。

## 2. 界面诱骗与交互利用面（§0）
典型双阶段高危权限诱导：先借 AI 共享对话诱导终端执行绕过 Gatekeeper，再以弹窗配合直开系统隐私面板诱导授予 FDA 与输入系统密码。

## 3. 端侧行为序列
1. 受害者轻信共享 AI 对话中的排障指南，复制并粘贴远程拉取命令至 macOS 终端运行。
2. 载荷检测无完全磁盘访问权限后写入 Shell 持久化，弹窗催促授权并自动打开系统隐私设置面板。
3. 待获取 FDA 并通过假系统密码框骗取登录密码后，打包窃取钥匙串、浏览器凭据并外传。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 逐字弹窗标题 `"Full Disk Access required!"`、正文 `"Please allow access and reopen the terminal"`，随后再弹假系统密码框套取开机密码。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止终端进程被外部脚本直接唤起“完全磁盘访问”隐私面板后静默提权，强化对 `~/.zshrc` 异常外链命令注入的拦截。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控终端执行外链脚本后探测受保护 Cookies 目录、修改 `~/.zshrc` 并唤起系统隐私设置与密码弹窗的完整行为链。 |
| **page-tagger（界面识别）** | 识别借共享 AI 对话或技术问答包装的 ClickFix 终端复制执行引导页与伪装 FDA 授权弹窗。 |
| **3B Agent（端侧智能体）** | 检测到未知脚本连续触发“打开系统隐私设置请求 FDA + 弹出非原生密码输入框”时立即终止进程并告警。 |

## 6. 一手来源与溯源证据
- [Zscaler ThreatLabz (2026-07-15) — ClaudeFix: Shared Claude Chats Meet ClickFix (MacSync Stealer)](https://threatlabz.zscaler.com/blogs/security-research/claudefix-shared-claude-chats-meet-clickfix)
