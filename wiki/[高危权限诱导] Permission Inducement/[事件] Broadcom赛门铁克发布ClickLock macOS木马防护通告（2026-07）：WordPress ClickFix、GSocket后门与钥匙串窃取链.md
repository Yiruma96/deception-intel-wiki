# [事件] Broadcom 赛门铁克发布 ClickLock macOS 木马防护通告（2026-07）：WordPress ClickFix、GSocket 后门与钥匙串窃取链

- **追踪批次**：`Hop-184B`
- **涉及地区**：全球 33 个国家与地区（超半数受害者位于欧洲）
- **披露/更新时间**：2026-07-20
- **§0 准入自检**：符合 §0：官方企业级安全通告确认 ClickLock Stealer 无需管理员权限或系统漏洞，借被入侵 WordPress 站点的 ClickFix 弹窗诱导终端执行，利用 Telegram C2 窃取浏览器/加密扩展/密码管理器/桌面钱包/Keychain 与 Shell 历史，并植入魔改 GSocket 持久化后门。

## 1. 机制与诱骗面综述

2026 年 7 月 20 日，Broadcom（Symantec & Carbon Black）发布针对 macOS 模块化窃密木马 ClickLock Stealer 的企业级防护通告。通告指出，该威胁无需任何系统漏洞或前置管理员权限，自 2026 年 5 月起已通过托管于被入侵 WordPress 站点的欺骗性 ClickFix 提示页感染 33 个国家的逾百名受害者（超半数位于欧洲）。恶意模块化 Shell 脚本借助 Telegram 作为 C2 通道，在端侧通过假密码弹窗与锁机施压收割浏览器凭据、加密货币浏览器扩展、密码管理器、桌面钱包、macOS Keychain 文件及 Shell 历史记录，同时安装魔改开源 GSocket 后门建立隐蔽加密远程访问通道。

## 2. 端侧四阶段交互链

1. **入口诱骗（被入侵 WordPress 站点托管 ClickFix）**：攻击者劫持合法 WordPress 网站注入伪造人机验证或故障修复弹窗，诱导 macOS 访客打开 Terminal 粘贴运行单行命令。
2. **零漏洞零特权模块化展开**：由于完全依赖用户亲手在终端执行 Shell 脚本，载荷无需利用系统提权漏洞即可绕过常规下载隔离与 Gatekeeper 检查。
3. **全量凭据与 Shell 历史收割**：模块化脚本针对性窃取主流浏览器凭据、加密钱包扩展、密码管理器、桌面钱包、macOS Keychain 文件与 `~/.zsh_history`/`~/.bash_history` 并经 Telegram C2 外传。
4. **魔改 GSocket 隐蔽后门持久化**：植入改造后的开源 Global Socket（GSocket）网络穿透工具，借助中继加密通道实现无需暴露监听端口的长期隐蔽远控。

## 3. 核心要点提炼

- **零漏洞、零管理员特权依赖即可突破企业 Mac 终端**：纯靠 ClickFix 社工交互配合模块化 Shell 脚本完成从初始执行到持久远控的全链。
- **魔改 GSocket 后门极易绕过传统出站防火墙与端口审计**：将合法渗透测试穿透工具武器化为长期 macOS 后门。
- **同步窃取 Shell 历史记录扩大研发与运维二次泄露面**：命令行历史常含内网 SSH 命令、云 Token 与 API 密钥。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：部署 Symantec `ACM.Icacls-Lnch!g1` 及 Carbon Black 对应行为拦截策略，封堵未授权 GSocket 二进制特征及异常 Telegram Bot API 出站外联。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 拦截 Terminal 执行来源不明的远端 Shell 脚本后批量访问 Keychain、浏览器目录与 Shell 历史，并阻断 `gs-netcat`/GSocket 隧道建立。
- **page-tagger（端侧界面意图分类）**：在浏览器端识别被入侵 WordPress 站点注入的假 Cloudflare/系统修复 ClickFix 粘贴指令弹窗。
- **3B Agent（端侧多模态语义研判）**：关联“网页 ClickFix 复制 → 终端执行模块化脚本 → 读取 Keychain 与植入 GSocket 后门”完整进程因果，即时阻断并隔离终端。

## 5. 一手验证来源

- [ClickLock Stealer malware - Broadcom Symantec Protection Bulletin](https://www.broadcom.com/support/security-center/protection-bulletin/clicklock-stealer-malware)
