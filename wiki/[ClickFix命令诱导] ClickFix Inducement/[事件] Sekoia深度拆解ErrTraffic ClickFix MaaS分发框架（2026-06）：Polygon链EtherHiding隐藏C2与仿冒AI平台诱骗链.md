# [事件] Sekoia深度拆解ErrTraffic ClickFix MaaS分发框架（2026-06）：Polygon链EtherHiding隐藏C2与仿冒AI平台诱骗链

* **攻击类型**：高危权限诱导 · ClickFix 命令诱导与商业化恶意流量分发框架（MaaS / TDS / EtherHiding）
* **活跃时间与地区**：2025 年末首次被披露，2025 年 12 月起在地下论坛售卖，2026 年 3–5 月多个分支行动活跃，Sekoia TDR 于 2026 年 6 月公开披露 · 面向全球 Windows 与 macOS 用户（覆盖美、加、欧、澳等地；其中 `"Bintang"` 行动屏蔽印度尼西亚流量） · MaaS 月租由 300 美元涨至 380 美元，源码售价由 1,500 美元升至 3,000–4,500 美元，论坛买家反馈感染转化率可达约 10%
* **涉事软件与样本**：运营者代号 `LenAI`（于 Exploit.IN 与 Telegram 兜售，疑似运营多租户 `"Beer"` 集群），识别出 11 名活跃附属方（含疑似 `"Bintang"` 运营者 `tope`/`@cybershell_master` 及 PPI 流量商 `mtd`）；`"Analytics"` 集群研判由购入旧版源码的单一威胁者运营，依托单一 Polygon 合约 `0x08207B087F61d7e95E441E15fd6d40BEfd6eD308` 与 WordPress MU-Plugin 后门 `session-manager.php` 投递 `Vidar`；`"Beer"` 集群依托多个 Polygon 合约（如 `0xb36482fE794B895695914779Db3909b471D1aA43`、`0x5b7F9C87773fFc7FAbEFcBeDFe3527BCE98C328`、`0x53ffB04Ef13Bc4Cb12CE8Ac7b9532C254338dC3e`）及 `.beer` 等罕见顶级域，按租户分发 `Vidar`、`Stealc`、`Remus`、`Salat`、`SmokeLoader`、`DanaBot`、`HijackLoader`；仿冒 AI 平台域名含 `antigravity[.]study`（仿冒 Google Antigravity）与 `chatgpt-web[.]vip`（仿冒 ChatGPT，关联重定向域 `defi-xstocks[.]vip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：遭入侵 WordPress 批量注入与仿冒 AI 平台双路引流

* **行为序列与强迫交互**：
  1. **遭入侵 WordPress 站点路径**：在 `"Analytics"` 行动（2026 年 3 月）与 `"Bintang"` 行动中，攻击者利用窃密木马外泄的管理员凭据（包括针对网页设计/SEO 外包服务商账号的连锁渗透），经住宅代理批量验证后登录目标后台，通过主题编辑器修改 `functions.php` 落地持久化 PHP 后门（`session-manager.php` 或图形化 `Responsive Webshell`），自动向公开页面注入 ErrTraffic 脚本并借 `.htaccess` 禁用缓存以保证实时投递。
  2. **仿冒 AI 平台空壳站路径**：`"Beer"` 集群关联威胁者于 2026 年 5 月注册 `antigravity[.]study`（仿冒 Google Antigravity 多平台下载页）与 `chatgpt-web[.]vip`（仿冒 ChatGPT 落地页，承接来自加密题材域 `defi-xstocks[.]vip` 的重定向），疑似借恶意广告精准引流高权限开发者、AI 研究人员及 Web3 投资者；页面所有下载按钮均为空链接，仅用于承载 ClickFix 攻击。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体引流广告文案。

#### 阶段 2：Polygon 链上 EtherHiding 解析与 TDS 精准分流

* **行为序列与强迫交互**：
  1. 访客加载被注入脚本的 WordPress 页面或仿冒 AI 网站后，经混淆的前端脚本向 Polygon 区块链公共 RPC 节点（如 Quicknode）查询对应智能合约（EtherHiding / Dead Drop Resolver 机制），动态解析当前活跃的 C2 域名，在不改动成千上万个受侵站点的前提下每日轮换基础设施。
  2. 内置流量分发系统（TDS）根据访客地理位置、HTTP Referrer 与操作系统指纹（支持 Windows 与 macOS）过滤流量，向目标终端下发定制化 ClickFix 欺诈界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

#### 阶段 3：多主题 ClickFix 伪装弹窗与剪贴板命令诱导

* **行为序列与强迫交互**：
  1. ErrTraffic 框架按配置渲染高仿人机验证或系统故障覆盖层，涵盖 Cloudflare Turnstile、reCAPTCHA、Windows 蓝屏（BSOD）及字体缺失等主题（其中仿冒 Google Antigravity 站点触发 BSOD 诱饵，仿冒 ChatGPT 站点触发 reCAPTCHA 诱饵）。
  2. 访客按界面提示触发修复或验证交互时，脚本向 C2 接口（`/api/index.php`）拉取经 RC4 加密（`"Beer"` 集群）的 PowerShell 命令行并写入剪贴板，诱使受害者手动粘贴执行；其中仿冒 Antigravity 站点在命令执行完毕后才恢复展示无实际功能的空壳页面。
* **真实诱骗原话 / 界面文案**：

> **【剪贴板伪装校验注释文案（原文披露样本特征）】**
> * `"<# Code Verification: 656560395146 #>"`（内嵌于剪贴板命令开头的伪装代码校验标识，用于降低受害者警惕）
>
> **【原文转述话术】**
> * 注入页面通过仿冒 Cloudflare Turnstile、reCAPTCHA 人机验证、Windows 蓝屏错误（BSOD）或字体异常界面，诱导访客复制并运行所谓验证或系统修复指令。

#### 阶段 4：多载荷解码落地与凭据/资产收割

* **行为序列与强迫交互**：
  1. 受害者执行剪贴板中的混淆 PowerShell 指令后，脚本在内存中通过异或解码还原出下载器逻辑，拉取并运行最终载荷（部分样本先下载压缩工具解压载荷，或在仿冒 ChatGPT 案例中下发超 120 MB 的体积膨胀归档文件以绕过静态与沙箱检测）。
  2. 最终载荷按不同租户智能合约分化：`"Analytics"` 与 `"Bintang"` 行动投放 `Vidar` 窃密器，仿冒 Google Antigravity 站借 MSI 加载器投放 `DanaBot`，仿冒 ChatGPT 站投放 `HijackLoader`，其他合约还分发 `Stealc`、`Remus`、`Salat` 与 `SmokeLoader`，旨在窃取 AI 平台 API 令牌、开发者凭据与加密钱包；同时 `"Analytics"` 服务端后门还借 WordPress 原生钩子窃取后台凭据与 WooCommerce 订单数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **双集群架构与演进差异**：`"Beer"` 集群对应 `LenAI` 运营的多租户新版 MaaS，每个附属方独享独立 Polygon 智能合约与管理后台，采用多层 JS 混淆及 RC4 加密接口（`/api/index.php`）；`"Analytics"` 集群对应购入旧版源码的单一运营者，仅对首阶段脚本混淆，后续借 `/cf.js` 与明文通信配合固定合约运行。
* **服务端多层持久化与反扫描对抗**：`"Analytics"` 使用的 MU-Plugin 后门（`session-manager.php`）在检测到安全扫描器 User-Agent（如 Wordfence、Sucuri、WPScan 等）时自动休眠 30 分钟，并依托数据库备份、定时自愈与分散隐藏文件维持七层持久化（但存在跨站复用同一认证密钥的缺陷）；`"Bintang"` 行动部署的图形化 PHP Webshell 通过十六进制数组在运行时动态还原敏感函数名，并以仿冒系统文件名批量落盘。
* **端侧规避与行为检测切入点**：除利用超 120 MB 归档体积膨胀对抗分析外，ErrTraffic 的 PowerShell 载荷统一具备头部注释与 XOR 解密特征；在缺少深度脚本块日志的场景下，高置信度端侧检测可聚焦同一主机的三段式行为关联——访问 Polygon/Quicknode 等区块链 RPC 接口、随即连接 `.beer`/`.monster` 等罕见顶级域并紧接着触发 PowerShell 进程执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unveiling ErrTraffic: inside a growing ClickFix malware distribution framework - Sekoia](https://blog.sekoia.io/unveiling-errtraffic-inside-a-growing-clickfix-malware-distribution-framework)
