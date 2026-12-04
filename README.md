# 端侧诱骗攻击情报 Wiki（Deception Intelligence Wiki）

> **在线可浏览网页版（支持全文检索、悬浮卡片预览与知识关系图谱）**：  
> 👉 **[https://yiruma96.github.io/deception-intel-wiki/](https://yiruma96.github.io/deception-intel-wiki/)**

本仓库托管经安全白名单脱敏的纯文本诱骗情报知识库（`wiki/`、`AGENTS.md`、`SCHEMA.md`）。在野样本静态逆向结论均已**直接挂载于对应 `[事件] *.md` 页面内部**，不再单列样本分类文件夹；所有二进制原包均已在离线环境物理隔离。

## 四大攻击面目录 + APT 收容池（共 504 篇真实事件档案）

- **[总索引（点击查看全量目录）](./wiki/index.md)** · **[自治测绘宪章（AGENTS.md）](./AGENTS.md)** · **[事件模板规范（SCHEMA.md）](./SCHEMA.md)**
- **`wiki/[金融欺诈] Financial Fraud/`**（159 篇 · 全链路通收：涵盖小红书/微博/抖音/闲鱼公域引流 → 客服聊天洗脑 → 侧载软件/代付收银台/远程锁机/寄黄金等跨平台长链及单应用闭环）
- **`wiki/[高危权限诱导] Permission Inducement/`**（158 篇 · 无障碍/受限设置绕过、屏幕共享、桌面远控、企业 SaaS OAuth 劫持与 IDE/MCP/扩展权限劫持）
- **`wiki/[密码框诱导] Credential Phishing/`**（108 篇 · 银行与钱包覆盖层、二维码透明挖洞、BitB 伪弹窗、Passkey 降级、Apple MFA 轰炸与 NFC/eSIM/CVV2 钓鱼）
- **`wiki/[ClickFix命令诱导] ClickFix Inducement/`**（48 篇 · FakeCAPTCHA、GlitchFix/FileFix/CrashFix、TDS 跨端命令诱导与虚假面试）
- **`wiki/[APT攻击] APT Campaigns/`**（31 篇 · 无法归入既有手法的定向 APT 案例收容池：零点击漏洞链、长周期养号与定向武器化载体等，按 `[APT]` 前缀登记）
