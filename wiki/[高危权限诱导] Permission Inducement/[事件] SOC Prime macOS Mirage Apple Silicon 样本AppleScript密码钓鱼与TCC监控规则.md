# SOC Prime macOS Mirage Apple Silicon 样本 AppleScript 密码钓鱼与 TCC 监控规则

- **追踪批次**：`Hop 211B`（v8.2.5）
- **涉及地区**：全球（Apple Silicon macOS 26 终端）
- **披露/更新时间**：2026-10-14
- **所属子类**：`M1/M4（AppleScript 假密码框 + dscl authonly 校验 + TCC.db 与钥匙串窃取）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

SOC Prime 于 2026 年 10 月 14 日基于 VirusTotal 面向 Apple Silicon（ARM64）与 macOS 26 推出的动态沙箱 macOS Mirage，完整复盘了实战 macOS 窃密样本 `unix51436504` 的端侧诱骗与窃密链路，并给出对应 Sigma 检测规则。该样本通过 AppleScript 弹出欺骗性系统密码输入框，调用 `dscl`（`authonly`）实时核验用户输入的开机口令真伪，随后经 `/Library/LaunchDaemons` 建立持久化，并针对钥匙串数据库、`TCC.db`、Safari 数据与 Apple Notes 实施打包外传。

## 2. 端侧四阶段交互链

1. 【阶段1·多阶段脚本与 AppleScript 落地】恶意载荷经仿冒安装包或命令行诱导落入 `/tmp/` 或用户主目录，借助 `osascript`、`curl` 与 `ditto` 展开后续阶段。
2. 【阶段2·AppleScript 假系统密码框与 dscl 验真】弹出高仿 macOS 系统密码提示框诱骗用户输入登录密码，并立即调用 `dscl . -authonly` 本地校验口令是否正确，若输错则循环弹窗逼迫重输。
3. 【阶段3·LaunchDaemons 持久化与高敏目标扫描】获取正确密码后写入 `/Library/LaunchDaemons` 或用户级 `LaunchAgents` 建立持久化，同时探测 `TCC.db`、钥匙串数据库、Safari 与 Apple Notes。
4. 【阶段4·归档打包与外传】调用 `ditto` 等原生工具将钥匙串、浏览器凭据、SSH 密钥与笔记打包并外传至攻击者基础设施。

## 3. 核心要点提炼

- 完整提炼了现代 ARM64 macOS 窃密木马的黄金行为特征链：`osascript` 假密码框 → `dscl authonly` 本地验真 → `LaunchDaemons` 持久化 → 读取钥匙串/`TCC.db`/Apple Notes → `ditto` 打包外传。
- 验证了在开启 SIP 的 Apple Silicon macOS 26 环境下，纯用户态社工口令诱导加原生工具链（LOLBins）仍能高效完成全量凭据收割。
- 提供了可直接落地的端侧行为检测锚点（命令行本地凭据输入采集与 `dscl authonly` 异常调用检测）。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：对外部下载脚本或未公证二进制中同时包含 `osascript` 隐藏输入对话框与 `dscl` `authonly` 参数组合的样本实施静态高危拦截。
- **HSDR（端侧运行时行为审计）**：部署对应 Sigma 行为规则，实时关联告警 `osascript` 密码提示后紧跟 `dscl authonly` 校验、访问 `TCC.db`/钥匙串目录、`ditto` 归档及写入 `/Library/LaunchDaemons` 的杀伤链。
- **page-tagger（界面与话术语义识别）**：对非 `SecurityAgent` 进程渲染的 macOS 系统风格密码输入框进行视觉与进程归属双维度识别并标红。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在捕获到 `osascript` 触发密码输入并随后调用 `dscl authonly` 验真时，立即终止脚本进程树并提醒用户立即修改开机密码与钥匙串凭据。

## 5. 一手验证来源

- [SOC Prime — macOS Mirage: Dynamic Analysis and Sigma Detections for Apple Silicon](https://socprime.com/active-threats/macos-mirage-dynamic-analysis-and-sigma-detections-for-apple-silicon/)（收录日期：2026-12-08）
