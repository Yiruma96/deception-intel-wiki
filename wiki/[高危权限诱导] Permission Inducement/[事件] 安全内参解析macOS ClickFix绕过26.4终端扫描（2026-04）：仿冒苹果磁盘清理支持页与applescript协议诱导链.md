# [事件] 安全内参解析 macOS ClickFix 绕过 26.4 终端扫描（2026-04）：仿冒苹果磁盘清理支持页与 `applescript://` 协议诱导链

- **追踪批次**：`Hop-171B`
- **涉及地区**：全球（macOS 26.4+ 终端命令预扫描对抗）
- **披露/更新时间**：2026-04-13
- **§0 准入自检**：满足 §0 准入要求：聚焦安全内参对 Jamf 披露新型 macOS ClickFix 升级链的深度解析，涵盖高仿苹果官方支持页 "Reclaim disk space on your Mac"、绕过 macOS 26.4 终端粘贴预扫描机制改走 `applescript://` URL 协议唤起脚本编辑器投放 Atomic Stealer。

## 1. 机制与诱骗面综述

2026 年 4 月 13 日，安全内参深度解析了针对 Apple **macOS 26.4 终端命令预扫描机制**的 ClickFix 升级攻击链。Apple 在 macOS 26.4 中新增了终端粘贴恶意命令自动预扫描与强警告功能，有效压制了传统“复制命令粘贴到 Terminal”的 ClickFix 套路；然而攻击者迅速转进，伪造出视觉与排版几乎乱真的苹果官方支持页面 **“Reclaim disk space on your Mac”**（回收你的 Mac 磁盘空间），利用浏览器点击触发 `applescript://` 自定义 URL 协议直接唤起系统自带“脚本编辑器（Script Editor）”并预填恶意脚本，不仅绕过终端命令预扫描，还将用户操作门槛进一步压低，最终投放 **Atomic Stealer**。

## 2. 端侧四阶段交互链

1. 阶段 1（高仿苹果官方支持页诱骗）：通过搜索广告或钓鱼链接将受害者引流至高度仿真的苹果支持页面“Reclaim disk space on your Mac”，展示专业化的系统磁盘维护步骤。
2. 阶段 2（`applescript://` 协议替代手动复制粘贴）：页面引导用户点击“运行诊断/清理脚本”按钮，直接借 `applescript://` URL 方案拉起 macOS 原生脚本编辑器并自动载入恶意 AppleScript 代码。
3. 阶段 3（规避 macOS 26.4 终端粘贴扫描）：由于执行路径完全绕开了 Terminal.app 的剪贴板粘贴入口，macOS 26.4 新增的终端命令预扫描与拦截警示被彻底绕过。
4. 阶段 4（诱导点击运行并投放 Atomic Stealer）：受害者在“苹果官方维护指南”心理预期下点击脚本编辑器“运行”按钮，随即触发假系统密码弹窗并植入 Atomic Stealer 窃密木马。

## 3. 核心要点提炼

- 攻防博弈快速迭代：macOS 26.4 封堵终端粘贴入口后，黑产立即切换至同为系统原生工具的 Script Editor + `applescript://` URL Scheme，展现极高敏捷度。
- 操作门槛更低、转化率更高：省去用户手动打开终端和 `Cmd+V` 粘贴两步，一键拉起系统自带编辑器极大削弱心理戒备。
- 原生 URI 协议风险面暴露：除终端外，浏览器对 `applescript://` 等可执行脚本类自定义 URI 协议的外部唤起同样属于高危社工入口。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“浏览器通过 `applescript://` URI 唤起 Script Editor -> 脚本编辑器执行外连下载（`curl`）或弹出密码对话框”的高危跨进程拦截图谱。
- **HSDR（高敏权限动态收敛）**：在企业 macOS 策略中禁用或严控浏览器自动调用 `applescript://` 外部协议，并将脚本编辑器的恶意命令检测纳入与终端同等级的预扫描范围。
- **page-tagger**：精准识别高仿苹果官方支持页排版（如“Reclaim disk space on your Mac”）叠加外部协议按钮或脚本运行引导的钓鱼页面。
- **3B Agent**：结合网页域名与苹果官方域名的不一致性、外部 URI 唤起事件及后续 Atomic Stealer 行为特征，在脚本运行前即时拦截警示。

## 5. 一手验证来源

- [MacOS ClickFix攻击升级，改用脚本编辑器绕过防护 - 安全内参](https://www.secrss.com/articles/89346)
