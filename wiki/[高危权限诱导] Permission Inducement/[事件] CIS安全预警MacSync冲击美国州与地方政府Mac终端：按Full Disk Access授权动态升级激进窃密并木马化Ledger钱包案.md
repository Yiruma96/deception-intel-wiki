---
title: "[事件] CIS安全预警MacSync冲击美国州与地方政府Mac终端：按Full Disk Access授权动态升级激进窃密并木马化Ledger钱包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国"
date: "2026-04"
hop: "Hop-111B"
ui_self_check: "遭遇SEO投毒假验证页粘贴终端命令后，MacSync载荷自动探测当前进程是否已获完全磁盘访问（Full Disk Access）权限，若已获权即切换为更激进的全盘收割模式并篡改替换80+钱包扩展与Ledger客户端。"
---

# [事件] CIS安全预警MacSync冲击美国州与地方政府Mac终端：按Full Disk Access授权动态升级激进窃密并木马化Ledger钱包案

## 0. §四.4 界面诱骗一句话自检
> 遭遇SEO投毒假验证页粘贴终端命令后，MacSync载荷自动探测当前进程是否已获完全磁盘访问（Full Disk Access）权限，若已获权即切换为更激进的全盘收割模式并篡改替换80+钱包扩展与Ledger客户端。

## 1. 事件摘要与核心载体
美国互联网安全中心（CIS Security）面向州、地方、部落与领地政府机构（SLTT）发布专项威胁通报，揭示 MaaS 窃密家族 `MacSync Stealer` 通过搜索引擎投毒与伪装 ClickFix CAPTCHA 渗透政府部门 macOS 办公终端的演进细节。通报结合 Sophos X-Ops 与 Hive Pro 的三波次追踪指出，`MacSync` 载荷具备**权限感知自适应采集引擎（Permission-Adaptive Collection）**：运行时先评估其在受害 Mac 上实际取得的权限层级，一旦发现运行上下文已持有 **`Full Disk Access`（完全磁盘访问）**，立即切换至更激进的深度全盘文件与敏感库收割模式；其资产窃取清单覆盖逾 **`80` 款浏览器加密钱包扩展**与 **`20` 余款桌面钱包应用**，并能将受害者已安装的 `Ledger` 硬件钱包伴侣软件替换为木马化副本以长期钓取助记词。

## 2. 端侧交互行为链（4 阶段）
1. **L0 SEO投毒导向假ClickFix验证页**：政府与机构 Mac 员工搜索常用工具或文档服务时误入投毒站点，落入伪造人机验证命令复制界面。
2. **L1 终端粘贴执行多波次演化MacSync载荷**：按指引粘贴运行命令避开 Gatekeeper 落地动态演化的 `MacSync` 窃密框架。
3. **L2 探测Full Disk Access权限动态升级收割烈度**：检查当前终端或进程是否拥有完全磁盘访问权限，若是则激活激进全盘采集策略，通读受保护隐私目录与配置库。
4. **L4 洗劫80+钱包扩展并替换Ledger硬件钱包客户端**：打包浏览器、钥匙串与 20+ 桌面钱包数据，同时以恶意版本覆盖本地 `Ledger` 客户端持续窃取恢复短语。

## 3. 权威披露原话与界面诱骗信号
> CIS 面向美国地方政府的安全通报指出，MacSync 会依据在受害 Mac 上获取的权限级别动态调整窃取策略——一旦具备 Full Disk Access 即切入激进收割模式，并对 Ledger 硬件钱包实施应用替换。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测 macOS 脚本中存在先探测受保护 TCC 目录可读性再分支执行激进文件搜刮，以及遍历替换 `/Applications/Ledger Live.app` 的恶意逻辑。
- **page-tagger（页面打标）**：拦截政企办公网访问搜索落地页时出现伪 Cloudflare/人机验证要求打开 macOS 终端粘贴指令的页面。
- **HSDR + 3B Agent**：严控办公 Mac 上 `Terminal.app` 的 `Full Disk Access` 默认授予状态（最小权限收口），并监控 `/Applications` 下加密钱包客户端代码签名哈希发生变更。

## 5. 权威一手信源
- [MacSync Stealer Campaign Impacting U.S. SLTT macOS Users: Full Disk Access Adaptive Harvesting & Ledger Trojanization - CIS Security](https://www.cisecurity.org/insights/blog/macsync-stealer-campaign-impacting-us-sltt-macos-users)
