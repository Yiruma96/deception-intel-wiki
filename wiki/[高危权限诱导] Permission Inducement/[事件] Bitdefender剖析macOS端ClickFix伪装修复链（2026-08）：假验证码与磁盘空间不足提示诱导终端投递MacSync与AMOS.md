# Bitdefender剖析macOS端ClickFix伪装修复链（2026-08）：假验证码与磁盘空间不足提示诱导终端投递MacSync与AMOS

- **追踪批次**：`Hop-190B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-08-07
- **§0 准入自检**：具备完整App/界面诱骗环节（网页伪造CAPTCHA人机验证、软件下载提示或“磁盘空间不足”等常见系统故障修复指南，一步步诱导Mac用户复制命令、打开Terminal粘贴并按回车，亲手部署MacSync与AMOS窃密木马），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Bitdefender于2026年8月深入剖析了面向macOS用户的ClickFix社工攻击浪潮（呼应Microsoft同期追踪的MacSync与Atomic Stealer/AMOS投递活动）。与传统诱骗下载恶意安装包不同，ClickFix将受害者本人转化为“安装器”：恶意网页通过高仿CAPTCHA人机验证、软件下载引导或“磁盘空间不足（low disk space）”等日常故障排查提示，指示用户复制一段命令、打开macOS原生Terminal（终端）粘贴并回车执行。由于命令由用户以自身权限亲手触发，即便系统已更新至最新macOS版本并开启内置防护，仍会被绕过并植入窃取浏览器数据、钥匙串条目、iCloud相关数据及加密货币钱包的信息窃取木马。

## 2. 端侧四阶段交互链

1. **高频日常故障与人机验证界面伪装**：受害者在浏览网页或搜索Mac问题时遭遇假CAPTCHA验证框、伪装下载提示或“磁盘空间不足修复步骤”弹窗。
2. **剪贴板命令复制与Terminal粘贴诱导**：页面以“完成验证/一键清理修复”为由，引导用户点击复制按钮并按步骤打开macOS Terminal粘贴命令按下Return键。
3. **用户权限自执行绕过内置下载防护**：粘贴执行的命令在用户终端会话下直接拉取并运行MacSync或AMOS二阶段载荷，跳过常规浏览器下载安全校验与Gatekeeper阻断。
4. **全量隐私与加密资产窃取**：窃密木马批量收割浏览器保存密码与Cookie、macOS钥匙串凭证、iCloud相关数据及加密货币钱包文件并回传攻击者。

## 3. 核心要点提炼

- 将“磁盘空间不足”等非安全类日常运维痛点纳入ClickFix诱饵库，进一步降低了普通Mac用户的防备心。
- 明确揭示核心安全基线：任何合法CAPTCHA验证或网页排查指南均绝不会要求用户打开Terminal粘贴执行命令。
- 因绕过常规下载管控，事后处置需立即断网、在干净设备重置密码并对系统做全面清理审计。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：在浏览器层拦截已知ClickFix仿冒故障修复与假CAPTCHA域名，并在端侧对Terminal派生的未知远程脚本管道实施拦截。
- **HSDR（端侧行为检测）**：捕捉“浏览器剪贴板写入含下载执行语法的命令 -> Terminal进程随即执行`curl`/`base64`/`zsh`组合 -> 进程访问浏览器配置与钥匙串文件”的异常链路。
- **page-tagger（界面语义识别）**：识别网页中打着“CAPTCHA验证”或“释放Mac磁盘空间”旗号却包含“打开Terminal/终端并粘贴运行”步骤的欺诈UI模块。
- **3B Agent（端侧智能决策）**：在用户将浏览器复制的含外部URL下载命令粘贴入Terminal瞬间弹出拦截提醒，明确告知正规验证码与系统清理不会要求终端执行网页命令。

## 5. 一手验证来源

- [Just because you use a Mac doesn't mean you're safe from ClickFix attacks - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/mac-not-safe-clickfix-attacks)
